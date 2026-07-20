#!/usr/bin/env python3
"""Validate a tutorial-creator tutorial-manifest.json file.

This script intentionally uses only the Python standard library so it can run
in small, static-site repositories without installing a validation framework.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable

ID_RE = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
SOURCE_REF_RE = re.compile(
    r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*:"
    r"(?:p\d+(?:-p\d+)?|(?:fig|table|eq|code)-[^\s:]+)$"
)

ALLOWED_EPISTEMIC_STATUS = {"source", "derived", "illustrative", "external"}
ALLOWED_INTERACTIONS = {
    "none",
    "calculator",
    "plot",
    "simulator",
    "animation",
    "stepper",
    "explorable-diagram",
    "comparison",
    "configuration-explorer",
    "code-trace",
    "sandbox",
    "derivation",
    "concept-map",
    "card-sort",
    "quiz",
    "data-explorer",
}
TESTABLE_INTERACTIONS = {
    "calculator",
    "plot",
    "simulator",
    "comparison",
    "configuration-explorer",
    "code-trace",
    "sandbox",
    "data-explorer",
}
CONTROL_INTERACTIONS = ALLOWED_INTERACTIONS - {"none", "quiz", "derivation"}


@dataclass(frozen=True)
class Issue:
    level: str
    path: str
    message: str


class Validator:
    def __init__(self) -> None:
        self.errors: list[Issue] = []
        self.warnings: list[Issue] = []
        self._ids: dict[str, str] = {}

    def error(self, path: str, message: str) -> None:
        self.errors.append(Issue("error", path, message))

    def warn(self, path: str, message: str) -> None:
        self.warnings.append(Issue("warning", path, message))

    def require(self, condition: bool, path: str, message: str) -> bool:
        if not condition:
            self.error(path, message)
            return False
        return True

    @staticmethod
    def is_nonempty_string(value: Any) -> bool:
        return isinstance(value, str) and bool(value.strip())

    @staticmethod
    def is_string_list(value: Any, *, nonempty: bool = False) -> bool:
        if not isinstance(value, list):
            return False
        if nonempty and not value:
            return False
        return all(isinstance(item, str) and item.strip() for item in value)

    def validate_id(self, value: Any, path: str) -> str | None:
        if not self.require(self.is_nonempty_string(value), path, "must be a non-empty string"):
            return None
        assert isinstance(value, str)
        if not ID_RE.fullmatch(value):
            self.error(
                path,
                "must match ^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$",
            )
            return None
        previous = self._ids.get(value)
        if previous is not None:
            self.error(path, f"duplicates the identifier already used at {previous}")
            return None
        self._ids[value] = path
        return value

    def validate_source_refs(self, value: Any, path: str, *, required: bool) -> None:
        if value is None and not required:
            return
        if not self.require(
            self.is_string_list(value, nonempty=required),
            path,
            "must be a list of non-empty source-reference strings",
        ):
            return
        assert isinstance(value, list)
        for index, ref in enumerate(value):
            if not SOURCE_REF_RE.fullmatch(ref):
                self.warn(
                    f"{path}[{index}]",
                    "does not follow the recommended <source-id>:pN-pM or asset-reference format",
                )

    def validate(self, data: Any) -> None:
        if not self.require(isinstance(data, dict), "$", "manifest must be a JSON object"):
            return
        assert isinstance(data, dict)

        version = data.get("schema_version")
        if self.require(
            self.is_nonempty_string(version),
            "$.schema_version",
            "must be a non-empty string",
        ) and version != "1.0":
            self.warn("$.schema_version", f"validator was designed for 1.0, not {version!r}")

        page_count = self._validate_book(data.get("book"))
        self._validate_audience(data.get("audience"))
        self._validate_site(data.get("site"))
        self._validate_chapters(data.get("chapters"), page_count)
        self._validate_tutor(data.get("grounded_tutor"))

    def _validate_book(self, value: Any) -> int | None:
        path = "$.book"
        if not self.require(isinstance(value, dict), path, "must be an object"):
            return None
        assert isinstance(value, dict)

        self.validate_id(value.get("id"), f"{path}.id")
        self.require(
            self.is_nonempty_string(value.get("title")),
            f"{path}.title",
            "must be a non-empty string",
        )
        self.require(
            self.is_nonempty_string(value.get("language")),
            f"{path}.language",
            "must be a non-empty BCP 47 language tag",
        )

        authors = value.get("authors")
        if authors is not None and not self.is_string_list(authors, nonempty=True):
            self.error(f"{path}.authors", "must be a non-empty list of names when provided")

        source = value.get("source")
        source_path = f"{path}.source"
        if not self.require(isinstance(source, dict), source_path, "must be an object"):
            return None
        assert isinstance(source, dict)

        source_type = source.get("type")
        self.require(
            self.is_nonempty_string(source_type),
            f"{source_path}.type",
            "must identify the source type, usually 'pdf'",
        )
        if not any(
            self.is_nonempty_string(source.get(key)) for key in ("path", "uri", "url")
        ):
            self.error(source_path, "must include one of path, uri, or url")

        raw_page_count = source.get("page_count")
        page_count: int | None = None
        if self.require(
            isinstance(raw_page_count, int)
            and not isinstance(raw_page_count, bool)
            and raw_page_count > 0,
            f"{source_path}.page_count",
            "must be a positive integer",
        ):
            page_count = raw_page_count

        license_value = source.get("license")
        if not self.is_nonempty_string(license_value):
            self.warn(f"{source_path}.license", "is missing; record rights before publication")
        elif str(license_value).strip().lower() in {"unknown", "unspecified", "n/a"}:
            self.warn(
                f"{source_path}.license",
                "is unresolved; keep the output private or local until rights are established",
            )

        visibility = source.get("visibility")
        if visibility is not None and visibility not in {"public", "private", "local-only"}:
            self.error(
                f"{source_path}.visibility",
                "must be public, private, or local-only when provided",
            )
        return page_count

    def _validate_audience(self, value: Any) -> None:
        path = "$.audience"
        if not self.require(isinstance(value, dict), path, "must be an object"):
            return
        assert isinstance(value, dict)
        if not any(
            self.is_nonempty_string(value.get(key)) for key in ("level", "description")
        ):
            self.error(path, "must include a level or description")
        prerequisites = value.get("prerequisites", [])
        if not self.is_string_list(prerequisites):
            self.error(f"{path}.prerequisites", "must be a list of non-empty strings")

    def _validate_site(self, value: Any) -> None:
        if value is None:
            self.warn("$.site", "is missing; deployment and locale assumptions will be implicit")
            return
        path = "$.site"
        if not self.require(isinstance(value, dict), path, "must be an object"):
            return
        assert isinstance(value, dict)
        deployment = value.get("deployment")
        if deployment is not None and deployment not in {"static", "server", "hybrid"}:
            self.error(f"{path}.deployment", "must be static, server, or hybrid")
        progress = value.get("progress_storage")
        if progress is not None and progress not in {"none", "local", "account"}:
            self.error(f"{path}.progress_storage", "must be none, local, or account")

    def _validate_chapters(self, value: Any, page_count: int | None) -> None:
        path = "$.chapters"
        if not self.require(isinstance(value, list) and bool(value), path, "must be a non-empty list"):
            return
        assert isinstance(value, list)
        for index, chapter in enumerate(value):
            self._validate_chapter(chapter, f"{path}[{index}]", page_count)

    def _validate_chapter(self, value: Any, path: str, page_count: int | None) -> None:
        if not self.require(isinstance(value, dict), path, "must be an object"):
            return
        assert isinstance(value, dict)
        self.validate_id(value.get("id"), f"{path}.id")
        self.require(
            self.is_nonempty_string(value.get("title")),
            f"{path}.title",
            "must be a non-empty string",
        )

        source_pages = value.get("source_pages")
        page_path = f"{path}.source_pages"
        if self.require(
            isinstance(source_pages, list)
            and len(source_pages) == 2
            and all(isinstance(n, int) and not isinstance(n, bool) for n in source_pages),
            page_path,
            "must be an inclusive [start, end] integer range",
        ):
            start, end = source_pages
            if start < 1 or end < start:
                self.error(page_path, "must satisfy 1 <= start <= end")
            if page_count is not None and end > page_count:
                self.error(page_path, f"ends after the source page count ({page_count})")

        objectives = value.get("objectives")
        objective_path = f"{path}.objectives"
        if not self.require(
            self.is_string_list(objectives, nonempty=True),
            objective_path,
            "must be a non-empty list of measurable objectives",
        ):
            objectives = []
        assert isinstance(objectives, list)
        if len(objectives) > 6:
            self.warn(objective_path, "contains more than six objectives; consider splitting the chapter")
        for index, objective in enumerate(objectives):
            if re.search(r"\bunderstand\b", objective, flags=re.IGNORECASE):
                self.warn(
                    f"{objective_path}[{index}]",
                    "uses 'understand'; prefer an observable verb such as explain, predict, or compute",
                )

        prerequisites = value.get("prerequisites", [])
        if not self.is_string_list(prerequisites):
            self.error(f"{path}.prerequisites", "must be a list of non-empty strings")

        concepts = value.get("concepts")
        concepts_path = f"{path}.concepts"
        if not self.require(
            isinstance(concepts, list) and bool(concepts),
            concepts_path,
            "must be a non-empty list",
        ):
            concepts = []
        assert isinstance(concepts, list)
        for index, concept in enumerate(concepts):
            self._validate_concept(concept, f"{concepts_path}[{index}]")

        checks = value.get("self_checks", [])
        checks_path = f"{path}.self_checks"
        if not isinstance(checks, list):
            self.error(checks_path, "must be a list")
            return
        if len(checks) < 2:
            self.warn(checks_path, "has fewer than two self-checks for this chapter")
        for index, check in enumerate(checks):
            self._validate_self_check(check, f"{checks_path}[{index}]")

    def _validate_concept(self, value: Any, path: str) -> None:
        if not self.require(isinstance(value, dict), path, "must be an object"):
            return
        assert isinstance(value, dict)
        self.validate_id(value.get("id"), f"{path}.id")
        self.require(
            self.is_nonempty_string(value.get("title")),
            f"{path}.title",
            "must be a non-empty string",
        )
        self.validate_source_refs(value.get("source_refs"), f"{path}.source_refs", required=True)

        status = value.get("epistemic_status")
        if status is not None and status not in ALLOWED_EPISTEMIC_STATUS:
            self.error(
                f"{path}.epistemic_status",
                f"must be one of {sorted(ALLOWED_EPISTEMIC_STATUS)}",
            )

        misconceptions = value.get("misconceptions", [])
        if not self.is_string_list(misconceptions):
            self.error(f"{path}.misconceptions", "must be a list of non-empty strings")

        interaction = value.get("interaction")
        if interaction is not None:
            self._validate_interaction(interaction, f"{path}.interaction", value.get("source_refs"))

    def _validate_interaction(
        self,
        value: Any,
        path: str,
        inherited_source_refs: Any,
    ) -> None:
        if not self.require(isinstance(value, dict), path, "must be an object"):
            return
        assert isinstance(value, dict)

        interaction_type = value.get("type")
        if not self.require(
            isinstance(interaction_type, str) and interaction_type in ALLOWED_INTERACTIONS,
            f"{path}.type",
            f"must be one of {sorted(ALLOWED_INTERACTIONS)}",
        ):
            return
        assert isinstance(interaction_type, str)
        if interaction_type == "none":
            return

        self.require(
            self.is_nonempty_string(value.get("learning_goal")),
            f"{path}.learning_goal",
            "must be a non-empty string",
        )
        if not self.is_nonempty_string(value.get("predict_prompt")):
            self.warn(
                f"{path}.predict_prompt",
                "is missing; substantial interactions should elicit a prediction",
            )

        if value.get("source_refs") is not None:
            self.validate_source_refs(value.get("source_refs"), f"{path}.source_refs", required=True)
        elif not self.is_string_list(inherited_source_refs, nonempty=True):
            self.error(path, "must inherit or define at least one source reference")

        assumptions = value.get("assumptions")
        if assumptions is None:
            self.warn(f"{path}.assumptions", "is missing; record model assumptions explicitly")
        elif not self.is_string_list(assumptions):
            self.error(f"{path}.assumptions", "must be a list of non-empty strings")

        controls = value.get("controls", [])
        controls_path = f"{path}.controls"
        if not isinstance(controls, list):
            self.error(controls_path, "must be a list")
            controls = []
        if interaction_type in CONTROL_INTERACTIONS and not controls:
            self.warn(controls_path, "is empty; verify that the learner can manipulate meaningful state")
        if len(controls) > 5:
            self.warn(controls_path, "has more than five controls; use progressive disclosure")
        seen_controls: set[str] = set()
        for index, control in enumerate(controls):
            control_path = f"{controls_path}[{index}]"
            if not isinstance(control, dict):
                self.error(control_path, "must be an object")
                continue
            control_id = control.get("id")
            if not self.is_nonempty_string(control_id):
                self.error(f"{control_path}.id", "must be a non-empty string")
            elif not ID_RE.fullmatch(control_id):
                self.error(f"{control_path}.id", "must use a stable lowercase identifier")
            elif control_id in seen_controls:
                self.error(f"{control_path}.id", "duplicates another control in this interaction")
            else:
                seen_controls.add(control_id)
            self.require(
                self.is_nonempty_string(control.get("label")),
                f"{control_path}.label",
                "must be a non-empty string",
            )
            minimum = control.get("min")
            maximum = control.get("max")
            default = control.get("default")
            if minimum is not None and maximum is not None:
                if not all(
                    isinstance(number, (int, float)) and not isinstance(number, bool)
                    for number in (minimum, maximum)
                ):
                    self.error(control_path, "min and max must be numeric")
                elif minimum > maximum:
                    self.error(control_path, "min must not exceed max")
                elif (
                    isinstance(default, (int, float))
                    and not isinstance(default, bool)
                    and not minimum <= default <= maximum
                ):
                    self.error(f"{control_path}.default", "must lie within min and max")

        observables = value.get("observables")
        observables_path = f"{path}.observables"
        if not self.require(
            isinstance(observables, list) and bool(observables),
            observables_path,
            "must be a non-empty list",
        ):
            observables = []
        assert isinstance(observables, list)
        for index, observable in enumerate(observables):
            observable_path = f"{observables_path}[{index}]"
            if isinstance(observable, str):
                if not observable.strip():
                    self.error(observable_path, "must not be empty")
                continue
            if not isinstance(observable, dict):
                self.error(observable_path, "must be a string or object")
                continue
            self.require(
                self.is_nonempty_string(observable.get("id")),
                f"{observable_path}.id",
                "must be a non-empty string",
            )
            self.require(
                self.is_nonempty_string(observable.get("label")),
                f"{observable_path}.label",
                "must be a non-empty string",
            )

        test_cases = value.get("test_cases", [])
        tests_path = f"{path}.test_cases"
        if not isinstance(test_cases, list):
            self.error(tests_path, "must be a list")
            test_cases = []
        if interaction_type in TESTABLE_INTERACTIONS and not test_cases:
            self.warn(tests_path, "is empty; add deterministic model test vectors")
        for index, case in enumerate(test_cases):
            case_path = f"{tests_path}[{index}]"
            if not isinstance(case, dict):
                self.error(case_path, "must be an object")
                continue
            self.require(
                self.is_nonempty_string(case.get("name")),
                f"{case_path}.name",
                "must be a non-empty string",
            )
            if not isinstance(case.get("inputs"), dict):
                self.error(f"{case_path}.inputs", "must be an object")
            if not isinstance(case.get("expected"), dict):
                self.error(f"{case_path}.expected", "must be an object")
            tolerance = case.get("tolerance")
            if tolerance is not None and not (
                isinstance(tolerance, (int, float))
                and not isinstance(tolerance, bool)
                and tolerance >= 0
            ):
                self.error(f"{case_path}.tolerance", "must be a non-negative number")

    def _validate_self_check(self, value: Any, path: str) -> None:
        if not self.require(isinstance(value, dict), path, "must be an object"):
            return
        assert isinstance(value, dict)
        self.validate_id(value.get("id"), f"{path}.id")
        self.require(
            self.is_nonempty_string(value.get("prompt")),
            f"{path}.prompt",
            "must be a non-empty string",
        )
        if value.get("answer") is None and value.get("grading_rule") is None:
            self.error(path, "must define answer or grading_rule")
        self.require(
            self.is_nonempty_string(value.get("explanation")),
            f"{path}.explanation",
            "must provide immediate explanatory feedback",
        )
        self.validate_source_refs(value.get("source_refs"), f"{path}.source_refs", required=True)
        if not self.is_nonempty_string(value.get("remediation")):
            self.warn(f"{path}.remediation", "is missing; add a targeted review destination")

    def _validate_tutor(self, value: Any) -> None:
        if value is None:
            return
        path = "$.grounded_tutor"
        if not self.require(isinstance(value, dict), path, "must be an object"):
            return
        assert isinstance(value, dict)
        enabled = value.get("enabled")
        if enabled is not None and not isinstance(enabled, bool):
            self.error(f"{path}.enabled", "must be a boolean")
        if enabled is True and value.get("citation_required") is not True:
            self.error(
                f"{path}.citation_required",
                "must be true when the grounded tutor is enabled",
            )


def print_text(path: Path, validator: Validator) -> None:
    for issue in validator.errors + validator.warnings:
        print(f"{issue.level.upper():7} {issue.path}: {issue.message}")
    print(
        f"Validated {path}: "
        f"{len(validator.errors)} error(s), {len(validator.warnings)} warning(s)."
    )


def print_json(path: Path, validator: Validator) -> None:
    report = {
        "file": str(path),
        "valid": not validator.errors,
        "errors": [asdict(issue) for issue in validator.errors],
        "warnings": [asdict(issue) for issue in validator.warnings],
        "summary": {
            "error_count": len(validator.errors),
            "warning_count": len(validator.warnings),
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


def parse_args(argv: Iterable[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="Path to tutorial-manifest.json")
    parser.add_argument("--json", action="store_true", help="Emit a JSON validation report")
    parser.add_argument(
        "--strict-warnings",
        action="store_true",
        help="Return a non-zero status when warnings are present",
    )
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        raw = args.manifest.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"ERROR   {args.manifest}: {exc}", file=sys.stderr)
        return 2

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        print(
            f"ERROR   {args.manifest}:{exc.lineno}:{exc.colno}: invalid JSON: {exc.msg}",
            file=sys.stderr,
        )
        return 2

    validator = Validator()
    validator.validate(data)
    if args.json:
        print_json(args.manifest, validator)
    else:
        print_text(args.manifest, validator)

    if validator.errors:
        return 1
    if args.strict_warnings and validator.warnings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
