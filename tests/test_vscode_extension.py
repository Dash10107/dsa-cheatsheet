"""Keep the VS Code extension in step with the packages and the snippet files."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXT = ROOT / "vscode-extension"


def test_versions_match() -> None:
    pyproject = re.search(r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(), re.M)
    assert pyproject is not None
    npm = json.loads((ROOT / "package.json").read_text())["version"]
    ext = json.loads((EXT / "package.json").read_text())["version"]
    assert pyproject.group(1) == npm == ext, (
        "Bump the version in pyproject.toml, package.json and vscode-extension/package.json together"
    )


def test_contributed_snippet_files_exist() -> None:
    manifest = json.loads((EXT / "package.json").read_text())
    for entry in manifest["contributes"]["snippets"]:
        assert (ROOT / "snippets" / Path(entry["path"]).name).exists(), entry["path"]


def test_readme_triggers_exist() -> None:
    """Every trigger listed in the extension README's table must be a real snippet prefix."""
    prefixes: set[str] = set()
    for path in (ROOT / "snippets").glob("*.code-snippets"):
        for snippet in json.loads(path.read_text()).values():
            prefix = snippet["prefix"]
            prefixes.update(prefix if isinstance(prefix, list) else [prefix])
    readme = (EXT / "README.md").read_text()
    rows = [line for line in readme.splitlines() if line.startswith("| `")]
    assert rows, "expected a trigger table in vscode-extension/README.md"
    for row in rows:
        first_cell = row.split("|")[1]
        for trigger in re.findall(r"`([^`]+)`", first_cell):
            assert trigger in prefixes, (
                f"README lists trigger {trigger!r}, which no snippet defines"
            )
