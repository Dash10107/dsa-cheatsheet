"""Catalog loader and template resolver (works both from repo checkout and installed wheel)."""

from __future__ import annotations

import json
import re
from difflib import get_close_matches
from pathlib import Path
from typing import Any

LANG_ALIASES = {
    "py": "py",
    "python": "py",
    "cpp": "cpp",
    "c++": "cpp",
    "cc": "cpp",
    "java": "java",
}


def get_asset_root() -> Path:
    """Locate bundled templates (installed wheel) or repository root (editable / local checkout)."""
    pkg_dir = Path(__file__).resolve().parent
    bundled = pkg_dir / "_bundle"
    if (bundled / "registry.json").exists():
        return bundled
    repo_root = pkg_dir.parent
    if (repo_root / "registry.json").exists():
        return repo_root
    raise FileNotFoundError(
        "Could not locate registry.json. Run `python3 scripts/build_registry.py` if developing locally."
    )


def load_registry() -> dict[str, Any]:
    root = get_asset_root()
    return json.loads((root / "registry.json").read_text(encoding="utf-8"))


def normalize_lang(lang: str) -> str:
    key = lang.strip().lower()
    if key not in LANG_ALIASES:
        raise ValueError(f"Unsupported language '{lang}'. Choose from: py, cpp, java.")
    return LANG_ALIASES[key]


def find_template(query: str) -> dict[str, Any] | None:
    """Resolve template by exact id, prefix (`dsa-bit`), short_prefix (`bit`), or unique substring."""
    q = query.strip().lower()
    templates = load_registry()["templates"]

    for item in templates:
        if q in {
            item["id"].lower(),
            item["prefix"].lower(),
            item.get("short_prefix", "").lower(),
        }:
            return item

    # Unique prefix/substring fallback for ergonomic CLI use (e.g. `dsa get seg`)
    matches = [
        item
        for item in templates
        if q in item["id"].lower()
        or q in item["prefix"].lower()
        or q in item.get("short_prefix", "").lower()
    ]
    if len(matches) == 1:
        return matches[0]
    return None


def search_templates(query: str = "", category: str | None = None) -> list[dict[str, Any]]:
    """Filter templates by optional category and free-text query across id, prefixes, tags, and description."""
    q = query.strip().lower()
    cat = category.strip().lower() if category else None
    results: list[dict[str, Any]] = []
    for item in load_registry()["templates"]:
        if cat and item["category"].lower() != cat:
            continue
        if q:
            haystack = " ".join(
                [
                    item["id"],
                    item["name"],
                    item["prefix"],
                    item.get("short_prefix", ""),
                    item["description"],
                    *item.get("tags", []),
                ]
            ).lower()
            if q not in haystack:
                continue
        results.append(item)
    return results


def suggest_templates(query: str, limit: int = 5) -> list[dict[str, Any]]:
    """Suggest templates whose IDs or prefixes are close to a misspelled query."""
    q = query.strip().lower()
    if not q or limit <= 0:
        return []

    aliases: dict[str, dict[str, Any]] = {}
    for item in load_registry()["templates"]:
        for alias in (item["id"], item["prefix"], item.get("short_prefix", "")):
            if alias:
                aliases.setdefault(alias.lower(), item)

    matches = get_close_matches(q, list(aliases), n=limit, cutoff=0.6)
    suggestions: list[dict[str, Any]] = []
    seen: set[str] = set()
    for match in matches:
        item = aliases[match]
        if item["id"] not in seen:
            suggestions.append(item)
            seen.add(item["id"])
    return suggestions


def strip_smoke_main(code: str, lang: str) -> str:
    """Remove standalone smoke-test main blocks so copied templates paste cleanly into contests."""
    text = code.replace("\r\n", "\n").strip()
    if lang == "py":
        idx = text.find('\nif __name__ == "__main__":')
        if idx == -1:
            idx = text.find("\nif __name__ == '__main__':")
        if idx != -1:
            text = text[:idx].rstrip()
    elif lang == "cpp":
        match = re.search(r"\nint\s+main\s*\([^)]*\)\s*\{", text)
        if match:
            text = text[: match.start()].rstrip()
    elif lang == "java":
        start = text.find("\n    // BEGIN TEMPLATE SMOKE TESTS")
        end = text.find("\n    // END TEMPLATE SMOKE TESTS", start)
        if start != -1 and end != -1:
            marker_end = end + len("\n    // END TEMPLATE SMOKE TESTS")
            text = (text[:start] + text[marker_end:]).rstrip()
    return text + "\n"


def read_template_code(item: dict[str, Any], lang: str, full: bool = False) -> str:
    norm = normalize_lang(lang)
    files = item["files"]
    if norm not in files:
        avail = ", ".join(sorted(files.keys()))
        raise KeyError(
            f"Template '{item['id']}' does not have a '{norm}' version yet (available: {avail})."
        )
    root = get_asset_root()
    raw = (root / files[norm]).read_text(encoding="utf-8", errors="replace")
    if full or item["category"] == "starter":
        return raw
    return strip_smoke_main(raw, norm)
