"""Every docs-site page should have a meta description that matches what the page offers."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from page_descriptions import PAGE_DESCRIPTIONS  # noqa: E402

TOPIC_DIRS = sorted(
    p
    for section in ("data-structures", "algorithms")
    for p in (ROOT / section).iterdir()
    if p.is_dir() and not p.name.startswith((".", "_"))
)


@pytest.mark.parametrize("topic", TOPIC_DIRS, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_every_topic_has_a_description(topic: Path) -> None:
    key = f"{topic.parent.name}/{topic.name}.md"
    assert key in PAGE_DESCRIPTIONS, (
        f"Add a meta description for {key} in scripts/page_descriptions.py"
    )


@pytest.mark.parametrize("topic", TOPIC_DIRS, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_java_mentioned_only_when_template_exists(topic: Path) -> None:
    description = PAGE_DESCRIPTIONS.get(f"{topic.parent.name}/{topic.name}.md", "")
    has_java = any(topic.glob("*.java"))
    assert ("Java" in description) == has_java, (
        f"{topic.name}: description {'omits' if has_java else 'mentions'} Java, but a Java template "
        f"{'exists' if has_java else 'does not exist'}"
    )


@pytest.mark.parametrize("page", sorted(PAGE_DESCRIPTIONS))
def test_description_length(page: str) -> None:
    # Search engines usually cut snippets at around 155-160 characters.
    assert 50 <= len(PAGE_DESCRIPTIONS[page]) <= 165, (
        f"{page}: {len(PAGE_DESCRIPTIONS[page])} characters"
    )
