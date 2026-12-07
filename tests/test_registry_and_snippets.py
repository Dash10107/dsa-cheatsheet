"""Verify registry.json and generated VS Code snippet packs stay valid and in sync."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_registry_and_snippets_in_sync() -> None:
    res = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_registry.py"), "--check"],
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0, res.stderr + res.stdout


def test_registry_files_exist_and_prefixes_unique() -> None:
    reg = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    assert reg["schema_version"] == 1
    templates = reg["templates"]
    assert len(templates) >= 25

    seen_ids: set[str] = set()
    seen_prefixes: set[str] = set()
    for item in templates:
        assert item["id"] not in seen_ids
        seen_ids.add(item["id"])
        assert item["prefix"] not in seen_prefixes
        seen_prefixes.add(item["prefix"])
        assert item["files"], f"{item['id']} has no files"
        for rel in item["files"].values():
            assert (ROOT / rel).exists(), f"Missing {rel}"


def test_vscode_snippet_files_valid_and_unique_prefixes() -> None:
    for fname in (
        "dsa-cheatsheet-python.code-snippets",
        "dsa-cheatsheet-cpp.code-snippets",
        "dsa-cheatsheet-java.code-snippets",
    ):
        data = json.loads((ROOT / "snippets" / fname).read_text(encoding="utf-8"))
        assert isinstance(data, dict) and len(data) > 0
        seen: set[str] = set()
        for name, spec in data.items():
            assert "prefix" in spec and "body" in spec and "scope" in spec, name
            prefixes = spec["prefix"] if isinstance(spec["prefix"], list) else [spec["prefix"]]
            for p in prefixes:
                assert p not in seen, f"Duplicate prefix '{p}' in {fname}"
                seen.add(p)
