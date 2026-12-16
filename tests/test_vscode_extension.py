"""Keep the VS Code extension in step with the packages and the snippet files."""

from __future__ import annotations

import json
import re
import subprocess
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


def test_extension_command_and_loader() -> None:
    """Verify extension.js wires DSA: Search & Insert Template and prioritizes active language."""
    manifest = json.loads((EXT / "package.json").read_text())
    assert manifest["main"] == "./extension.js"
    cmds = {c["command"]: c["title"] for c in manifest["contributes"]["commands"]}
    assert cmds["dsaTemplates.searchAndInsert"] == "DSA: Search & Insert Template"
    assert (EXT / "extension.js").exists()

    # Load from repo root (which hosts snippets/) via Node to verify extension.js cleanly.
    script = (
        f"const ext = require({json.dumps(str(EXT / 'extension.js'))});"
        f"const cppFirst = ext.loadSnippetItems({json.dumps(str(ROOT))}, 'cpp');"
        f"const javaFirst = ext.loadSnippetItems({json.dumps(str(ROOT))}, 'java');"
        "if (cppFirst.length < 50) process.exit(2);"
        "if (cppFirst[0].languageId !== 'cpp') process.exit(3);"
        "if (javaFirst[0].languageId !== 'java') process.exit(4);"
        "if (!cppFirst.some((i) => i.prefixes.includes('cpq') && i.body.length > 0)) process.exit(5);"
        "console.log(JSON.stringify({total: cppFirst.length, firstCpp: cppFirst[0].label}));"
    )
    res = subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True)
    payload = json.loads(res.stdout)
    assert payload["total"] >= 50
