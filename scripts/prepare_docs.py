#!/usr/bin/env python3
"""
Assemble a self-contained MkDocs Material docs tree in `site_docs/` directly from
the repository's topic folders, embedding tabbed Python / C++20 / Java code blocks.
"""

from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = ROOT / "site_docs"
DOCS_DIR = OUT_ROOT / "docs"

LANG_SPECS = (
    ("Python", "python", ".py"),
    ("C++20", "cpp", ".cpp"),
    ("Java", "java", ".java"),
)


def title_from_slug(slug: str) -> str:
    special = {
        "bst": "Binary Search Tree (BST)",
        "dfs-bfs": "DFS & BFS",
        "dp": "Dynamic Programming",
        "cp-kit": "CP Battle Kit",
        "flow-and-2sat": "Flow & 2-SAT",
        "sqrt-decomposition": "Sqrt Decomposition & Mo's",
    }
    return special.get(slug, slug.replace("-", " ").title())


def build_topic_page(topic_dir: Path) -> str:
    readme = topic_dir / "README.md"
    body = readme.read_text(encoding="utf-8", errors="replace").strip() if readme.exists() else f"# {title_from_slug(topic_dir.name)}"

    tabs: list[str] = []
    for label, fence, ext in LANG_SPECS:
        files = sorted(topic_dir.glob(f"*{ext}"))
        for code_file in files:
            code = code_file.read_text(encoding="utf-8", errors="replace").rstrip()
            tab_title = label if len(files) == 1 else f"{label} ({code_file.name})"
            indented = "\n".join(f"    {line}" if line else "" for line in code.splitlines())
            tabs.append(f'=== "{tab_title}"\n\n    ```{fence}\n{indented}\n    ```')

    if tabs:
        body += "\n\n---\n\n## Verified Code Templates\n\n" + "\n\n".join(tabs) + "\n"
    else:
        body += "\n"
    return body


def emit_nav_yaml(nav: list[tuple[str, object]]) -> str:
    lines = ["nav:"]
    for title, item in nav:
        if isinstance(item, str):
            lines.append(f"  - {title}: {item}")
        elif isinstance(item, list):
            lines.append(f"  - {title}:")
            for sub_title, sub_path in item:
                lines.append(f"      - {sub_title}: {sub_path}")
    return "\n".join(lines) + "\n"


def rewrite_top_doc_links(text: str) -> str:
    """Rewrite GitHub-relative `../...` links inside `docs/*.md` to MkDocs targets."""
    # ../data-structures/arrays/ or ../data-structures/sorted-list/template.py -> data-structures/<topic>.md
    text = re.sub(
        r"\(\.\./(data-structures|algorithms)/([a-z0-9-]+)/(?:[^)]*)?\)",
        r"(\1/\2.md)",
        text,
    )
    # ../roadmaps/... and ../cp-kit/... -> roadmaps/... and cp-kit/...
    text = re.sub(r"\(\.\./(roadmaps|cp-kit)/([^)]+)\)", r"(\1/\2)", text)
    return text


def main() -> int:
    if OUT_ROOT.exists():
        shutil.rmtree(OUT_ROOT)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    # Landing page, Start Here guide, CLI handbook, snippets reference, and JS assets (MathJax)
    shutil.copy2(ROOT / "docs" / "index.md", DOCS_DIR / "index.md")
    nav: list[tuple[str, object]] = [("Home", "index.md")]

    for extra_doc, nav_title in (
        ("start-here.md", "Start Here (Freshers)"),
        ("cli.md", "CLI & VS Code Setup"),
        ("snippets-reference.md", "VS Code Snippets Reference"),
    ):
        src = ROOT / "docs" / extra_doc
        if src.exists():
            content = rewrite_top_doc_links(src.read_text(encoding="utf-8", errors="replace"))
            (DOCS_DIR / extra_doc).write_text(content, encoding="utf-8")
            nav.append((nav_title, extra_doc))

    js_src = ROOT / "docs" / "javascripts"
    if js_src.exists():
        shutil.copytree(js_src, DOCS_DIR / "javascripts", dirs_exist_ok=True)

    # Auto-discover Data Structures and Algorithms topic folders
    for section_dir, section_title in (
        ("data-structures", "Data Structures"),
        ("algorithms", "Algorithms"),
    ):
        base = ROOT / section_dir
        if not base.exists():
            continue
        entries: list[tuple[str, str]] = []
        for topic in sorted(p for p in base.iterdir() if p.is_dir() and not p.name.startswith(".")):
            out_rel = f"{section_dir}/{topic.name}.md"
            out_path = DOCS_DIR / out_rel
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(build_topic_page(topic), encoding="utf-8")
            entries.append((title_from_slug(topic.name), out_rel))
        if entries:
            nav.append((section_title, entries))

    # Utilities page
    if (ROOT / "utils").exists():
        utils_out = DOCS_DIR / "utils.md"
        utils_out.write_text(build_topic_page(ROOT / "utils"), encoding="utf-8")
        nav.append(("Utilities", "utils.md"))

    # Optional CP Kit and Roadmaps sections (auto-included once merged)
    for extra_dir, extra_title in (("cp-kit", "CP Battle Kit"), ("roadmaps", "Roadmaps")):
        base = ROOT / extra_dir
        if not base.exists():
            continue
        entries = []
        for md in sorted(base.rglob("*.md")):
            rel = md.relative_to(base)
            out_rel = f"{extra_dir}/{rel.as_posix()}"
            out_path = DOCS_DIR / out_rel
            out_path.parent.mkdir(parents=True, exist_ok=True)
            content = md.read_text(encoding="utf-8", errors="replace").replace(
                "(../docs/start-here.md)", "(../start-here.md)"
            )
            out_path.write_text(content, encoding="utf-8")
            label = "Overview" if md.name == "README.md" else title_from_slug(md.stem)
            entries.append((label, out_rel))
        if entries:
            nav.append((extra_title, entries))

    # Write generated mkdocs config inheriting root mkdocs.yml
    base_cfg = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    (OUT_ROOT / "mkdocs.yml").write_text(base_cfg + "\n" + emit_nav_yaml(nav), encoding="utf-8")
    print(f"[docs] prepared MkDocs tree in {OUT_ROOT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
