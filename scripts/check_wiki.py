#!/usr/bin/env python3
"""Lightweight health checks for the Markdown wiki."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path


WIKI_LINK_RE = re.compile(r"(?<!!)\[\[([^\]\n]+)\]\]")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
CONTENT_DIRS = {"sources", "concepts", "entities", "analyses"}
SPECIAL_FILES = {"index.md", "log.md"}


@dataclass(frozen=True)
class Page:
    path: Path
    rel_no_suffix: str
    stem: str
    text: str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=".",
        help="Repository root containing the wiki directory. Default: current directory.",
    )
    parser.add_argument(
        "--strict-orphans",
        action="store_true",
        help="Treat orphan content pages as blocking errors instead of warnings.",
    )
    return parser.parse_args()


def load_pages(wiki_dir: Path) -> list[Page]:
    pages = []
    for path in sorted(wiki_dir.rglob("*.md")):
        rel = path.relative_to(wiki_dir)
        if rel.parts and rel.parts[0] == "templates":
            continue
        text = path.read_text(encoding="utf-8")
        pages.append(
            Page(
                path=path,
                rel_no_suffix=rel.with_suffix("").as_posix(),
                stem=path.stem,
                text=text,
            )
        )
    return pages


def link_target(raw_link: str) -> str | None:
    target = raw_link.split("|", 1)[0].split("#", 1)[0].strip()
    if not target:
        return None
    if target.endswith(".md"):
        target = target[:-3]
    return target.strip("/")


def frontmatter(text: str) -> dict[str, str] | None:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None

    data = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip()
    return data


def is_content_page(page: Page, wiki_dir: Path) -> bool:
    rel = page.path.relative_to(wiki_dir)
    return bool(rel.parts) and rel.parts[0] in CONTENT_DIRS


def required_frontmatter_keys(page_type: str | None) -> set[str]:
    common = {"type", "title", "status", "created", "updated"}
    if page_type == "source":
        return common | {"source_kind", "raw_path"}
    return common | {"sources"}


def resolve_target(
    target: str,
    rel_paths: set[str],
    stems: Counter[str],
    stem_to_rel: dict[str, str],
) -> tuple[str | None, str | None]:
    if target in rel_paths:
        return target, None
    if stems[target] == 1:
        return stem_to_rel[target], None
    if stems[target] > 1:
        return None, f"ambiguous link target [[{target}]]"
    return None, f"broken link target [[{target}]]"


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    wiki_dir = root / "wiki"

    if not wiki_dir.is_dir():
        print(f"ERROR: wiki directory not found: {wiki_dir}", file=sys.stderr)
        return 1

    pages = load_pages(wiki_dir)
    rel_paths = {page.rel_no_suffix for page in pages}
    stems = Counter(page.stem for page in pages)
    stem_to_rel = {page.stem: page.rel_no_suffix for page in pages if stems[page.stem] == 1}

    errors: list[str] = []
    warnings: list[str] = []
    inbound: dict[str, int] = defaultdict(int)
    link_count = 0

    for page in pages:
        for raw_link in WIKI_LINK_RE.findall(page.text):
            target = link_target(raw_link)
            if target is None:
                continue
            link_count += 1
            resolved, issue = resolve_target(target, rel_paths, stems, stem_to_rel)
            if resolved is not None:
                inbound[resolved] += 1
            elif issue is not None:
                errors.append(f"{page.path.relative_to(root)}: {issue}")

        if is_content_page(page, wiki_dir):
            fm = frontmatter(page.text)
            if fm is None:
                errors.append(f"{page.path.relative_to(root)}: missing YAML frontmatter")
                continue
            missing = sorted(required_frontmatter_keys(fm.get("type")) - set(fm))
            if missing:
                errors.append(
                    f"{page.path.relative_to(root)}: missing frontmatter keys: "
                    + ", ".join(missing)
                )

    for page in pages:
        rel = page.path.relative_to(wiki_dir)
        if rel.name in SPECIAL_FILES or rel.parts[0] == "templates":
            continue
        if page.rel_no_suffix == "overview":
            continue
        if is_content_page(page, wiki_dir) and inbound[page.rel_no_suffix] == 0:
            message = f"{page.path.relative_to(root)}: no inbound wiki links"
            if args.strict_orphans:
                errors.append(message)
            else:
                warnings.append(message)

    print("LLM wiki check")
    print(f"Root: {root}")
    print(f"Pages checked: {len(pages)}")
    print(f"Wiki links checked: {link_count}")

    if warnings:
        print("\nWarnings:")
        for warning in warnings:
            print(f"- {warning}")

    if errors:
        print("\nErrors:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("\nNo blocking issues found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
