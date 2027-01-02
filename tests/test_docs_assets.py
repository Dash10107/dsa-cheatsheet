"""Static assets must survive the custom documentation staging step."""

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_docs_build_preserves_verification_and_images(tmp_path: Path) -> None:
    # Exercise the real staging script without leaving generated Markdown in the checkout.
    for directory in ("scripts", "docs"):
        shutil.copytree(ROOT / directory, tmp_path / directory)
    shutil.copy2(ROOT / "mkdocs.yml", tmp_path / "mkdocs.yml")
    subprocess.run([sys.executable, str(tmp_path / "scripts/prepare_docs.py")], check=True)
    staged = tmp_path / "site_docs/docs"
    verification = staged / "google5a908ca1747aaac4.html"
    assert verification.is_file(), "Google verification must be served at the site root"
    assert verification.read_bytes() == (ROOT / "docs" / verification.name).read_bytes()
    for name in ("demo.gif", "social-preview.png", "demo-editor.png", "demo-terminal.png"):
        assert (staged / "images" / name).is_file(), f"Missing published asset: {name}"
        assert (staged / "images" / name).read_bytes() == (ROOT / "docs/images" / name).read_bytes()
    assert not (staged / "images/source").exists(), "Artwork source files are not site assets"


def test_docs_build_rewrites_roadmap_topic_links(tmp_path: Path) -> None:
    for directory in ("scripts", "docs"):
        shutil.copytree(ROOT / directory, tmp_path / directory)
    shutil.copy2(ROOT / "mkdocs.yml", tmp_path / "mkdocs.yml")

    roadmap = tmp_path / "roadmaps"
    roadmap.mkdir()
    (roadmap / "plan.md").write_text(
        "[README](../data-structures/arrays/README.md#usage) | "
        "[Directory](../data-structures/arrays/#examples) | "
        "[Python](../data-structures/arrays/template.py) | "
        "[C++](../data-structures/arrays/template.cpp) | "
        "[Java](../data-structures/arrays/Template.java) | "
        "[Advanced](../data-structures/arrays/advanced_arrays.py) | "
        "[Utility](../utils/matrix_expo.py) | "
        "[Utilities](../utils/) | "
        "[Snippets](../docs/snippets-reference.md) | "
        "[Repository](https://github.com/example/repo/blob/main/data-structures/arrays/README.md) | "
        "[Ladder](./interview-ladder.md)\n",
        encoding="utf-8",
    )
    (tmp_path / "data-structures" / "arrays").mkdir(parents=True)
    (tmp_path / "docs" / "start-here.md").write_text(
        "[Arrays](../data-structures/arrays/README.md#usage) · "
        "[Java](../data-structures/arrays/Template.java)\n",
        encoding="utf-8",
    )

    subprocess.run([sys.executable, str(tmp_path / "scripts/prepare_docs.py")], check=True)

    generated = (tmp_path / "site_docs/docs/roadmaps/plan.md").read_text(encoding="utf-8")
    assert "[README](../data-structures/arrays.md#usage)" in generated
    assert "[Directory](../data-structures/arrays.md#examples)" in generated
    assert (
        "[Python](https://github.com/Dash10107/dsa-cheatsheet/blob/main/"
        "data-structures/arrays/template.py)"
    ) in generated
    assert (
        "[C++](https://github.com/Dash10107/dsa-cheatsheet/blob/main/"
        "data-structures/arrays/template.cpp)"
    ) in generated
    assert (
        "[Java](https://github.com/Dash10107/dsa-cheatsheet/blob/main/"
        "data-structures/arrays/Template.java)"
    ) in generated
    assert (
        "[Repository](https://github.com/example/repo/blob/main/data-structures/arrays/README.md)"
        in generated
    )
    assert "[Ladder](./interview-ladder.md)" in generated
    assert (
        "[Advanced](https://github.com/Dash10107/dsa-cheatsheet/blob/main/"
        "data-structures/arrays/advanced_arrays.py)"
    ) in generated
    assert (
        "[Utility](https://github.com/Dash10107/dsa-cheatsheet/blob/main/utils/matrix_expo.py)"
    ) in generated
    assert "[Utilities](../utils.md)" in generated
    assert "[Snippets](../snippets-reference.md)" in generated

    start_here = (tmp_path / "site_docs/docs/start-here.md").read_text(encoding="utf-8")
    assert "[Arrays](data-structures/arrays.md#usage)" in start_here
    assert (
        "[Java](https://github.com/Dash10107/dsa-cheatsheet/blob/main/"
        "data-structures/arrays/Template.java)"
    ) in start_here


def test_docs_sorted_list_java_link_and_code_tab(tmp_path: Path) -> None:
    for directory in ("scripts", "docs", "data-structures/sorted-list"):
        shutil.copytree(ROOT / directory, tmp_path / directory)
    for file in ("mkdocs.yml", "registry.json"):
        shutil.copy2(ROOT / file, tmp_path / file)
    subprocess.run([sys.executable, str(tmp_path / "scripts/prepare_docs.py")], check=True)
    page = (tmp_path / "site_docs/docs/data-structures/sorted-list.md").read_text(encoding="utf-8")
    url = (
        "https://github.com/Dash10107/dsa-cheatsheet/blob/main/"
        "data-structures/sorted-list/Template.java"
    )
    assert f"[`Template.java`]({url})" in page
    assert '=== "Java"' in page
    assert "static class OrderedMultiset" in page
