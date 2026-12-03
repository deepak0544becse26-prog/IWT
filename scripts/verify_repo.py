#!/usr/bin/env python3
"""Verify internal links, asset references, and HTML5/accessibility basics across all lab pages."""

from html.parser import HTMLParser
import os
from pathlib import Path
import sys
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
SKIP_FILES = {ROOT / "lab-39-40-debugging-validation" / "buggy.html"}


class PageAuditor(HTMLParser):
    """Collect structural, accessibility, and local link data for a single HTML file."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.has_doctype = False
        self.html_lang = None
        self.has_viewport = False
        self.title_text = ""
        self.in_title = False
        self.h1_count = 0
        self.ids: set[str] = set()
        self.links: list[tuple[str, str]] = []
        self.missing_alt: list[str] = []
        self.inputs_missing_label: list[str] = []
        self.labels_for: set[str] = set()
        self.input_ids: list[tuple[str, str]] = []

    def handle_decl(self, decl: str) -> None:
        if decl.strip().lower() == "doctype html":
            self.has_doctype = True

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if "id" in attr_map and attr_map["id"]:
            self.ids.add(attr_map["id"])

        if tag == "html":
            self.html_lang = attr_map.get("lang")
        elif tag == "meta" and attr_map.get("name") == "viewport":
            self.has_viewport = True
        elif tag == "title":
            self.in_title = True
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "img":
            if "alt" not in attr_map or attr_map["alt"] is None:
                self.missing_alt.append(attr_map.get("src", "<unknown>"))
        elif tag == "label" and attr_map.get("for"):
            self.labels_for.add(attr_map["for"])
        elif tag in {"input", "select", "textarea"}:
            input_type = (attr_map.get("type") or "").lower()
            if input_type not in {"hidden", "submit", "reset", "button"}:
                el_id = attr_map.get("id") or ""
                if not el_id and "aria-label" not in attr_map and "aria-labelledby" not in attr_map:
                    self.inputs_missing_label.append(f"<{tag} name={attr_map.get('name')}>")
                elif el_id:
                    self.input_ids.append((tag, el_id))

        for attr_name in ("href", "src"):
            val = attr_map.get(attr_name)
            if val is not None and not (tag == "link" and attr_map.get("rel") == "canonical"):
                self.links.append((tag, val))

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_text += data


def audit_file(html_path: Path, all_ids: dict[Path, set[str]]) -> list[str]:
    issues: list[str] = []
    rel = html_path.relative_to(ROOT)
    text = html_path.read_text(encoding="utf-8")

    auditor = PageAuditor()
    auditor.feed(text)
    all_ids[html_path] = auditor.ids

    if not auditor.has_doctype:
        issues.append(f"{rel}: missing <!DOCTYPE html>")
    if not auditor.html_lang:
        issues.append(f"{rel}: missing lang attribute on <html>")
    if not auditor.has_viewport:
        issues.append(f"{rel}: missing viewport meta tag")
    if not auditor.title_text.strip():
        issues.append(f"{rel}: missing or empty <title>")
    if auditor.h1_count != 1:
        issues.append(f"{rel}: expected exactly 1 <h1>, found {auditor.h1_count}")
    for src in auditor.missing_alt:
        issues.append(f"{rel}: <img> missing alt attribute ({src})")
    for item in auditor.inputs_missing_label:
        issues.append(f"{rel}: form control missing id/label ({item})")
    for tag, el_id in auditor.input_ids:
        if el_id not in auditor.labels_for:
            issues.append(f"{rel}: <{tag} id='{el_id}'> has no matching <label for='{el_id}'>")

    for tag, raw_url in auditor.links:
        if not raw_url or raw_url.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:")):
            continue
        parsed = urlparse(raw_url)
        if parsed.path == "":
            target = html_path
        else:
            target = (html_path.parent / parsed.path).resolve()
        if not target.exists():
            issues.append(f"{rel}: broken <{tag}> reference -> {raw_url}")
        elif parsed.fragment and target == html_path and parsed.fragment not in auditor.ids:
            issues.append(f"{rel}: broken fragment '#{parsed.fragment}'")

    return issues


def main() -> int:
    html_files = sorted(p for p in ROOT.rglob("*.html") if p not in SKIP_FILES)
    if not html_files:
        print("No HTML files found.", file=sys.stderr)
        return 1

    all_ids: dict[Path, set[str]] = {}
    all_issues: list[str] = []

    for html_file in html_files:
        all_issues.extend(audit_file(html_file, all_ids))

    print(f"Audited {len(html_files)} HTML files (skipped {len(SKIP_FILES)} intentional buggy demo).")
    if all_issues:
        print("\nIssues found:")
        for issue in all_issues:
            print(f"  - {issue}")
        return 1

    print("PASS: All internal links, assets, doctypes, headings, alt attributes, and form labels verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
