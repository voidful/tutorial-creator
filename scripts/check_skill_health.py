#!/usr/bin/env python3
"""Run dependency-free integrity checks for the tutorial-creator skill bundle.

The JSON Schema checker implements only the Draft 2020-12 keywords used by this
bundle. Companion implementations should also use a maintained full validator.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Iterable

BUNDLE_VERSION = "0.3.0"
SCHEMA_VERSION = "0.2.0"  # Health-report format, independent of IR/bundle versions.
SCHEMA_DIALECT = "https://json-schema.org/draft/2020-12/schema"

REQUIRED_FILES = (
    "SKILL.md",
    "README.md",
    "IMPLEMENTATION_PLAN.zh-TW.md",
    "CODEX_IMPLEMENTATION_PROMPT.md",
    "CODEX_USAGE_PROMPTS.zh-TW.md",
    "ARCHITECTURE.md",
    "CHANGELOG.md",
    "LICENSE",
    "agents/openai.yaml",
    "references/build.md",
    "references/product-contract.md",
    "references/learning-structures.md",
    "references/study.md",
    "references/audit.md",
    "references/redesign.md",
    "references/tutorial-slop-test.md",
    "references/source-ingestion.md",
    "references/tutorial-ir.md",
    "references/pedagogy-and-interactions.md",
    "references/design-system.md",
    "references/verification.md",
    "references/licensing-security.md",
    "references/case-studies.md",
    "references/tutorial-manifest.md",
    "references/interaction-catalog.md",
    "references/design-patterns.md",
    "references/quality-gates.md",
    "assets/schemas/source-ir.schema.json",
    "assets/schemas/learning-ir.schema.json",
    "assets/schemas/interaction-spec.schema.json",
    "assets/schemas/design-ir.schema.json",
    "assets/schemas/book-manifest.schema.json",
    "assets/schemas/rights-manifest.schema.json",
    "assets/templates/book-manifest.yaml",
    "assets/templates/rights-manifest.yaml",
    "assets/templates/chapter.mdx",
    "assets/templates/widget-spec.yaml",
    "examples/source-ir.jsonl",
    "examples/learning-ir.json",
    "examples/bradley-terry.interaction.json",
    "examples/design-ir.json",
    "examples/book-manifest.json",
    "examples/rights-manifest.json",
    "examples/tutorial-manifest.json",
    "examples/static-site/index.html",
    "scripts/check_skill_health.py",
    "scripts/validate_manifest.py",
    "scripts/validate_site.py",
    "MANIFEST.sha256",
)

SCHEMA_EXAMPLES = {
    "book-manifest.schema.json": "book-manifest.json",
    "rights-manifest.schema.json": "rights-manifest.json",
    "learning-ir.schema.json": "learning-ir.json",
    "interaction-spec.schema.json": "bradley-terry.interaction.json",
    "design-ir.schema.json": "design-ir.json",
}

MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
CHECKSUM_RE = re.compile(r"^[a-f0-9]{64}$")


@dataclass
class CheckResult:
    name: str
    status: str
    details: list[str]


class SchemaSubsetValidator:
    """Validate the JSON Schema subset used by this repository."""

    def validate(self, instance: Any, schema: dict[str, Any]) -> list[str]:
        errors: list[str] = []
        self._visit(instance, schema, schema, "$", errors)
        return errors

    def _visit(
        self,
        instance: Any,
        schema: Any,
        root: dict[str, Any],
        path: str,
        errors: list[str],
    ) -> None:
        if not isinstance(schema, dict):
            errors.append(f"{path}: schema node must be an object")
            return

        reference = schema.get("$ref")
        if reference is not None:
            target = self._resolve_ref(reference, root)
            if target is None:
                errors.append(f"{path}: unresolved schema reference {reference!r}")
                return
            self._visit(instance, target, root, path, errors)
            return

        for subschema in schema.get("allOf", []):
            self._visit(instance, subschema, root, path, errors)

        if "anyOf" in schema:
            variants = schema["anyOf"]
            variant_errors = [
                self._validate_variant(instance, variant, root, path)
                for variant in variants
            ]
            if all(items for items in variant_errors):
                errors.append(f"{path}: does not match any allowed schema variant")
                return

        if "oneOf" in schema:
            variants = schema["oneOf"]
            matches = sum(
                not self._validate_variant(instance, variant, root, path)
                for variant in variants
            )
            if matches != 1:
                errors.append(f"{path}: must match exactly one schema variant; matched {matches}")
                return

        if "const" in schema and instance != schema["const"]:
            errors.append(f"{path}: expected constant {schema['const']!r}, got {instance!r}")
            return

        if "enum" in schema and instance not in schema["enum"]:
            errors.append(f"{path}: expected one of {schema['enum']!r}, got {instance!r}")
            return

        expected_type = schema.get("type")
        if expected_type is not None and not self._matches_type(instance, expected_type):
            errors.append(
                f"{path}: expected type {expected_type!r}, got {self._type_name(instance)}"
            )
            return

        if isinstance(instance, str):
            minimum = schema.get("minLength")
            if isinstance(minimum, int) and len(instance) < minimum:
                errors.append(f"{path}: string is shorter than minLength {minimum}")
            maximum = schema.get("maxLength")
            if isinstance(maximum, int) and len(instance) > maximum:
                errors.append(f"{path}: string is longer than maxLength {maximum}")
            pattern = schema.get("pattern")
            if isinstance(pattern, str) and re.search(pattern, instance) is None:
                errors.append(f"{path}: value {instance!r} does not match {pattern!r}")

        if self._is_number(instance):
            minimum = schema.get("minimum")
            if minimum is not None and instance < minimum:
                errors.append(f"{path}: {instance!r} is below minimum {minimum!r}")
            maximum = schema.get("maximum")
            if maximum is not None and instance > maximum:
                errors.append(f"{path}: {instance!r} is above maximum {maximum!r}")
            exclusive_minimum = schema.get("exclusiveMinimum")
            if exclusive_minimum is not None and instance <= exclusive_minimum:
                errors.append(
                    f"{path}: {instance!r} must be greater than {exclusive_minimum!r}"
                )
            exclusive_maximum = schema.get("exclusiveMaximum")
            if exclusive_maximum is not None and instance >= exclusive_maximum:
                errors.append(
                    f"{path}: {instance!r} must be less than {exclusive_maximum!r}"
                )

        if isinstance(instance, list):
            minimum = schema.get("minItems")
            if isinstance(minimum, int) and len(instance) < minimum:
                errors.append(f"{path}: has {len(instance)} items; minimum is {minimum}")
            maximum = schema.get("maxItems")
            if isinstance(maximum, int) and len(instance) > maximum:
                errors.append(f"{path}: has {len(instance)} items; maximum is {maximum}")
            if schema.get("uniqueItems") is True:
                encoded = [json.dumps(value, sort_keys=True) for value in instance]
                if len(encoded) != len(set(encoded)):
                    errors.append(f"{path}: items must be unique")
            item_schema = schema.get("items")
            if isinstance(item_schema, dict):
                for index, value in enumerate(instance):
                    self._visit(value, item_schema, root, f"{path}[{index}]", errors)

        if isinstance(instance, dict):
            minimum = schema.get("minProperties")
            if isinstance(minimum, int) and len(instance) < minimum:
                errors.append(
                    f"{path}: has {len(instance)} properties; minimum is {minimum}"
                )
            maximum = schema.get("maxProperties")
            if isinstance(maximum, int) and len(instance) > maximum:
                errors.append(
                    f"{path}: has {len(instance)} properties; maximum is {maximum}"
                )

            required = schema.get("required", [])
            for key in required:
                if key not in instance:
                    errors.append(f"{path}: missing required property {key!r}")

            properties = schema.get("properties", {})
            for key, value in instance.items():
                child_path = f"{path}.{key}"
                if key in properties:
                    self._visit(value, properties[key], root, child_path, errors)
                    continue
                additional = schema.get("additionalProperties", True)
                if additional is False:
                    errors.append(f"{child_path}: additional property is not allowed")
                elif isinstance(additional, dict):
                    self._visit(value, additional, root, child_path, errors)

    def _validate_variant(
        self,
        instance: Any,
        schema: dict[str, Any],
        root: dict[str, Any],
        path: str,
    ) -> list[str]:
        errors: list[str] = []
        self._visit(instance, schema, root, path, errors)
        return errors

    @staticmethod
    def _resolve_ref(reference: str, root: dict[str, Any]) -> Any | None:
        if not reference.startswith("#/"):
            return None
        current: Any = root
        for raw_part in reference[2:].split("/"):
            part = raw_part.replace("~1", "/").replace("~0", "~")
            if not isinstance(current, dict) or part not in current:
                return None
            current = current[part]
        return current

    @classmethod
    def _matches_type(cls, value: Any, expected: str | list[str]) -> bool:
        variants = [expected] if isinstance(expected, str) else expected
        return any(cls._matches_single_type(value, variant) for variant in variants)

    @staticmethod
    def _matches_single_type(value: Any, expected: str) -> bool:
        if expected == "null":
            return value is None
        if expected == "boolean":
            return isinstance(value, bool)
        if expected == "integer":
            return isinstance(value, int) and not isinstance(value, bool)
        if expected == "number":
            return isinstance(value, (int, float)) and not isinstance(value, bool)
        if expected == "string":
            return isinstance(value, str)
        if expected == "array":
            return isinstance(value, list)
        if expected == "object":
            return isinstance(value, dict)
        return False

    @staticmethod
    def _is_number(value: Any) -> bool:
        return isinstance(value, (int, float)) and not isinstance(value, bool)

    @staticmethod
    def _type_name(value: Any) -> str:
        if value is None:
            return "null"
        if isinstance(value, bool):
            return "boolean"
        if isinstance(value, int):
            return "integer"
        if isinstance(value, float):
            return "number"
        if isinstance(value, str):
            return "string"
        if isinstance(value, list):
            return "array"
        if isinstance(value, dict):
            return "object"
        return type(value).__name__


class LabFixture(HTMLParser):
    """Capture the static parts of the self-contained example without running JS."""

    def __init__(self) -> None:
        super().__init__()
        self.inputs: dict[str, dict[str, str]] = {}
        self.presets: dict[str, str] = {}
        self.sources: list[str] = []
        self.in_sources = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        fields = {name: value or "" for name, value in attrs}
        if tag == "input" and "id" in fields:
            self.inputs[fields["id"]] = fields
        elif tag == "option" and "data-values" in fields:
            self.presets[fields.get("value", "")] = fields["data-values"]
        elif tag == "section":
            self.in_sources = fields.get("id") == "sources"

    def handle_data(self, data: str) -> None:
        if self.in_sources:
            self.sources.append(data.strip())

    def handle_endtag(self, tag: str) -> None:
        if tag == "section":
            self.in_sources = False


class HealthChecker:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.schemas: dict[str, dict[str, Any]] = {}
        self.examples: dict[str, Any] = {}
        self.source_records: list[dict[str, Any]] = []

    def run(self) -> list[CheckResult]:
        checks = (
            ("skill_frontmatter", self.check_skill_frontmatter),
            ("bundle_structure", self.check_bundle_structure),
            ("agent_metadata", self.check_agent_metadata),
            ("schemas_parse", self.check_schemas_parse),
            ("examples_parse", self.check_examples_parse),
            ("schema_conformance", self.check_schema_conformance),
            ("cross_ir_contracts", self.check_cross_ir_contracts),
            ("offline_example", self.check_offline_example),
            ("checksum_manifest", self.check_checksum_manifest),
        )
        results: list[CheckResult] = []
        for name, check in checks:
            try:
                details = check()
            except Exception as exc:  # Health checks must report their own crash.
                results.append(CheckResult(name, "fail", [f"check crashed: {exc}"]))
            else:
                results.append(CheckResult(name, "pass" if not details else "fail", details))
        return results

    def check_skill_frontmatter(self) -> list[str]:
        path = self.root / "SKILL.md"
        if not path.is_file():
            return ["SKILL.md is missing"]
        text = path.read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
        if match is None:
            return ["SKILL.md must begin with YAML frontmatter delimited by ---"]
        frontmatter: dict[str, str] = {}
        for line in match.group(1).splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                frontmatter[key.strip()] = value.strip()
        errors: list[str] = []
        if frontmatter.get("name") != "tutorial-creator":
            errors.append("frontmatter name must be tutorial-creator")
        version_pattern = re.compile(
            rf"(?m)^metadata:\s*\n\s+version:\s*[\"']?{re.escape(BUNDLE_VERSION)}[\"']?\s*$"
        )
        if version_pattern.search(match.group(1)) is None:
            errors.append(f"frontmatter metadata.version must be {BUNDLE_VERSION}")
        description = frontmatter.get("description", "").strip().strip("\"'").strip()
        if not description:
            errors.append("frontmatter description must not be empty")
        if len(description) > 1024:
            errors.append("frontmatter description must not exceed 1024 characters")
        body = text[match.end():]
        for mode in ("build", "audit", "redesign", "study"):
            if f"tutorial-creator {mode}" not in body:
                errors.append(f"SKILL.md must route the {mode!r} mode")
        return errors

    def check_bundle_structure(self) -> list[str]:
        errors = [
            f"missing required file: {relative}"
            for relative in REQUIRED_FILES
            if not (self.root / relative).is_file()
        ]
        for path in sorted(self.root.rglob("*.md")):
            if self._ignored(path):
                continue
            text = path.read_text(encoding="utf-8")
            for raw_target in MARKDOWN_LINK_RE.findall(text):
                target = raw_target.strip().strip("<>")
                if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                    continue
                target = target.split("#", 1)[0]
                if not target:
                    continue
                destination = (path.parent / target).resolve()
                if not destination.exists():
                    errors.append(
                        f"{path.relative_to(self.root)} links to missing {target!r}"
                    )
        return errors

    def check_agent_metadata(self) -> list[str]:
        path = self.root / "agents/openai.yaml"
        if not path.is_file():
            return ["agents/openai.yaml is missing"]
        text = path.read_text(encoding="utf-8")
        errors: list[str] = []
        for field in ("display_name:", "short_description:", "default_prompt:"):
            if field not in text:
                errors.append(f"agents/openai.yaml is missing {field[:-1]}")
        if "$tutorial-creator" not in text:
            errors.append("default_prompt must invoke $tutorial-creator explicitly")
        return errors

    def check_schemas_parse(self) -> list[str]:
        errors: list[str] = []
        ids: set[str] = set()
        schema_dir = self.root / "assets/schemas"
        for path in sorted(schema_dir.glob("*.schema.json")):
            try:
                schema = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"{path.relative_to(self.root)}: invalid JSON: {exc}")
                continue
            self.schemas[path.name] = schema
            if schema.get("$schema") != SCHEMA_DIALECT:
                errors.append(f"{path.name}: must declare Draft 2020-12")
            schema_id = schema.get("$id")
            if not isinstance(schema_id, str) or not schema_id:
                errors.append(f"{path.name}: missing $id")
            elif schema_id in ids:
                errors.append(f"{path.name}: duplicate $id {schema_id}")
            else:
                ids.add(schema_id)
            if schema.get("type") != "object":
                errors.append(f"{path.name}: root type must be object")
        expected = set(SCHEMA_EXAMPLES) | {"source-ir.schema.json"}
        missing = expected - set(self.schemas)
        errors.extend(f"schema was not loaded: {name}" for name in sorted(missing))
        return errors

    def check_examples_parse(self) -> list[str]:
        errors: list[str] = []
        example_dir = self.root / "examples"
        for path in sorted(example_dir.glob("*.json")):
            try:
                self.examples[path.name] = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"{path.relative_to(self.root)}: invalid JSON: {exc}")

        source_path = example_dir / "source-ir.jsonl"
        records: list[dict[str, Any]] = []
        try:
            lines = source_path.read_text(encoding="utf-8").splitlines()
        except OSError as exc:
            errors.append(f"{source_path.relative_to(self.root)}: {exc}")
            lines = []
        for line_number, line in enumerate(lines, start=1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(
                    f"{source_path.relative_to(self.root)}:{line_number}: invalid JSON: {exc}"
                )
                continue
            if not isinstance(value, dict):
                errors.append(
                    f"{source_path.relative_to(self.root)}:{line_number}: expected object"
                )
                continue
            records.append(value)
        if not records:
            errors.append("examples/source-ir.jsonl contains no records")
        self.source_records = records

        expected = set(SCHEMA_EXAMPLES.values())
        missing = expected - set(self.examples)
        errors.extend(f"example was not loaded: {name}" for name in sorted(missing))
        return errors

    def check_schema_conformance(self) -> list[str]:
        if not self.schemas or not self.examples or not self.source_records:
            return ["schema and example parsing must pass before conformance"]
        validator = SchemaSubsetValidator()
        errors: list[str] = []
        for schema_name, example_name in SCHEMA_EXAMPLES.items():
            for error in validator.validate(
                self.examples[example_name], self.schemas[schema_name]
            ):
                errors.append(f"{example_name}: {error}")
        source_schema = self.schemas["source-ir.schema.json"]
        for index, record in enumerate(self.source_records, start=1):
            for error in validator.validate(record, source_schema):
                errors.append(f"source-ir.jsonl:{index}: {error}")
        return errors

    def check_cross_ir_contracts(self) -> list[str]:
        if not self.examples or not self.source_records:
            return ["examples must parse before cross-IR checks"]
        errors: list[str] = []
        source_ids = {record.get("source_id") for record in self.source_records}
        if len(source_ids) != len(self.source_records):
            errors.append("Source IR IDs must be unique")

        for index, record in enumerate(self.source_records, start=1):
            content = record.get("content")
            actual = self._content_checksum(content)
            declared = str(record.get("checksum", "")).removeprefix("sha256:")
            if declared != actual:
                errors.append(
                    f"source-ir.jsonl:{index}: content checksum mismatch; expected {actual}"
                )

        learning = self.examples["learning-ir.json"]
        chapters = learning.get("chapters", [])
        if len(chapters) != 1:
            errors.append("learning example must contain exactly one vertical-slice chapter")
            return errors
        chapter = chapters[0]
        objective_ids = self._unique_ids(chapter.get("objectives", []), "objective", errors)
        concept_ids = self._unique_ids(chapter.get("concepts", []), "concept", errors)

        for path, refs in self._find_key(learning, "source_ids"):
            for source_id in refs if isinstance(refs, list) else []:
                if source_id not in source_ids:
                    errors.append(f"{path}: unknown Source IR ID {source_id!r}")
        for edge in chapter.get("dependency_edges", []):
            for field in ("from", "to"):
                if edge.get(field) not in concept_ids:
                    errors.append(
                        f"dependency edge {field} references unknown concept {edge.get(field)!r}"
                    )
        for item in chapter.get("retrieval_items", []):
            for objective_id in item.get("objective_ids", []):
                if objective_id not in objective_ids:
                    errors.append(
                        f"retrieval item references unknown objective {objective_id!r}"
                    )
            if item.get("remediation") not in concept_ids:
                errors.append(
                    f"retrieval remediation references unknown concept {item.get('remediation')!r}"
                )
        for task in chapter.get("transfer_tasks", []):
            for objective_id in task.get("objective_ids", []):
                if objective_id not in objective_ids:
                    errors.append(
                        f"transfer task references unknown objective {objective_id!r}"
                    )

        for candidate in chapter.get("interaction_candidates", []):
            scores = candidate.get("scores", {})
            expected_total = (
                scores.get("concept_centrality", 0)
                + scores.get("causal_manipulability", 0)
                + scores.get("misconception_risk", 0)
                + scores.get("feedback_immediacy", 0)
                - scores.get("implementation_risk", 0)
            )
            if candidate.get("total") != expected_total:
                errors.append(
                    f"candidate {candidate.get('id')!r} total must equal {expected_total}"
                )
            expected_decision = self._score_decision(expected_total)
            if candidate.get("decision") != expected_decision:
                errors.append(
                    f"candidate {candidate.get('id')!r} decision must be {expected_decision!r}"
                )
            for concept_id in candidate.get("concept_ids", []):
                if concept_id not in concept_ids:
                    errors.append(
                        f"candidate references unknown concept {concept_id!r}"
                    )

        interaction = self.examples["bradley-terry.interaction.json"]
        if interaction.get("chapter_id") != chapter.get("id"):
            errors.append("interaction chapter_id does not match Learning IR")
        for concept_id in interaction.get("concept_ids", []):
            if concept_id not in concept_ids:
                errors.append(f"interaction references unknown concept {concept_id!r}")
        for objective_id in interaction.get("objective_ids", []):
            if objective_id not in objective_ids:
                errors.append(f"interaction references unknown objective {objective_id!r}")
        for source_id in interaction.get("source_ids", []):
            if source_id not in source_ids:
                errors.append(f"interaction references unknown source {source_id!r}")

        inputs = {item["id"]: item for item in interaction.get("inputs", [])}
        if len(inputs) != len(interaction.get("inputs", [])):
            errors.append("interaction input IDs must be unique")
        required_inputs = {
            input_id for input_id, value in inputs.items() if value.get("required") is True
        }
        for input_id, value in inputs.items():
            self._check_range(
                f"input {input_id!r} default",
                value.get("default"),
                value,
                errors,
            )

        for preset in interaction.get("presets", []):
            values = preset.get("values", {})
            unknown = set(values) - set(inputs)
            missing = required_inputs - set(values)
            if unknown:
                errors.append(
                    f"preset {preset.get('id')!r} has unknown inputs {sorted(unknown)}"
                )
            if missing:
                errors.append(
                    f"preset {preset.get('id')!r} misses required inputs {sorted(missing)}"
                )
            for input_id, value in values.items():
                if input_id in inputs:
                    self._check_range(
                        f"preset {preset.get('id')!r}.{input_id}",
                        value,
                        inputs[input_id],
                        errors,
                    )

        outputs = {
            item["id"]: item for item in interaction.get("model", {}).get("outputs", [])
        }
        if len(outputs) != len(interaction.get("model", {}).get("outputs", [])):
            errors.append("interaction output IDs must be unique")
        for view in interaction.get("views", []):
            for output_id in view.get("output_ids", []):
                if output_id not in outputs:
                    errors.append(
                        f"view {view.get('id')!r} references unknown output {output_id!r}"
                    )
        allowed_fields = set(inputs) | set(outputs)
        for field in interaction.get("feedback", {}).get("mechanism_fields", []):
            if field not in allowed_fields:
                errors.append(f"feedback references unknown field {field!r}")

        for path, refs in self._find_key(interaction, "source_ids"):
            for source_id in refs if isinstance(refs, list) else []:
                if source_id not in source_ids:
                    errors.append(f"{path}: unknown Source IR ID {source_id!r}")

        for test in interaction.get("tests", []):
            kind = test.get("kind")
            test_input = test.get("input", {})
            unknown = set(test_input) - set(inputs)
            if unknown:
                errors.append(f"test {test.get('name')!r} has unknown inputs {sorted(unknown)}")
            if kind != "invalid-input":
                for input_id, value in test_input.items():
                    if input_id in inputs:
                        self._check_range(
                            f"test {test.get('name')!r}.{input_id}",
                            value,
                            inputs[input_id],
                            errors,
                        )
            expected = test.get("expected", {})
            if (
                kind in {"example", "boundary"}
                and {"reward_winner", "reward_loser", "temperature"} <= set(test_input)
                and "probability" in expected
            ):
                probability = self._bradley_terry(test_input)
                tolerance = test.get("tolerance", 1e-12)
                if not math.isclose(
                    probability, expected["probability"], rel_tol=0, abs_tol=tolerance
                ):
                    errors.append(
                        f"test {test.get('name')!r} probability oracle mismatch"
                    )

        test_names = {test.get("name") for test in interaction.get("tests", [])}
        required_tests = {
            "equal rewards",
            "difference of two",
            "common shift invariance",
            "swap complement",
            "monotonicity",
            "finite extremes",
            "positive temperature",
        }
        for missing_test in sorted(required_tests - test_names):
            errors.append(f"Bradley-Terry contract is missing test {missing_test!r}")

        for winner, loser, temperature, offset in (
            (2.0, 0.0, 1.0, 100.0),
            (-3.5, 1.25, 0.5, 4.0),
            (0.0, 0.0, 4.0, -7.0),
        ):
            baseline = self._bradley_terry(
                {
                    "reward_winner": winner,
                    "reward_loser": loser,
                    "temperature": temperature,
                }
            )
            shifted = self._bradley_terry(
                {
                    "reward_winner": winner + offset,
                    "reward_loser": loser + offset,
                    "temperature": temperature,
                }
            )
            swapped = self._bradley_terry(
                {
                    "reward_winner": loser,
                    "reward_loser": winner,
                    "temperature": temperature,
                }
            )
            if not math.isclose(baseline, shifted, rel_tol=0, abs_tol=1e-12):
                errors.append("Bradley-Terry oracle violates common-shift invariance")
            if not math.isclose(baseline + swapped, 1.0, rel_tol=0, abs_tol=1e-12):
                errors.append("Bradley-Terry oracle violates swap complement")

        monotonic_values = [
            self._bradley_terry(
                {
                    "reward_winner": winner,
                    "reward_loser": 0,
                    "temperature": 1,
                }
            )
            for winner in (-8, -2, 0, 2, 8)
        ]
        if any(
            left > right
            for left, right in zip(monotonic_values, monotonic_values[1:])
        ):
            errors.append("Bradley-Terry oracle is not monotonic in winner reward")
        for winner, loser, temperature in ((8, -8, 0.25), (-8, 8, 0.25)):
            probability = self._bradley_terry(
                {
                    "reward_winner": winner,
                    "reward_loser": loser,
                    "temperature": temperature,
                }
            )
            if not math.isfinite(probability) or not 0 <= probability <= 1:
                errors.append("Bradley-Terry oracle produced an invalid extreme value")
        try:
            self._bradley_terry(
                {"reward_winner": 1, "reward_loser": 0, "temperature": 0}
            )
        except ValueError:
            pass
        else:
            errors.append("Bradley-Terry oracle must reject non-positive temperature")

        fallback = interaction.get("fallback", {}).get("example", {})
        fallback_input = {
            key: fallback.get(key)
            for key in ("reward_winner", "reward_loser", "temperature")
        }
        if all(value is not None for value in fallback_input.values()):
            probability = self._bradley_terry(fallback_input)
            if not math.isclose(
                probability, fallback.get("probability", math.nan), abs_tol=1e-12
            ):
                errors.append("fallback probability does not match the model oracle")
            shifted = fallback.get("shifted_pair")
            if isinstance(shifted, list) and len(shifted) == 2:
                shifted_probability = self._bradley_terry(
                    {
                        "reward_winner": shifted[0],
                        "reward_loser": shifted[1],
                        "temperature": fallback_input["temperature"],
                    }
                )
                if not math.isclose(
                    shifted_probability,
                    fallback.get("shifted_probability", math.nan),
                    abs_tol=1e-12,
                ):
                    errors.append("fallback shifted probability violates invariance")

        rights_template = (self.root / "assets/templates/rights-manifest.yaml").read_text(
            encoding="utf-8"
        )
        if "status: unknown" not in rights_template:
            errors.append("rights template must default to status: unknown")
        for permission in (
            "private_use",
            "redistribution",
            "derivative_work",
            "translation",
            "commercial",
        ):
            if f"{permission}: false" not in rights_template:
                errors.append(f"rights template must default {permission} to false")

        design = self.examples["design-ir.json"]
        valid_structures = {
            "concept-ladder",
            "proof-studio",
            "systems-map",
            "workflow-debugger",
            "comparative-studio",
            "data-investigation",
            "field-guide",
            "case-dossier",
        }
        primary = design.get("learning_structure", {}).get("primary")
        if primary not in valid_structures:
            errors.append(f"Design IR has unknown learning structure {primary!r}")
        fingerprint = design.get("structural_fingerprint", {})
        required_axes = {
            "learner_posture",
            "concept_flow",
            "evidence_placement",
            "interaction_placement",
            "assessment_rhythm",
            "navigation_model",
            "visual_composition",
        }
        if set(fingerprint) != required_axes:
            errors.append("Design IR structural fingerprint must define exactly seven axes")
        chapter_ids = {item.get("id") for item in chapters}
        for item in design.get("chapter_structures", []):
            if item.get("chapter_id") not in chapter_ids:
                errors.append(
                    f"Design IR references unknown chapter {item.get('chapter_id')!r}"
                )
            if item.get("primary") not in valid_structures:
                errors.append(
                    f"chapter structure has unknown primary {item.get('primary')!r}"
                )

        return errors

    def check_offline_example(self) -> list[str]:
        source = self.root / "examples" / "static-site" / "index.html"
        spec = self.examples.get("bradley-terry.interaction.json")
        if not source.is_file() or not spec:
            return ["offline example needs both index.html and its interaction fixture"]
        lab = LabFixture()
        lab.feed(source.read_text(encoding="utf-8"))
        lab.close()
        errors = []
        records = {item["source_id"]: item["content"]["value"] for item in self.source_records}
        for source_id in spec["source_ids"]:
            if source_id not in lab.sources or records.get(source_id) not in lab.sources:
                errors.append(f"offline lab missing source ID or exact excerpt: {source_id}")

        controls = {
            "reward_winner": ("winner-reward", "winner-range"),
            "reward_loser": ("loser-reward", "loser-range"),
            "temperature": ("temperature", "temperature-range"),
        }
        for item in spec["inputs"]:
            for key in controls[item["id"]]:
                observed = lab.inputs.get(key, {})
                for attr, prop in (("min", "minimum"), ("max", "maximum"),
                                   ("step", "step"), ("value", "default")):
                    if observed.get(attr) != str(item[prop]):
                        errors.append(f"offline lab {key} {attr} differs from {item['id']}")
        expected = {
            item["id"]: ",".join(str(item["values"][key]) for key in controls)
            for item in spec["presets"]
        }
        if expected != lab.presets:
            errors.append("offline lab presets differ from the interaction fixture")
        return errors

    def check_checksum_manifest(self) -> list[str]:
        path = self.root / "MANIFEST.sha256"
        if not path.is_file():
            return ["MANIFEST.sha256 is missing"]
        errors: list[str] = []
        declared: dict[str, str] = {}
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            parts = line.split("  ", 1)
            if len(parts) != 2 or not CHECKSUM_RE.fullmatch(parts[0]):
                errors.append(f"MANIFEST.sha256:{line_number}: invalid entry")
                continue
            digest, relative = parts
            if relative in declared:
                errors.append(f"MANIFEST.sha256:{line_number}: duplicate {relative!r}")
            declared[relative] = digest

        actual_files = {
            file.relative_to(self.root).as_posix()
            for file in self.root.rglob("*")
            if file.is_file()
            and file.name != "MANIFEST.sha256"
            and not self._ignored(file)
        }
        missing = actual_files - set(declared)
        extra = set(declared) - actual_files
        errors.extend(f"manifest missing file: {name}" for name in sorted(missing))
        errors.extend(f"manifest lists missing file: {name}" for name in sorted(extra))

        for relative in sorted(actual_files & set(declared)):
            actual = hashlib.sha256((self.root / relative).read_bytes()).hexdigest()
            if actual != declared[relative]:
                errors.append(f"checksum mismatch: {relative}")
        return errors

    @staticmethod
    def _find_key(value: Any, target: str, path: str = "$") -> Iterable[tuple[str, Any]]:
        if isinstance(value, dict):
            for key, child in value.items():
                child_path = f"{path}.{key}"
                if key == target:
                    yield child_path, child
                yield from HealthChecker._find_key(child, target, child_path)
        elif isinstance(value, list):
            for index, child in enumerate(value):
                yield from HealthChecker._find_key(child, target, f"{path}[{index}]")

    @staticmethod
    def _unique_ids(
        items: list[dict[str, Any]], label: str, errors: list[str]
    ) -> set[str]:
        values = [item.get("id") for item in items]
        if len(values) != len(set(values)):
            errors.append(f"{label} IDs must be unique")
        return {value for value in values if isinstance(value, str)}

    @staticmethod
    def _content_checksum(content: Any) -> str:
        canonical = json.dumps(
            content, ensure_ascii=False, sort_keys=True, separators=(",", ":")
        ).encode("utf-8")
        return hashlib.sha256(canonical).hexdigest()

    @staticmethod
    def _score_decision(score: int) -> str:
        if score >= 8:
            return "core-lab"
        if score >= 5:
            return "scoped-lab"
        if score >= 3:
            return "micro"
        return "static"

    @staticmethod
    def _check_range(
        label: str, value: Any, specification: dict[str, Any], errors: list[str]
    ) -> None:
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            return
        minimum = specification.get("minimum")
        maximum = specification.get("maximum")
        if isinstance(minimum, (int, float)) and value < minimum:
            errors.append(f"{label}={value!r} is below minimum {minimum!r}")
        if isinstance(maximum, (int, float)) and value > maximum:
            errors.append(f"{label}={value!r} is above maximum {maximum!r}")

    @staticmethod
    def _bradley_terry(values: dict[str, Any]) -> float:
        temperature = float(values["temperature"])
        if temperature <= 0:
            raise ValueError("temperature must be greater than zero")
        scaled = (
            float(values["reward_winner"]) - float(values["reward_loser"])
        ) / temperature
        if scaled >= 0:
            return 1.0 / (1.0 + math.exp(-scaled))
        exponential = math.exp(scaled)
        return exponential / (1.0 + exponential)

    @staticmethod
    def _ignored(path: Path) -> bool:
        return (
            ".git" in path.parts
            or "__pycache__" in path.parts
            or path.suffix == ".pyc"
            or path.name == ".DS_Store"
        )


def parse_args(argv: Iterable[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Skill bundle root; defaults to the parent of scripts/",
    )
    parser.add_argument("--json", action="store_true", help="Emit a JSON report")
    return parser.parse_args(list(argv))


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    checker = HealthChecker(args.root)
    results = checker.run()
    passed = sum(result.status == "pass" for result in results)
    failed = len(results) - passed

    if args.json:
        payload = {
            "skill": "tutorial-creator",
            "bundle_version": BUNDLE_VERSION,
            "schema_version": SCHEMA_VERSION,
            "root": str(args.root.resolve()),
            "valid": failed == 0,
            "checks": [asdict(result) for result in results],
            "summary": {
                "passed": passed,
                "failed": failed,
                "total": len(results),
            },
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for result in results:
            print(f"{result.status.upper():4} {result.name}")
            for detail in result.details:
                print(f"     {detail}")
        print(f"Health check: {passed}/{len(results)} passed, {failed} failed.")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
