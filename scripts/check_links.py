#!/usr/bin/env python3
"""Verify all relative links in Markdown files resolve to existing files or directories."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]*`")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def check_markdown_file(md_path: Path) -> list[str]:
    text = md_path.read_text(encoding="utf-8", errors="replace")
    cleaned = INLINE_CODE_RE.sub("", FENCED_CODE_RE.sub("", text))

    errors: list[str] = []
    for match in LINK_RE.finditer(cleaned):
        raw_target = match.group(1).strip()
        if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        # Strip optional title and fragment
        target_part = raw_target.split()[0].split("#", 1)[0]
        if not target_part:
            continue
        target_part = unquote(target_part)
        resolved = (md_path.parent / target_part).resolve()
        if not resolved.exists():
            errors.append(
                f"{md_path.relative_to(ROOT)}: broken link -> {raw_target}"
            )
    return errors


def main() -> int:
    md_files = sorted(
        p for p in ROOT.rglob("*.md") if ".git" not in p.parts
    )
    errors: list[str] = []
    for md_path in md_files:
        errors.extend(check_markdown_file(md_path))

    print(f"[links] checked {len(md_files)} markdown files ({len(errors)} broken links)")
    if errors:
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
