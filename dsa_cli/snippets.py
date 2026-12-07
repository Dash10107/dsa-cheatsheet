"""Cross-platform VS Code / Cursor / Windsurf snippet installer and uninstaller."""

from __future__ import annotations

import json
import os
import platform
import shutil
from pathlib import Path

from dsa_cli.catalog import get_asset_root, normalize_lang

SNIPPET_FILENAMES = {
    "py": "dsa-cheatsheet-python.code-snippets",
    "cpp": "dsa-cheatsheet-cpp.code-snippets",
    "java": "dsa-cheatsheet-java.code-snippets",
}

EDITOR_APP_NAMES = {
    "vscode": ("Code", "Code"),
    "insiders": ("Code - Insiders", "Code - Insiders"),
    "cursor": ("Cursor", "Cursor"),
    "windsurf": ("Windsurf", "Windsurf"),
}


def editor_user_dir(editor: str) -> Path:
    """Return the platform-specific User config directory for an editor."""
    system = platform.system()
    mac_name, linux_win_name = EDITOR_APP_NAMES[editor]
    home = Path.home()

    if system == "Darwin":
        return home / "Library" / "Application Support" / mac_name / "User"
    if system == "Windows":
        appdata = Path(os.environ.get("APPDATA", home / "AppData" / "Roaming"))
        return appdata / linux_win_name / "User"
    xdg = Path(os.environ.get("XDG_CONFIG_HOME", home / ".config"))
    return xdg / linux_win_name / "User"


def detect_editors() -> list[tuple[str, Path]]:
    """Return all detected installed VS Code-compatible editors and their snippets directories."""
    found: list[tuple[str, Path]] = []
    for editor in ("vscode", "cursor", "windsurf", "insiders"):
        user_dir = editor_user_dir(editor)
        if user_dir.exists() or user_dir.parent.exists():
            found.append((editor, user_dir / "snippets"))
    return found


def resolve_target_dirs(
    editor: str = "auto", target_dir: Path | None = None
) -> list[tuple[str, Path]]:
    """Resolve one or more target snippet directories based on user flags."""
    if target_dir is not None:
        return [("custom", target_dir)]
    if editor == "local":
        return [("local (.vscode)", Path.cwd() / ".vscode")]
    if editor == "auto":
        detected = detect_editors()
        if detected:
            return detected
        # Beginner-safe fallback: install into current folder's .vscode/ if no editor dir found
        return [("local (.vscode)", Path.cwd() / ".vscode")]
    if editor not in EDITOR_APP_NAMES:
        opts = ", ".join(["auto", "local", *EDITOR_APP_NAMES.keys()])
        raise ValueError(f"Unknown editor '{editor}'. Choose from: {opts}")
    return [(editor, editor_user_dir(editor) / "snippets")]


def _filter_prefix_only(snippet_data: dict) -> dict:
    """Keep only `dsa-*` prefixed triggers (useful if a user wants zero short-prefix collisions)."""
    filtered = {}
    for name, spec in snippet_data.items():
        prefixes = spec.get("prefix", [])
        if isinstance(prefixes, str):
            prefixes = [prefixes]
        dsa_only = [p for p in prefixes if p.startswith("dsa-")] or prefixes[:1]
        filtered[name] = {**spec, "prefix": dsa_only}
    return filtered


def install_snippets(
    langs: list[str] | None = None,
    editor: str = "auto",
    target_dir: Path | None = None,
    prefix_only: bool = False,
) -> list[tuple[str, Path]]:
    """
    Install `dsa-cheatsheet-*.code-snippets` into the resolved editor snippet directories.
    Never modifies or deletes any existing user snippet files.
    """
    selected = [normalize_lang(l) for l in langs] if langs else ["py", "cpp", "java"]
    src_dir = get_asset_root() / "snippets"
    targets = resolve_target_dirs(editor=editor, target_dir=target_dir)
    installed: list[tuple[str, Path]] = []

    for label, dest_dir in targets:
        dest_dir.mkdir(parents=True, exist_ok=True)
        for lang in selected:
            fname = SNIPPET_FILENAMES[lang]
            src_file = src_dir / fname
            if not src_file.exists():
                continue
            dest_file = dest_dir / fname
            if prefix_only:
                data = json.loads(src_file.read_text(encoding="utf-8"))
                dest_file.write_text(
                    json.dumps(_filter_prefix_only(data), indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8",
                )
            else:
                shutil.copy2(src_file, dest_file)
            installed.append((label, dest_file))
    return installed


def uninstall_snippets(
    editor: str = "auto", target_dir: Path | None = None
) -> list[Path]:
    """Remove only `dsa-cheatsheet-*.code-snippets` files created by this tool."""
    targets = resolve_target_dirs(editor=editor, target_dir=target_dir)
    removed: list[Path] = []
    for _, dest_dir in targets:
        for fname in SNIPPET_FILENAMES.values():
            p = dest_dir / fname
            if p.exists():
                p.unlink()
                removed.append(p)
    return removed
