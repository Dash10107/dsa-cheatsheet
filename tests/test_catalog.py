"""Unit tests for template lookup and search in `dsa_cli/catalog.py`."""

from __future__ import annotations

from typing import Any

import pytest

from dsa_cli import catalog
from dsa_cli.catalog import (
    find_template,
    load_registry,
    normalize_lang,
    search_templates,
    suggest_templates,
)

TEMPLATES: list[dict[str, Any]] = load_registry()["templates"]
CATEGORIES = sorted({item["category"] for item in TEMPLATES})


# ---------------------------------------------------------------------------
# find_template: exact lookups
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("item", TEMPLATES, ids=lambda item: item["id"])
def test_find_template_by_exact_id(item: dict[str, Any]) -> None:
    assert find_template(item["id"])["id"] == item["id"]


@pytest.mark.parametrize("item", TEMPLATES, ids=lambda item: item["id"])
def test_find_template_by_prefix(item: dict[str, Any]) -> None:
    assert find_template(item["prefix"])["id"] == item["id"]


@pytest.mark.parametrize(
    "item",
    [item for item in TEMPLATES if item.get("short_prefix")],
    ids=lambda item: item["id"],
)
def test_find_template_by_short_prefix(item: dict[str, Any]) -> None:
    assert find_template(item["short_prefix"])["id"] == item["id"]


@pytest.mark.parametrize(
    ("query", "expected"),
    [("fenwick", "fenwick"), ("dsa-bit", "fenwick"), ("bit", "fenwick"), ("dsu", "dsu")],
)
def test_find_template_known_aliases(query: str, expected: str) -> None:
    assert find_template(query)["id"] == expected


@pytest.mark.parametrize("query", ["DSU", "Fenwick", "DSA-BIT", "BiT"])
def test_find_template_is_case_insensitive(query: str) -> None:
    assert find_template(query) == find_template(query.lower())
    assert find_template(query) is not None


@pytest.mark.parametrize("query", ["  bit  ", "\tdsu\n"])
def test_find_template_strips_whitespace(query: str) -> None:
    assert find_template(query) is not None
    assert find_template(query) == find_template(query.strip())


def test_exact_match_wins_over_substring_matches() -> None:
    # "dsu" is also a substring of "dsu-advanced"; the exact id must still win.
    assert find_template("dsu")["id"] == "dsu"


# ---------------------------------------------------------------------------
# find_template: substring fallback and misses
# ---------------------------------------------------------------------------


def test_find_template_unique_substring_fallback() -> None:
    assert find_template("seg")["id"] == "segtree"


def test_find_template_ambiguous_substring_returns_none() -> None:
    # A single letter matches many templates, so lookup must not guess.
    assert find_template("s") is None


@pytest.mark.parametrize("query", ["", "   "])
def test_find_template_empty_query_returns_none(query: str) -> None:
    assert find_template(query) is None


@pytest.mark.parametrize("query", ["xyz-not-a-template", "fenwik"])
def test_find_template_unknown_returns_none(query: str) -> None:
    assert find_template(query) is None


# ---------------------------------------------------------------------------
# search_templates: queries, categories, empty input
# ---------------------------------------------------------------------------


def test_search_empty_query_returns_all_templates() -> None:
    assert len(search_templates()) == len(TEMPLATES)
    assert len(search_templates("   ")) == len(TEMPLATES)


@pytest.mark.parametrize("category", CATEGORIES)
def test_search_filters_by_category(category: str) -> None:
    results = search_templates(category=category)
    expected = [item["id"] for item in TEMPLATES if item["category"] == category]
    assert [item["id"] for item in results] == expected
    assert results, f"category {category!r} should not be empty"


def test_search_category_is_case_insensitive_and_trimmed() -> None:
    assert search_templates(category="  MATH ") == search_templates(category="math")


def test_search_unknown_category_returns_empty() -> None:
    assert search_templates(category="not-a-category") == []


def test_search_query_and_category_combine() -> None:
    results = search_templates("tree", category="data-structure")
    assert results
    assert all(item["category"] == "data-structure" for item in results)
    assert all(item in search_templates("tree") for item in results)


def test_search_matches_tags_and_description() -> None:
    item = next(t for t in TEMPLATES if t.get("tags"))
    assert item in search_templates(item["tags"][0])
    assert item in search_templates(item["description"].split()[0])


def test_search_is_case_insensitive() -> None:
    assert search_templates("SEG") == search_templates("seg")


def test_search_no_match_returns_empty() -> None:
    assert search_templates("zzzz-no-such-template") == []


# ---------------------------------------------------------------------------
# "Did you mean ...?" suggestions (cli._resolve_template_or_error)
# ---------------------------------------------------------------------------


def test_suggestions_for_partial_name(capsys: pytest.CaptureFixture[str]) -> None:
    from dsa_cli.cli import _resolve_template_or_error

    assert _resolve_template_or_error("tree") is None
    err = capsys.readouterr().err
    assert "not found" in err
    assert "Did you mean:" in err


def test_no_suggestions_for_unrelated_name(capsys: pytest.CaptureFixture[str]) -> None:
    from dsa_cli.cli import _resolve_template_or_error

    assert _resolve_template_or_error("zzzz-no-such-template") is None
    assert "Did you mean:" not in capsys.readouterr().err


def test_suggest_templates_fuzzy_matches_typo() -> None:
    suggestions = suggest_templates("fenwik")

    assert suggestions
    assert suggestions[0]["id"] == "fenwick"


def test_suggest_templates_returns_no_match_for_unrelated_query() -> None:
    assert suggest_templates("zzzz-not-a-template") == []


def test_typo_gets_cli_suggestion(capsys: pytest.CaptureFixture[str]) -> None:
    from dsa_cli.cli import _resolve_template_or_error

    assert _resolve_template_or_error("fenwik") is None
    err = capsys.readouterr().err
    assert "Did you mean:" in err
    assert "fenwick" in err


# ---------------------------------------------------------------------------
# normalize_lang
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("py", "py"),
        ("Python", "py"),
        ("cpp", "cpp"),
        ("C++", "cpp"),
        (" cc ", "cpp"),
        ("JAVA", "java"),
    ],
)
def test_normalize_lang(raw: str, expected: str) -> None:
    assert normalize_lang(raw) == expected


def test_normalize_lang_rejects_unknown() -> None:
    with pytest.raises(ValueError, match="Unsupported language"):
        normalize_lang("rust")


def test_java_graph_template_hides_smoke_test_main_unless_full() -> None:
    item = find_template("graphs")
    clean = catalog.read_template_code(item, "java")
    full = catalog.read_template_code(item, "java", full=True)

    assert "public static long[][] floydWarshall" in clean
    assert "public static void main(" not in clean
    assert "public static void main(" in full


def test_registry_is_found_from_checkout() -> None:
    assert (catalog.get_asset_root() / "registry.json").exists()
