#!/usr/bin/env python3
"""
Assemble a self-contained MkDocs Material docs tree in `site_docs/` directly from
the repository's topic folders, embedding tabbed Python / C++20 / Java code blocks.
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_descriptions import PAGE_DESCRIPTIONS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = ROOT / "site_docs"
DOCS_DIR = OUT_ROOT / "docs"

LANG_SPECS = (
    ("Python", "python", ".py"),
    ("C++20", "cpp", ".cpp"),
    ("Java", "java", ".java"),
)


def write_page(rel: str, content: str) -> None:
    """Write a page into the generated docs tree, adding its meta description as front matter."""
    out_path = DOCS_DIR / rel
    out_path.parent.mkdir(parents=True, exist_ok=True)
    description = PAGE_DESCRIPTIONS.get(rel)
    if description is None:
        print(
            f"[docs] warning: no meta description for {rel} (add one in scripts/page_descriptions.py)"
        )
    else:
        content = f"---\ndescription: {json.dumps(description)}\n---\n\n{content}"
    out_path.write_text(content, encoding="utf-8")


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


def load_registry_by_dir() -> dict[str, list[dict[str, object]]]:
    """Map relative topic folder paths (e.g. `data-structures/heap`) to registry entries."""
    reg_path = ROOT / "registry.json"
    if not reg_path.exists():
        return {}
    by_dir: dict[str, list[dict[str, object]]] = {}
    for item in json.loads(reg_path.read_text(encoding="utf-8")).get("templates", []):
        dirs = {str(Path(rel).parent.as_posix()) for rel in item.get("files", {}).values()}
        for d in dirs:
            by_dir.setdefault(d, []).append(item)
    return by_dir


def build_topic_page(topic_dir: Path, reg_entries: list[dict[str, object]] | None = None) -> str:
    readme = topic_dir / "README.md"
    body = (
        readme.read_text(encoding="utf-8", errors="replace").strip()
        if readme.exists()
        else f"# {title_from_slug(topic_dir.name)}"
    )

    tabs: list[str] = []
    for label, fence, ext in LANG_SPECS:
        files = sorted(topic_dir.glob(f"*{ext}"))
        for code_file in files:
            code = code_file.read_text(encoding="utf-8", errors="replace").rstrip()
            tab_title = label if len(files) == 1 else f"{label} ({code_file.name})"
            indented = "\n".join(f"    {line}" if line else "" for line in code.splitlines())
            tabs.append(f'=== "{tab_title}"\n\n    ```{fence}\n{indented}\n    ```')

    if reg_entries:
        first = reg_entries[0]
        tid = first["id"]
        trig = first.get("short_prefix") or first["prefix"]
        tip = (
            '\n\n!!! tip "Insert this template in 1 second"\n'
            f"    Copy via CLI: `dsa get {tid} --copy` (`pip install dsa-templates` · `npx dsa-templates`) "
            f"or type `{trig}` + `Tab` with the "
            "[DSA Templates VS Code extension](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates)."
        )
    else:
        tip = (
            '\n\n!!! tip "Use these templates faster in VS Code or the terminal"\n'
            "    Install the [DSA Templates VS Code extension](https://marketplace.visualstudio.com/items?itemName=dash10107.dsa-templates) "
            "(`ext install dash10107.dsa-templates`) or the zero-dependency CLI (`pip install dsa-templates` · `npx dsa-templates setup`)."
        )

    if tabs:
        body += tip + "\n\n---\n\n## Verified Code Templates\n\n" + "\n\n".join(tabs) + "\n"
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


def rewrite_topic_link(match: re.Match[str], prefix: str) -> str:
    section, topic, source_path, fragment = match.groups()
    source_path = source_path or ""
    if re.fullmatch(r"(?i)[a-z0-9_]+\.(?:py|cpp|java)", source_path):
        target = (
            "https://github.com/Dash10107/dsa-cheatsheet/blob/main/"
            f"{section}/{topic}/{source_path}"
        )
    else:
        target = f"{prefix}{section}/{topic}.md"
    return f"({target}{fragment or ''})"


def rewrite_top_doc_links(text: str) -> str:
    """Rewrite topic links in top-level docs to generated pages or their source files."""
    text = re.sub(
        r"\(\.\./(data-structures|algorithms)/([a-z0-9-]+)(?:/([^)#]*))?(#[^)]*)?\)",
        lambda match: rewrite_topic_link(match, ""),
        text,
    )
    # ../roadmaps/... and ../cp-kit/... -> roadmaps/... and cp-kit/...
    text = re.sub(r"\(\.\./(roadmaps|cp-kit)/([^)]+)\)", r"(\1/\2)", text)
    return text


def rewrite_roadmap_topic_links(text: str) -> str:
    """Rewrite roadmap topic links while preserving anchors and source-file destinations."""
    text = re.sub(
        r"\(\.\./(data-structures|algorithms)/([a-z0-9-]+)(?:/([^)#]*))?(#[^)]*)?\)",
        lambda match: rewrite_topic_link(match, "../"),
        text,
    )
    # The site has one page for utils/, so links to its source files go to GitHub.
    text = text.replace("(../utils/)", "(../utils.md)")
    return re.sub(
        r"\(\.\./(utils/[A-Za-z0-9_]+\.(?:py|cpp|java))\)",
        r"(https://github.com/Dash10107/dsa-cheatsheet/blob/main/\1)",
        text,
    )


def main() -> int:
    if OUT_ROOT.exists():
        shutil.rmtree(OUT_ROOT)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    # Landing page, Start Here guide, CLI handbook, snippets reference, and JS assets (MathJax)
    write_page("index.md", (ROOT / "docs" / "index.md").read_text(encoding="utf-8"))
    nav: list[tuple[str, object]] = [("Home", "index.md")]

    for extra_doc, nav_title in (
        ("start-here.md", "Start Here (Freshers)"),
        ("cli.md", "CLI & VS Code Setup"),
        ("snippets-reference.md", "VS Code Snippets Reference"),
    ):
        src = ROOT / "docs" / extra_doc
        if src.exists():
            content = rewrite_top_doc_links(src.read_text(encoding="utf-8", errors="replace"))
            write_page(extra_doc, content)
            nav.append((nav_title, extra_doc))

    js_src = ROOT / "docs" / "javascripts"
    if js_src.exists():
        shutil.copytree(js_src, DOCS_DIR / "javascripts", dirs_exist_ok=True)

    # Keep verification files byte-for-byte at the published site root.
    for verification in (ROOT / "docs").glob("google*.html"):
        shutil.copy2(verification, DOCS_DIR / verification.name)

    images_src = ROOT / "docs" / "images"
    if images_src.exists():
        shutil.copytree(
            images_src,
            DOCS_DIR / "images",
            ignore=shutil.ignore_patterns("source"),
        )

    reg_by_dir = load_registry_by_dir()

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
            write_page(out_rel, build_topic_page(topic, reg_by_dir.get(f"{section_dir}/{topic.name}")))
            entries.append((title_from_slug(topic.name), out_rel))
        if entries:
            nav.append((section_title, entries))

    # Utilities page
    if (ROOT / "utils").exists():
        write_page("utils.md", build_topic_page(ROOT / "utils"))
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
            content = md.read_text(encoding="utf-8", errors="replace")
            if extra_dir == "roadmaps":
                content = rewrite_roadmap_topic_links(content)
            content = content.replace(
                "(../docs/start-here.md)", "(../start-here.md)"
            )
            content = content.replace(
                "(../docs/snippets-reference.md)", "(../snippets-reference.md)"
            )
            write_page(out_rel, content)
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
