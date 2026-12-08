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
