#!/usr/bin/env python3
"""Validate structural accessibility and internal links in a static tutorial site.

The checker is intentionally dependency-free. It catches deterministic release
problems, but it does not replace browser, screen-reader, or visual testing.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import unquote, urlsplit

EXTERNAL_SCHEMES = {"http", "https", "mailto", "tel", "data", "blob"}
FORM_CONTROLS = {"input", "select", "textarea"}
OFFLINE_ASSET_TAGS = {"script", "img", "iframe", "audio", "video", "source"}


@dataclass(frozen=True)
class Issue:
    level: str
    file: str
    line: int | None
    message: str


@dataclass
class Link:
    href: str
    line: int


@dataclass
class Control:
    tag: str
    line: int
    attrs: dict[str, str]
    implicit_label: bool


@dataclass
class Button:
    line: int
    attrs: dict[str, str]
    text: str = ""


class DocumentParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title_parts: list[str] = []
        self.title_depth = 0
        self.html_lang: str | None = None
        self.has_viewport = False
        self.main_count = 0
        self.h1_count = 0
        self.ids: list[tuple[str, int]] = []
        self.links: list[Link] = []
        self.images: list[tuple[int, dict[str, str]]] = []
        self.controls: list[Control] = []
        self.labels_for: set[str] = set()
        self.buttons: list[Button] = []
        self._button_stack: list[Button] = []
        self._label_depth = 0
        self.target_blank: list[tuple[int, dict[str, str]]] = []
        self.external_assets: list[tuple[int, str, str]] = []

    @staticmethod
    def _attrs(attrs: list[tuple[str, str | None]]) -> dict[str, str]:
        return {key.lower(): (value or "") for key, value in attrs}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        values = self._attrs(attrs)
        line = self.getpos()[0]

        element_id = values.get("id")
        if element_id:
            self.ids.append((element_id, line))

        if tag == "html":
            self.html_lang = values.get("lang") or None
        elif tag == "title":
            self.title_depth += 1
        elif tag == "meta":
            if values.get("name", "").lower() == "viewport" and values.get("content", "").strip():
                self.has_viewport = True
        elif tag == "main" or values.get("role", "").lower() == "main":
            self.main_count += 1
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "a":
            href = values.get("href")
            if href is not None:
                self.links.append(Link(href=href, line=line))
            if values.get("target", "").lower() == "_blank":
                self.target_blank.append((line, values))
        elif tag == "img":
            self.images.append((line, values))

        if tag == "label":
            label_for = values.get("for")
            if label_for:
                self.labels_for.add(label_for)
            self._label_depth += 1

        if tag in FORM_CONTROLS:
            self.controls.append(
                Control(
                    tag=tag,
                    line=line,
                    attrs=values,
                    implicit_label=self._label_depth > 0,
                )
            )

        if tag == "button":
            button = Button(line=line, attrs=values)
            self._button_stack.append(button)

        if tag in OFFLINE_ASSET_TAGS:
            src = values.get("src")
            if src:
                self._record_external_asset(line, tag, src)
        elif tag == "link":
            href = values.get("href")
            rel = values.get("rel", "").lower().split()
            if href and any(item in rel for item in ("stylesheet", "preload", "modulepreload", "icon")):
                self._record_external_asset(line, tag, href)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "title" and self.title_depth:
            self.title_depth -= 1
        elif tag == "label" and self._label_depth:
            self._label_depth -= 1
        elif tag == "button" and self._button_stack:
            self.buttons.append(self._button_stack.pop())

    def handle_data(self, data: str) -> None:
        if self.title_depth:
            self.title_parts.append(data)
        if self._button_stack:
            for button in self._button_stack:
                button.text += data

    def _record_external_asset(self, line: int, tag: str, value: str) -> None:
        split = urlsplit(value)
        if split.scheme.lower() in {"http", "https"} or value.startswith("//"):
            self.external_assets.append((line, tag, value))

    @property
    def title(self) -> str:
        return " ".join(part.strip() for part in self.title_parts if part.strip()).strip()


class SiteValidator:
    def __init__(self, root: Path, *, offline: bool = False) -> None:
        self.root = root.resolve()
        self.offline = offline
        self.errors: list[Issue] = []
        self.warnings: list[Issue] = []
        self.documents: dict[Path, DocumentParser] = {}

    def error(self, file: Path, line: int | None, message: str) -> None:
        self.errors.append(Issue("error", self._display(file), line, message))

    def warn(self, file: Path, line: int | None, message: str) -> None:
        self.warnings.append(Issue("warning", self._display(file), line, message))

    def _display(self, file: Path) -> str:
        try:
            return file.resolve().relative_to(self.root).as_posix()
        except ValueError:
            return str(file)

    def validate(self) -> None:
        if not self.root.exists() or not self.root.is_dir():
            self.error(self.root, None, "site root does not exist or is not a directory")
            return

        index = self.root / "index.html"
        if not index.is_file():
            self.error(index, None, "root index.html is missing")

        html_files = sorted(path for path in self.root.rglob("*.html") if path.is_file())
        if not html_files:
            self.error(self.root, None, "no HTML files were found")
            return

        for file in html_files:
            parser = self._parse(file)
            if parser is not None:
                self.documents[file.resolve()] = parser

        for file, parser in self.documents.items():
            self._validate_document(file, parser)

        for file, parser in self.documents.items():
            self._validate_links(file, parser)

    def _parse(self, file: Path) -> DocumentParser | None:
        try:
            text = file.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            self.error(file, None, f"is not valid UTF-8: {exc}")
            return None
        except OSError as exc:
            self.error(file, None, f"could not be read: {exc}")
            return None

        parser = DocumentParser()
        try:
            parser.feed(text)
            parser.close()
        except Exception as exc:  # HTMLParser can surface malformed entities or callbacks.
            self.error(file, None, f"could not be parsed: {exc}")
            return None
        return parser

    def _validate_document(self, file: Path, parser: DocumentParser) -> None:
        if not parser.title:
            self.error(file, None, "document title is missing or empty")
        if not parser.html_lang:
            self.error(file, None, "<html> is missing a non-empty lang attribute")
        if not parser.has_viewport:
            self.error(file, None, "viewport metadata is missing")
        if parser.main_count == 0:
            self.error(file, None, "no <main> element or role=main region was found")
        elif parser.main_count > 1:
            self.error(file, None, f"contains {parser.main_count} main regions; expected one")
        if parser.h1_count == 0:
            self.error(file, None, "no <h1> was found")
        elif parser.h1_count > 1:
            self.warn(file, None, f"contains {parser.h1_count} <h1> elements; verify the hierarchy")

        seen_ids: dict[str, int] = {}
        for element_id, line in parser.ids:
            if element_id in seen_ids:
                self.error(
                    file,
                    line,
                    f"duplicate id {element_id!r}; first occurrence is on line {seen_ids[element_id]}",
                )
            else:
                seen_ids[element_id] = line

        for line, attrs in parser.images:
            if "alt" not in attrs:
                self.error(file, line, "<img> is missing an alt attribute")

        ids = {element_id for element_id, _ in parser.ids}
        for control in parser.controls:
            input_type = control.attrs.get("type", "").lower()
            if control.tag == "input" and input_type == "hidden":
                continue
            control_id = control.attrs.get("id")
            labelledby = control.attrs.get("aria-labelledby", "").split()
            has_labelledby = bool(labelledby)
            has_name = any(
                control.attrs.get(key, "").strip()
                for key in ("aria-label", "title")
            )
            has_explicit = bool(control_id and control_id in parser.labels_for)
            if not (control.implicit_label or has_explicit or has_labelledby or has_name):
                self.error(file, control.line, f"<{control.tag}> has no accessible label")
            for referenced_id in labelledby:
                if referenced_id not in ids:
                    self.error(
                        file,
                        control.line,
                        f"aria-labelledby references missing id {referenced_id!r}",
                    )

        for button in parser.buttons:
            accessible_text = button.text.strip()
            if not accessible_text and not any(
                button.attrs.get(key, "").strip()
                for key in ("aria-label", "aria-labelledby", "title")
            ):
                self.error(file, button.line, "<button> has no accessible name")

        for line, attrs in parser.target_blank:
            rel = set(attrs.get("rel", "").lower().split())
            if not ({"noopener", "noreferrer"} & rel):
                self.warn(file, line, 'target="_blank" should include rel="noopener"')

        if self.offline:
            for line, tag, value in parser.external_assets:
                self.error(file, line, f"offline mode forbids external <{tag}> asset: {value}")

    def _validate_links(self, file: Path, parser: DocumentParser) -> None:
        current_ids = {element_id for element_id, _ in parser.ids}
        for link in parser.links:
            href = link.href.strip()
            if not href:
                self.warn(file, link.line, "empty href")
                continue
            if href == "#":
                self.warn(file, link.line, "placeholder href '#' has no destination")
                continue

            split = urlsplit(href)
            scheme = split.scheme.lower()
            if scheme in EXTERNAL_SCHEMES or href.startswith("//"):
                continue
            if scheme == "javascript":
                self.warn(file, link.line, "javascript: link should be replaced with a button")
                continue
            if scheme:
                self.warn(file, link.line, f"unrecognized link scheme {scheme!r}; not checked")
                continue

            decoded_path = unquote(split.path)
            fragment = unquote(split.fragment)
            if not decoded_path:
                if fragment and fragment not in current_ids:
                    self.error(file, link.line, f"missing same-page anchor #{fragment}")
                continue

            destination = self._resolve_destination(file, decoded_path)
            if destination is None:
                self.error(file, link.line, f"internal target does not exist: {href}")
                continue

            try:
                destination.resolve().relative_to(self.root)
            except ValueError:
                self.error(file, link.line, f"internal link escapes the site root: {href}")
                continue

            if fragment and destination.suffix.lower() in {".html", ".htm"}:
                document = self.documents.get(destination.resolve())
                if document is None:
                    self.error(file, link.line, f"HTML target was not parsed: {href}")
                    continue
                destination_ids = {element_id for element_id, _ in document.ids}
                if fragment not in destination_ids:
                    self.error(file, link.line, f"missing anchor #{fragment} in {self._display(destination)}")

    def _resolve_destination(self, current_file: Path, raw_path: str) -> Path | None:
        if raw_path.startswith("/"):
            candidate = self.root / raw_path.lstrip("/")
        else:
            candidate = current_file.parent / raw_path
        candidate = Path(os.path.normpath(candidate))

        candidates: list[Path] = []
        if raw_path.endswith("/"):
            candidates.append(candidate / "index.html")
        else:
            candidates.append(candidate)
            if candidate.suffix == "":
                candidates.append(candidate.with_suffix(".html"))
                candidates.append(candidate / "index.html")

        for item in candidates:
            if item.is_file():
                return item.resolve()
        return None


def parse_args(argv: Iterable[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Production static-site root")
    parser.add_argument("--json", action="store_true", help="Emit a JSON validation report")
    parser.add_argument(
        "--offline",
        action="store_true",
        help="Fail when pages load HTTP(S) scripts, stylesheets, media, or frames",
    )
    parser.add_argument(
        "--strict-warnings",
        action="store_true",
        help="Return a non-zero status when warnings are present",
    )
    return parser.parse_args(argv)


def print_text(root: Path, validator: SiteValidator) -> None:
    issues = validator.errors + validator.warnings
    for issue in issues:
        location = issue.file
        if issue.line is not None:
            location += f":{issue.line}"
        print(f"{issue.level.upper():7} {location}: {issue.message}")
    print(
        f"Validated {root}: {len(validator.documents)} HTML file(s), "
        f"{len(validator.errors)} error(s), {len(validator.warnings)} warning(s)."
    )


def print_json(root: Path, validator: SiteValidator) -> None:
    report: dict[str, Any] = {
        "root": str(root),
        "valid": not validator.errors,
        "html_file_count": len(validator.documents),
        "errors": [asdict(issue) for issue in validator.errors],
        "warnings": [asdict(issue) for issue in validator.warnings],
        "summary": {
            "error_count": len(validator.errors),
            "warning_count": len(validator.warnings),
        },
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    validator = SiteValidator(args.root, offline=args.offline)
    validator.validate()

    if args.json:
        print_json(args.root, validator)
    else:
        print_text(args.root, validator)

    if validator.errors:
        return 1
    if args.strict_warnings and validator.warnings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
