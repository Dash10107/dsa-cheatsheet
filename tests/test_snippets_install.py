"""Unit and CLI tests for VS Code / editor snippet installation (`dsa_cli/snippets.py`)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from dsa_cli.snippets import (
    SNIPPET_FILENAMES,
    _filter_prefix_only,
    detect_editors,
    editor_user_dir,
    install_snippets,
    resolve_target_dirs,
    uninstall_snippets,
)

ROOT = Path(__file__).resolve().parent.parent


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONUTF8": "1"}
    return subprocess.run(
        [sys.executable, "-m", "dsa_cli", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )


def _assert_valid_snippet_file(path: Path) -> dict:
    assert path.exists(), f"Expected snippet file to exist: {path}"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(data, dict) and len(data) > 0

    for name, spec in data.items():
        assert isinstance(name, str) and name
        assert isinstance(spec, dict)

        prefix = spec.get("prefix")
        if isinstance(prefix, str):
            assert prefix.strip() != ""
        else:
            assert isinstance(prefix, list) and len(prefix) > 0
            assert all(isinstance(p, str) and p.strip() != "" for p in prefix)

        body = spec.get("body")
        if isinstance(body, str):
            assert body != ""
        else:
            assert isinstance(body, list) and len(body) > 0
            assert all(isinstance(line, str) for line in body)

        desc = spec.get("description")
        assert isinstance(desc, str) and desc.strip() != ""

    return data


def _all_prefixes(snippet_data: dict) -> set[str]:
    prefixes: set[str] = set()
    for spec in snippet_data.values():
        p = spec["prefix"]
        if isinstance(p, str):
            prefixes.add(p)
        else:
            prefixes.update(p)
    return prefixes


@pytest.mark.parametrize("lang", ["py", "cpp", "java"])
def test_install_snippets_single_language(tmp_path: Path, lang: str) -> None:
    dest = tmp_path / "nested" / "snippets"
    installed = install_snippets(langs=[lang], target_dir=dest)

    expected_file = dest / SNIPPET_FILENAMES[lang]
    assert installed == [("custom", expected_file)]
    assert sorted(p.name for p in dest.iterdir()) == [SNIPPET_FILENAMES[lang]]
    _assert_valid_snippet_file(expected_file)


def test_install_snippets_all_languages_and_prefixes(tmp_path: Path) -> None:
    installed = install_snippets(langs=None, target_dir=tmp_path)
    assert len(installed) == 3
    assert {path.name for _, path in installed} == set(SNIPPET_FILENAMES.values())

    py_data = _assert_valid_snippet_file(tmp_path / SNIPPET_FILENAMES["py"])
    cpp_data = _assert_valid_snippet_file(tmp_path / SNIPPET_FILENAMES["cpp"])
    java_data = _assert_valid_snippet_file(tmp_path / SNIPPET_FILENAMES["java"])

    for lang_data in (py_data, cpp_data):
        prefixes = _all_prefixes(lang_data)
        assert {"cpq", "dsa-cp-quick", "dsu", "bit", "seg", "lca", "fact"}.issubset(prefixes)

    java_prefixes = _all_prefixes(java_data)
    assert {"dsu", "sw", "tp", "bs", "dp", "heap"}.issubset(java_prefixes)


def test_install_snippets_language_aliases_and_invalid(tmp_path: Path) -> None:
    installed = install_snippets(langs=["python", "c++"], target_dir=tmp_path)
    assert {path.name for _, path in installed} == {
        SNIPPET_FILENAMES["py"],
        SNIPPET_FILENAMES["cpp"],
    }

    with pytest.raises(ValueError, match="Unsupported language"):
        install_snippets(langs=["rust"], target_dir=tmp_path)


def test_install_snippets_prefix_only_mode(tmp_path: Path) -> None:
    installed = install_snippets(langs=["py", "cpp", "java"], target_dir=tmp_path, prefix_only=True)
    assert len(installed) == 3

    for _, path in installed:
        data = _assert_valid_snippet_file(path)
        for spec in data.values():
            assert all(p.startswith("dsa-") for p in spec["prefix"])
        assert "cpq" not in _all_prefixes(data)

    # Direct unit test for _filter_prefix_only edge cases (string prefix & no dsa- prefix fallback)
    filtered = _filter_prefix_only(
        {
            "One": {"prefix": "dsa-one", "body": ["pass"]},
            "Two": {"prefix": ["short", "other"], "body": ["pass"]},
        }
    )
    assert filtered["One"]["prefix"] == ["dsa-one"]
    assert filtered["Two"]["prefix"] == ["short"]


def test_install_and_uninstall_preserve_existing_user_files(tmp_path: Path) -> None:
    user_snippets = tmp_path / "my-custom.code-snippets"
    user_payload = '{"My Snippet": {"prefix": "mysnip", "body": ["print(1)"]}}\n'
    user_snippets.write_text(user_payload, encoding="utf-8")

    # Existing dsa-cheatsheet file (even if corrupted/stale) is cleanly overwritten
    target_py = tmp_path / SNIPPET_FILENAMES["py"]
    target_py.write_text("{corrupted-json", encoding="utf-8")

    install_snippets(langs=["py"], target_dir=tmp_path)
    _assert_valid_snippet_file(target_py)
    assert user_snippets.read_text(encoding="utf-8") == user_payload

    # Uninstall removes only dsa-cheatsheet-*.code-snippets files
    removed = uninstall_snippets(target_dir=tmp_path)
    assert removed == [target_py]
    assert not target_py.exists()
    assert user_snippets.read_text(encoding="utf-8") == user_payload

    # Uninstalling again is a no-op
    assert uninstall_snippets(target_dir=tmp_path) == []


def test_resolve_target_dirs_and_editor_detection(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert resolve_target_dirs(target_dir=tmp_path) == [("custom", tmp_path)]

    monkeypatch.chdir(tmp_path)
    assert resolve_target_dirs(editor="local") == [("local (.vscode)", tmp_path / ".vscode")]

    with pytest.raises(ValueError, match="Unknown editor"):
        resolve_target_dirs(editor="neovim")

    # Isolated Windows APPDATA detection without touching real user directories
    fake_appdata = tmp_path / "AppData" / "Roaming"
    vscode_dir = fake_appdata / "Code" / "User"
    vscode_dir.mkdir(parents=True)
    monkeypatch.setattr("dsa_cli.snippets.platform.system", lambda: "Windows")
    monkeypatch.setenv("APPDATA", str(fake_appdata))

    assert editor_user_dir("vscode") == vscode_dir
    detected = detect_editors()
    assert detected == [("vscode", vscode_dir / "snippets")]
    assert resolve_target_dirs(editor="auto") == [("vscode", vscode_dir / "snippets")]


def test_cli_snippets_install_and_uninstall_e2e(tmp_path: Path) -> None:
    user_file = tmp_path / "personal.code-snippets"
    user_file.write_text('{"Keep": {"prefix": "keep", "body": ["x"]}}\n', encoding="utf-8")

    res_all = _run_cli("snippets", "install", "--dir", str(tmp_path), "--lang", "all")
    assert res_all.returncode == 0, res_all.stderr
    for lang, fname in SNIPPET_FILENAMES.items():
        data = _assert_valid_snippet_file(tmp_path / fname)
        if lang in ("py", "cpp"):
            assert "cpq" in _all_prefixes(data)

    res_prefix = _run_cli("setup", "--dir", str(tmp_path), "--lang", "py", "--prefix-only")
    assert res_prefix.returncode == 0, res_prefix.stderr
    py_data = _assert_valid_snippet_file(tmp_path / SNIPPET_FILENAMES["py"])
    assert "dsa-cp-quick" in _all_prefixes(py_data)
    assert "cpq" not in _all_prefixes(py_data)

    res_uninstall = _run_cli("snippets", "uninstall", "--dir", str(tmp_path))
    assert res_uninstall.returncode == 0, res_uninstall.stderr
    for fname in SNIPPET_FILENAMES.values():
        assert not (tmp_path / fname).exists()
    assert user_file.exists()
