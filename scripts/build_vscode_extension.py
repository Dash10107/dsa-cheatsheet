#!/usr/bin/env python3
"""
Prepare `vscode-extension/` for packaging by copying in the generated snippet files and LICENSE,
and checking that the extension version matches the Python/npm package version.

Usage:
    python3 scripts/build_vscode_extension.py
    cd vscode-extension && npx --yes @vscode/vsce package
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXT = ROOT / "vscode-extension"


def package_version() -> str:
    match = re.search(
        r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M
    )
    if not match:
        raise SystemExit("Could not find version in pyproject.toml")
    return match.group(1)


def main() -> int:
    manifest_path = EXT / "package.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    version = package_version()
    if manifest["version"] != version:
        print(
            f"vscode-extension/package.json version {manifest['version']} does not match "
            f"pyproject.toml version {version}. Update it before packaging.",
            file=sys.stderr,
        )
        return 1

    snippets_out = EXT / "snippets"
    if snippets_out.exists():
        shutil.rmtree(snippets_out)
    snippets_out.mkdir()
    for entry in manifest["contributes"]["snippets"]:
        name = Path(entry["path"]).name
        src = ROOT / "snippets" / name
        if not src.exists():
            print(f"Missing snippet file {src.relative_to(ROOT)}", file=sys.stderr)
            return 1
        shutil.copy2(src, snippets_out / name)

    shutil.copy2(ROOT / "LICENSE", EXT / "LICENSE")

    icon = EXT / "icon.png"
    if icon.exists() and manifest.get("icon") != "icon.png":
        print(
            'Note: vscode-extension/icon.png exists; add "icon": "icon.png" to package.json to use it.'
        )

    print(f"[vscode] prepared vscode-extension/ (version {version})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
