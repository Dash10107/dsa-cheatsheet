"""
Command-line interface for `dsa-templates` (`dsa` / `dsa-templates`).

Designed for beginners, First-Year Engineers (FEs), and competitive programmers:
- `dsa init`        Interactive 60-second beginner setup wizard
- `dsa setup`       One-command VS Code / Cursor / Windsurf snippet setup + quick cheat card
- `dsa new`         Scaffold a contest folder (A.py, B.py, C.py, D.py, input.txt)
- `dsa listen`      Listen for Competitive Companion browser extension POSTs
- `dsa list`        Browse all available templates and VS Code prefixes
- `dsa search`      Search templates by keyword or tag (e.g., `dsa search xor`)
- `dsa get`         Print, copy (`--copy`), or write (`-o`) any template
- `dsa diff`        Compare a clean template with a local file
- `dsa info`        Show compact metadata and README link for a template
- `dsa open`        Open (or `--print`) the live handbook page for a template
- `dsa random`      Pick a random curated practice problem (optional topic & `--seed`)
- `dsa snippets`    Install, uninstall, or inspect VS Code snippet paths
- `dsa stress`      Run the bundled differential stress tester
- `dsa doctor`      Check compilers, Python, editors, and snippet installation status
- `dsa completion`  Print shell completion script for bash, zsh, or fish
"""

from __future__ import annotations

import argparse
import json
import platform
import random
import re
import shutil
import subprocess
import sys
import webbrowser
from difflib import unified_diff
from pathlib import Path

from dsa_cli import __version__
from dsa_cli.catalog import (
    find_template,
    get_asset_root,
    load_registry,
    normalize_lang,
    read_template_code,
    search_templates,
    suggest_templates,
)
from dsa_cli.listen import DEFAULT_PORT, run_listener
from dsa_cli.runner import run_solution
from dsa_cli.scaffold import scaffold_contest
from dsa_cli.snippets import (
    SNIPPET_FILENAMES,
    detect_editors,
    install_snippets,
    uninstall_snippets,
)

DOCS_BASE_URL = "https://dash10107.github.io/dsa-cheatsheet"
TOPIC_DIRS = ("algorithms", "data-structures", "utils")
_PROBLEM_LINK_RE = re.compile(
    r"\[([^\]]+)\]\((https?://(?:www\.)?(?:"
    r"leetcode\.com/problems/"
    r"|codeforces\.com/problemset/problem/"
    r"|cses\.fi/problemset/task/"
    r"|atcoder\.jp/contests/[^)\s]+/tasks/"
    r"|spoj\.com/problems/"
    r"|judge\.yosupo\.jp/problem/"
    r")[^)\s]*)\)"
)
_PLATFORM_LABELS = (
    ("leetcode.com", "LeetCode"),
    ("codeforces.com", "Codeforces"),
    ("cses.fi", "CSES"),
    ("atcoder.jp", "AtCoder"),
    ("spoj.com", "SPOJ"),
    ("judge.yosupo.jp", "Library Checker"),
)

SUPPORTED_SHELLS = ("bash", "zsh", "fish")
SUBCOMMANDS = (
    "init",
    "setup",
    "new",
    "listen",
    "run",
    "list",
    "search",
    "get",
    "diff",
    "info",
    "open",
    "random",
    "snippets",
    "stress",
    "doctor",
    "completion",
    "stats",
)
CATEGORIES = ("starter", "data-structure", "algorithm", "math")
SNIPPET_ACTIONS = ("install", "uninstall", "path")

CHEAT_CARD = """
Quick-Start VS Code Cheat Card (type prefix + Tab):
  cpq / dsa-cp-quick   Fast I/O contest starter (cursor lands in solve)
  sl  / dsa-sl         Pure-Python SortedList / C++20 OrderedMultiset
  dsu / dsa-dsu        Disjoint Set Union (Union-Find)
  bit / dsa-bit        Fenwick Tree + Dual-BIT RangeFenwick
  seg / dsa-seg        Iterative Monoid & Lazy Segment Tree
  lca / dsa-lca        Transposed Binary Lifting LCA + Euler Tour + Rerooting
  compress             Coordinate Compression (for large values up to 10^18)
  fact / dsa-fact      Modular fact + inv_fact + O(1) nCr
  trie / dsa-trie      Prefix Trie + Binary XOR Trie with deletion
  dijkstra / dsa-graph Dijkstra, 0-1 BFS, Bellman-Ford, MST, SCC & Bridges

Next step: run `dsa new round-1 A B C D --lang py` to scaffold your next contest!
"""


def _clipboard_candidates() -> list[list[str]]:
    system = platform.system()
    if system == "Darwin":
        return [["pbcopy"]]
    if system == "Windows":
        return [["clip"]]
    return [
        ["wl-copy"],
        ["xclip", "-selection", "clipboard"],
        ["xsel", "--clipboard", "--input"],
    ]


def _clipboard_missing_message() -> str:
    system = platform.system()
    if system == "Darwin":
        return (
            "No working clipboard utility found (tried: pbcopy). "
            "Ensure pbcopy is available, or omit --copy / use -o <file>."
        )
    if system == "Windows":
        return (
            "No working clipboard utility found (tried: clip). "
            "Ensure clip.exe is available, or omit --copy / use -o <file>."
        )
    return (
        "No working clipboard utility found (tried: wl-copy, xclip, xsel). "
        "Install one (e.g., wl-clipboard, xclip, or xsel), or omit --copy / use -o <file>."
    )


def copy_to_clipboard(text: str) -> bool:
    """Copy text to system clipboard using OS-native utilities (zero dependencies)."""
    for cmd in _clipboard_candidates():
        if not shutil.which(cmd[0]):
            continue
        try:
            if platform.system() == "Windows":
                # clip.exe accepts UTF-16LE on stdin; UTF-8 is misread on legacy code pages.
                proc = subprocess.run(
                    cmd,
                    input=text.encode("utf-16le"),
                    capture_output=True,
                )
            else:
                proc = subprocess.run(
                    cmd,
                    input=text,
                    text=True,
                    encoding="utf-8",
                    capture_output=True,
                )
        except OSError:
            continue
        if proc.returncode == 0:
            return True
    return False


def _serialize_template_entry(item: dict) -> dict:
    return {
        "id": item["id"],
        "name": item["name"],
        "category": item["category"],
        "prefix": item["prefix"],
        "languages": sorted(item.get("files", {}).keys()),
    }


def _print_json_entries(items: list[dict]) -> None:
    payload = [_serialize_template_entry(item) for item in items]
    print(json.dumps(payload, indent=2, ensure_ascii=False))


def format_table(items: list[dict]) -> str:
    if not items:
        return "No matching templates found. Try `dsa list` to see everything."
    lines = [f"{'ID':<16} {'PREFIX':<14} {'SHORT':<10} {'LANGS':<13} DESCRIPTION"]
    lines.append("-" * 92)
    for item in items:
        langs = ",".join(sorted(item["files"].keys()))
        short = item.get("short_prefix", "-") or "-"
        desc = item["description"]
        if len(desc) > 52:
            desc = desc[:49] + "..."
        lines.append(f"{item['id']:<16} {item['prefix']:<14} {short:<10} {langs:<13} {desc}")
    return "\n".join(lines)


def cmd_setup(args: argparse.Namespace) -> int:
    langs = None if args.lang == "all" else [args.lang]
    installed = install_snippets(
        langs=langs,
        editor=args.editor,
        target_dir=Path(args.dir) if args.dir else None,
        prefix_only=args.prefix_only,
    )
    if not installed:
        print("No snippet files were installed.", file=sys.stderr)
        return 1

    print("Installed VS Code / Editor snippets:")
    for label, path in installed:
        print(f"  [ok] ({label}) {path}")
    print(CHEAT_CARD.rstrip())
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    items = search_templates(category=args.category)
    if args.json:
        _print_json_entries(items)
        return 0
    print(format_table(items))
    print(f"\nTotal: {len(items)} templates. Run `dsa get <id> --lang py --copy` to grab any template.")
    return 0

def cmd_stats(args: argparse.Namespace) -> int:
    templates = load_registry().get("templates", [])
    stats = {
        "total": len(templates),
        "categories": {c: sum(t["category"] == c for t in templates) for c in CATEGORIES},
        "languages": {lang: sum(lang in t["files"] for t in templates) for lang in ("py", "cpp", "java")},
    }
    if args.json:
        print(json.dumps(stats, indent=2))
        return 0
    print(f"Total templates: {stats['total']}")
    for title, key in (("By category", "categories"), ("By language", "languages")):
        print(f"\n{title}:")
        for name, count in stats[key].items():
            print(f"  {name:<16} {count}")
    return 0

def cmd_search(args: argparse.Namespace) -> int:
    query = " ".join(args.query)
    items = search_templates(query=query)
    if args.json:
        _print_json_entries(items)
        return 0
    print(format_table(items))
    return 0


def _resolve_template_or_error(name: str) -> dict | None:
    item = find_template(name)
    if item is not None:
        return item
    suggestions = search_templates(query=name)
    if not suggestions:
        suggestions = suggest_templates(name)
    print(f"Template '{name}' not found.", file=sys.stderr)
    if suggestions:
        print("Did you mean:", ", ".join(s["id"] for s in suggestions[:5]), file=sys.stderr)
    return None


def _get_readme_rel_path(item: dict, root: Path) -> str:
    readme = item.get("readme")
    if isinstance(readme, str) and readme.strip():
        return readme.strip()

    files = item.get("files", {})
    if files:
        first_file = next(iter(files.values()))
        parent = Path(first_file).parent
        for candidate in (parent / "README.md", parent.parent / "README.md"):
            if (root / candidate).exists():
                return candidate.as_posix()

    return "README.md"


def _get_readme_link(item: dict, registry: dict, root: Path) -> str:
    repo = str(registry.get("repository", "")).rstrip("/")
    rel = _get_readme_rel_path(item, root)
    if rel.startswith(("http://", "https://")):
        return rel
    return f"{repo}/blob/main/{rel.lstrip('/')}" if repo else rel


def _get_docs_url(item: dict, root: Path) -> str:
    rel = _get_readme_rel_path(item, root)
    if rel.startswith(("http://", "https://")):
        return rel
    clean = rel.lstrip("/")
    if clean == "README.md":
        return f"{DOCS_BASE_URL}/"
    if clean.endswith("/README.md"):
        clean = clean[: -len("/README.md")]
    elif clean.endswith(".md"):
        clean = clean[:-3]
    clean = clean.strip("/")
    return f"{DOCS_BASE_URL}/{clean}/" if clean else f"{DOCS_BASE_URL}/"


def cmd_get(args: argparse.Namespace) -> int:
    item = _resolve_template_or_error(args.name)
    if item is None:
        return 1

    try:
        code = read_template_code(item, lang=args.lang, full=args.full)
    except (KeyError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(code, encoding="utf-8")
        print(f"Wrote {item['id']} ({normalize_lang(args.lang)}) -> {out_path}")
        return 0

    if args.copy:
        if copy_to_clipboard(code):
            print(f"Copied {item['id']} ({normalize_lang(args.lang)}) to clipboard!")
            return 0
        print(_clipboard_missing_message(), file=sys.stderr)
        return 1

    sys.stdout.write(code)
    return 0


def cmd_diff(args: argparse.Namespace) -> int:
    item = _resolve_template_or_error(args.name)
    if item is None:
        return 2

    path = Path(args.file)
    language = args.lang or {".py": "py", ".cpp": "cpp", ".java": "java"}.get(path.suffix.lower())
    if not language:
        print("Cannot infer language. Pass --lang py, cpp, or java.", file=sys.stderr)
        return 2

    try:
        lang = normalize_lang(language)
        template = read_template_code(item, lang)
        local = path.read_text(encoding="utf-8")
    except KeyError as exc:
        print(exc.args[0], file=sys.stderr)
        return 2
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2

    changed = False
    for line in unified_diff(
        template.splitlines(),
        local.splitlines(),
        fromfile=item["files"][lang],
        tofile=args.file,
        lineterm="",
    ):
        print(line)
        changed = True
    return int(changed)


def cmd_info(args: argparse.Namespace) -> int:
    item = _resolve_template_or_error(args.name)
    if item is None:
        return 1

    registry = load_registry()
    root = get_asset_root()
    langs = ", ".join(sorted(item.get("files", {}).keys()))
    short_prefix = item.get("short_prefix", "")
    prefix_str = f"{item['prefix']} (short: {short_prefix})" if short_prefix else item["prefix"]
    readme_link = _get_readme_link(item, registry, root)

    print(f"ID:         {item['id']}")
    print(f"Name:       {item['name']}")
    print(f"Category:   {item['category']}")
    print(f"Languages:  {langs}")
    print(f"Prefix:     {prefix_str}")
    print(f"README:     {readme_link}")
    return 0


def cmd_open(args: argparse.Namespace) -> int:
    item = _resolve_template_or_error(args.name)
    if item is None:
        return 1

    url = _get_docs_url(item, get_asset_root())
    print(url)
    if args.print_url:
        return 0

    if not webbrowser.open(url):
        print(
            "Could not open a browser automatically; open the URL above manually.",
            file=sys.stderr,
        )
        return 1
    return 0


def _detect_platform(url: str) -> str:
    lower = url.lower()
    for domain, label in _PLATFORM_LABELS:
        if domain in lower:
            return label
    return "Practice"


def _parse_problems_from_markdown(text: str, topic: str, readme: str) -> list[dict[str, str]]:
    problems: list[dict[str, str]] = []
    seen_urls: set[str] = set()
    for match in _PROBLEM_LINK_RE.finditer(text):
        title = match.group(1).strip()
        url = match.group(2).strip()
        if not title or url in seen_urls:
            continue
        seen_urls.add(url)
        problems.append(
            {
                "topic": topic,
                "title": title,
                "platform": _detect_platform(url),
                "url": url,
                "readme": readme,
            }
        )
    return problems


def _collect_problems(root: Path | None = None) -> list[dict[str, str]]:
    base = root if root is not None else get_asset_root()
    readmes: list[tuple[str, Path]] = []
    for top in TOPIC_DIRS:
        top_dir = base / top
        if not top_dir.is_dir():
            continue
        for readme_path in top_dir.rglob("README.md"):
            rel = readme_path.relative_to(base).as_posix()
            readmes.append((rel, readme_path))
    readmes.sort(key=lambda pair: pair[0])

    problems: list[dict[str, str]] = []
    for rel, readme_path in readmes:
        rel_path = Path(rel)
        topic = rel_path.parent.name
        text = readme_path.read_text(encoding="utf-8")
        problems.extend(_parse_problems_from_markdown(text, topic=topic, readme=rel))
    return problems


def _filter_problems_by_topic(
    problems: list[dict[str, str]], topic: str, root: Path
) -> list[dict[str, str]]:
    q = topic.strip().lower()
    exact = [p for p in problems if p["topic"].lower() == q]
    if exact:
        return exact

    by_dir = [p for p in problems if p["readme"].lower().startswith(f"{q}/")]
    if by_dir:
        return by_dir

    item = find_template(q)
    if item is not None:
        readme_rel = _get_readme_rel_path(item, root).lower()
        by_template = [p for p in problems if p["readme"].lower() == readme_rel]
        if by_template:
            return by_template

    topic_names = sorted({p["topic"] for p in problems if q in p["topic"].lower()})
    if len(topic_names) == 1:
        target = topic_names[0]
        return [p for p in problems if p["topic"] == target]

    return []


def _mulberry32_index(seed: int, count: int) -> int:
    t = (seed & 0xFFFFFFFF)
    t = (t + 0x6D2B79F5) & 0xFFFFFFFF
    x = ((t ^ (t >> 15)) * (t | 1)) & 0xFFFFFFFF
    x = (x ^ ((x + (((x ^ (x >> 7)) * (x | 61)) & 0xFFFFFFFF)) & 0xFFFFFFFF)) & 0xFFFFFFFF
    val = (x ^ (x >> 14)) & 0xFFFFFFFF
    return val % count


def _parse_seed_value(raw_seed: str) -> int | None:
    stripped = raw_seed.strip()
    if not stripped or not re.fullmatch(r"[+-]?\d+", stripped):
        return None
    return int(stripped)


def cmd_random(args: argparse.Namespace) -> int:
    seed: int | None = None
    if args.seed is not None:
        seed = _parse_seed_value(args.seed)
        if seed is None:
            print(
                f"Invalid --seed value '{args.seed}'. Must be an integer.",
                file=sys.stderr,
            )
            return 1

    root = get_asset_root()
    problems = _collect_problems(root)
    if not problems:
        print("No curated practice problems found.", file=sys.stderr)
        return 1

    if args.topic:
        matches = _filter_problems_by_topic(problems, args.topic, root)
        if not matches:
            available = ", ".join(sorted({p["topic"] for p in problems}))
            print(
                f"No curated problems found for topic '{args.topic}'.",
                file=sys.stderr,
            )
            if available:
                print(f"Available topics: {available}", file=sys.stderr)
            return 1
    else:
        matches = problems

    idx = _mulberry32_index(seed, len(matches)) if seed is not None else random.randrange(len(matches))
    picked = matches[idx]
    print(f"Topic:      {picked['topic']}")
    print(f"Problem:    {picked['title']}")
    print(f"Platform:   {picked['platform']}")
    print(f"URL:        {picked['url']}")
    print(f"README:     {picked['readme']}")
    return 0


def cmd_new(args: argparse.Namespace) -> int:
    created = scaffold_contest(
        contest_dir=Path(args.folder),
        problems=args.problems or None,
        lang=args.lang,
        fast_py=args.fast,
        include_stress=args.stress,
        include_expected=args.expected,
        force=args.force,
    )
    if not created:
        print(f"No new files created in {args.folder} (use --force to overwrite existing files).")
        return 0
    print(f"Scaffolded contest workspace in {args.folder}/:")
    for path in created:
        print(f"  + {path}")
    return 0


def cmd_snippets(args: argparse.Namespace) -> int:
    if args.action == "install":
        return cmd_setup(args)
    if args.action == "uninstall":
        removed = uninstall_snippets(
            editor=args.editor, target_dir=Path(args.dir) if args.dir else None
        )
        if not removed:
            print("No dsa-cheatsheet snippet files found to remove.")
            return 0
        for p in removed:
            print(f"  [removed] {p}")
        return 0
    if args.action == "path":
        detected = detect_editors()
        if not detected:
            print("No global VS Code/Cursor/Windsurf folder detected (fallback: ./.vscode).")
            return 0
        for label, p in detected:
            print(f"  {label:<10} -> {p}")
        return 0
    return 1


def cmd_stress(args: argparse.Namespace) -> int:
    script = get_asset_root() / "cp-kit" / "debugging" / "stress_test.py"
    cmd = [
        sys.executable,
        str(script),
        "--gen",
        args.gen,
        "--sol",
        args.sol,
        "--brute",
        args.brute,
        "--runs",
        str(args.runs),
        "--timeout",
        str(args.timeout),
        "--save",
        args.save,
    ]
    return subprocess.run(cmd).returncode


def cmd_run(args: argparse.Namespace) -> int:
    return run_solution(
        file_path=Path(args.file),
        input_file=Path(args.input_file) if args.input_file else None,
        expected_file=Path(args.expected) if args.expected else None,
        use_pypy=args.pypy,
        timeout=args.timeout,
        run_all=args.all,
        eps=args.eps,
    )


def cmd_listen(args: argparse.Namespace) -> int:
    try:
        return run_listener(
            port=args.port,
            base_dir=Path(args.dir) if args.dir else None,
            lang=args.lang,
            fast_py=args.fast,
            force=args.force,
        )
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1


def cmd_doctor(_args: argparse.Namespace) -> int:
    print(f"dsa-templates v{__version__} environment check\n")
    tools = [
        ("python3", "Python 3 (for Python templates & stress tester)"),
        ("pypy3", "PyPy 3 (optional: faster local CP testing)"),
        ("g++", "C++ compiler (for C++20 templates)"),
        ("javac", "Java compiler (for Java templates)"),
        ("node", "Node.js (optional: for `npx dsa-templates`)"),
    ]
    for exe, label in tools:
        found = shutil.which(exe)
        status = f"OK ({found})" if found else "not found"
        print(f"  {exe:<10} {status:<45} {label}")

    print("\nDetected editors & installed snippet packs:")
    detected = detect_editors()
    if not detected:
        print("  None detected globally. Run `dsa setup --editor local` for workspace `.vscode/` snippets.")
    else:
        for label, snip_dir in detected:
            installed = [lang for lang, fn in SNIPPET_FILENAMES.items() if (snip_dir / fn).exists()]
            info = ", ".join(installed) if installed else "not installed yet -> run `dsa setup`"
            print(f"  {label:<10} {snip_dir} [{info}]")
    return 0


def _prompt_choice(prompt: str, default: str) -> str:
    try:
        raw = input(prompt).strip()
    except EOFError:
        return default
    return raw if raw else default


def _prompt_yes_no(prompt: str, default: bool = True) -> bool:
    while True:
        try:
            raw = input(prompt).strip().lower()
        except EOFError:
            return default
        if not raw:
            return default
        if raw in ("y", "yes"):
            return True
        if raw in ("n", "no"):
            return False
        print("Please enter 'y' or 'n'.")


def cmd_init(args: argparse.Namespace) -> int:
    try:
        default_lang = normalize_lang(args.lang or "py")
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if args.non_interactive:
        lang = default_lang
        install_snips = not args.no_snippets
        create_practice = not args.no_practice
    else:
        print("Welcome to dsa-templates! Let's get you set up in 3 quick steps.\n")
        while True:
            raw_lang = _prompt_choice(
                f"1/3 Preferred language (py / cpp / java) [{default_lang}]: ",
                default_lang,
            )
            try:
                lang = normalize_lang(raw_lang)
                break
            except ValueError as exc:
                print(f"{exc} Please try again.")

        install_snips = _prompt_yes_no(
            "2/3 Install VS Code / Cursor / Windsurf snippets now? [Y/n]: ",
            default=True,
        )
        create_practice = _prompt_yes_no(
            f"3/3 Create sample {args.folder}/ folder and run a first test? [Y/n]: ",
            default=True,
        )
        print()

    if install_snips:
        setup_args = argparse.Namespace(
            lang="all",
            editor=args.editor,
            dir=args.dir,
            prefix_only=False,
        )
        rc = cmd_setup(setup_args)
        if rc != 0:
            return rc
        print()

    if create_practice:
        practice_dir = Path(args.folder)
        ext = {"py": ".py", "cpp": ".cpp", "java": ".java"}[lang]
        created = scaffold_contest(
            contest_dir=practice_dir,
            problems=["A"],
            lang=lang,
            fast_py=False,
            include_stress=False,
            force=args.force,
        )
        exp_file = practice_dir / "expected.txt"
        if not exp_file.exists() or args.force:
            exp_file.write_text("6\n", encoding="utf-8")
            created.append(exp_file)

        print(f"Scaffolded sample workspace in {args.folder}/:")
        for p in created:
            print(f"  + {p}")

        target_file = practice_dir / f"A{ext}"
        if lang == "cpp" and not (shutil.which("g++") or shutil.which("clang++")):
            print(
                f"Note: C++ compiler (g++/clang++) not found locally — install one and run `dsa run {target_file}` (check with `dsa doctor`)."
            )
            return 0
        if lang == "java" and not shutil.which("javac"):
            print(
                f"Note: Java compiler (javac) not found locally — install JDK 17+ and run `dsa run {target_file}` (check with `dsa doctor`)."
            )
            return 0

        print(f"\nRunning your first test (`dsa run {target_file}`)...")
        return run_solution(file_path=target_file)

    if not install_snips:
        print("Setup complete! Run `dsa --help` anytime to explore commands.")
    return 0


def _generate_completion(shell: str, template_ids: list[str]) -> str:
    cmds = " ".join(SUBCOMMANDS)
    templates = " ".join(_quote_completion_word(template_id, shell) for template_id in template_ids)
    categories = " ".join(CATEGORIES)
    snip_actions = " ".join(SNIPPET_ACTIONS)
    shells = " ".join(SUPPORTED_SHELLS)

    if shell == "bash":
        return (
            "# bash completion for dsa (dsa-templates)\n"
            "_dsa_completion() {\n"
            '    local cur="${COMP_WORDS[COMP_CWORD]}"\n'
            f'    local commands="{cmds}"\n'
            f"    local -a templates=({templates})\n"
            "    local i positional_count=0\n"
            "\n"
            "    if [[ ${COMP_CWORD} -eq 1 ]]; then\n"
            '        COMPREPLY=( $(compgen -W "${commands}" -- "${cur}") )\n'
            "        return 0\n"
            "    fi\n"
            "\n"
            '    case "${COMP_WORDS[1]}" in\n'
            "        get|diff|info|open)\n"
            "            for ((i = 2; i < COMP_CWORD; i++)); do\n"
            '                case "${COMP_WORDS[i]}" in\n'
            "                    --lang|-l)\n"
            "                        if (( i + 1 == COMP_CWORD )); then\n"
            "                            positional_count=1\n"
            "                            break\n"
            "                        fi\n"
            "                        ((i += 1))\n"
            "                        ;;\n"
            "                    --*) ;;\n"
            "                    *) ((positional_count += 1)) ;;\n"
            "                esac\n"
            "            done\n"
            "            if [[ ${positional_count} -eq 0 ]]; then\n"
            "                COMPREPLY=()\n"
            '                local template\n'
            '                for template in "${templates[@]}"; do\n'
            '                    [[ "${template}" == "${cur}"* ]] && COMPREPLY+=("${template}")\n'
            "                done\n"
            "            fi\n"
            "            ;;\n"
            "        list)\n"
            "            if [[ ${COMP_CWORD} -eq 2 ]]; then\n"
            f'                COMPREPLY=( $(compgen -W "{categories}" -- "${{cur}}") )\n'
            "            fi\n"
            "            ;;\n"
            "        snippets)\n"
            "            if [[ ${COMP_CWORD} -eq 2 ]]; then\n"
            f'                COMPREPLY=( $(compgen -W "{snip_actions}" -- "${{cur}}") )\n'
            "            fi\n"
            "            ;;\n"
            "        completion)\n"
            "            if [[ ${COMP_CWORD} -eq 2 ]]; then\n"
            f'                COMPREPLY=( $(compgen -W "{shells}" -- "${{cur}}") )\n'
            "            fi\n"
            "            ;;\n"
            "    esac\n"
            "}\n"
            "complete -o default -F _dsa_completion dsa\n"
        )

    if shell == "zsh":
        return (
            "#compdef dsa\n"
            "# zsh completion for dsa (dsa-templates)\n"
            "_dsa() {\n"
            "    local -a commands templates categories snippet_actions shells\n"
            "    local i positional_count=0\n"
            "    commands=(\n"
            f"        {cmds}\n"
            "    )\n"
            "    templates=(\n"
            f"        {templates}\n"
            "    )\n"
            f"    categories=({categories})\n"
            f"    snippet_actions=({snip_actions})\n"
            f"    shells=({shells})\n"
            "\n"
            "    if (( CURRENT == 2 )); then\n"
            '        compadd -- "${commands[@]}"\n'
            "        return\n"
            "    fi\n"
            "\n"
            '    case "${words[2]}" in\n'
            "        get|diff|info|open)\n"
            "            for (( i=3; i<CURRENT; i++ )); do\n"
            '                case "${words[i]}" in\n'
            "                    --lang|-l)\n"
            "                        if (( i + 1 == CURRENT )); then\n"
            "                            return\n"
            "                        fi\n"
            "                        (( i += 1 ))\n"
            "                        ;;\n"
            "                    --*) ;;\n"
            "                    *) (( positional_count += 1 )) ;;\n"
            "                esac\n"
            "            done\n"
            "            if (( positional_count == 0 )); then\n"
            '                compadd -- "${templates[@]}"\n'
            '            elif [[ "${words[2]}" == diff ]] && (( positional_count == 1 )); then\n'
            "                _files\n"
            "            fi\n"
            "            ;;\n"
            "        list)\n"
            '            (( CURRENT == 3 )) && compadd -- "${categories[@]}"\n'
            "            ;;\n"
            "        snippets)\n"
            '            (( CURRENT == 3 )) && compadd -- "${snippet_actions[@]}"\n'
            "            ;;\n"
            "        completion)\n"
            '            (( CURRENT == 3 )) && compadd -- "${shells[@]}"\n'
            "            ;;\n"
            "    esac\n"
            "}\n"
            "compdef _dsa dsa\n"
        )

    return (
        "# fish completion for dsa (dsa-templates)\n"
        f"set -l __dsa_commands {cmds}\n"
        f"set -l __dsa_templates {' '.join(_quote_completion_word(template_id, shell) for template_id in template_ids)}\n"
        "\n"
        "function __dsa_diff_needs_template\n"
        "    set -l args (commandline -opc)\n"
        '    test "$args[2]" = diff; or return 1\n'
        "    set -e args[1..2]\n"
        "    argparse l/lang= -- $args 2>/dev/null; or return 1\n"
        "    test (count $argv) -eq 0\n"
        "end\n"
        "\n"
        'complete -c dsa -f -n "not __fish_seen_subcommand_from $__dsa_commands" -a "$__dsa_commands"\n'
        'complete -c dsa -f -n "__fish_seen_subcommand_from get info open" -a "$__dsa_templates"\n'
        'complete -c dsa -f -n __dsa_diff_needs_template -a "$__dsa_templates"\n'
        f'complete -c dsa -f -n "__fish_seen_subcommand_from list" -a "{categories}"\n'
        f'complete -c dsa -f -n "__fish_seen_subcommand_from snippets" -a "{snip_actions}"\n'
        f'complete -c dsa -f -n "__fish_seen_subcommand_from completion" -a "{shells}"\n'
    )


def _quote_completion_word(value: str, shell: str) -> str:
    if shell in {"bash", "zsh"}:
        return "'" + value.replace("'", "'\\''") + "'"
    return "'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'"


def cmd_completion(args: argparse.Namespace) -> int:
    raw_shell = args.shell
    if not raw_shell:
        print("Usage: dsa completion <bash|zsh|fish>", file=sys.stderr)
        return 1

    shell = raw_shell.strip().lower()
    if shell not in SUPPORTED_SHELLS:
        print(
            f"Unsupported shell '{raw_shell}'. Choose from: {', '.join(SUPPORTED_SHELLS)}.",
            file=sys.stderr,
        )
        return 1

    registry = load_registry()
    template_ids = sorted(item["id"] for item in registry.get("templates", []))
    sys.stdout.write(_generate_completion(shell, template_ids))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dsa",
        description="Beginner-friendly CLI & VS Code snippet manager for DSA & Competitive Programming.",
        epilog=(
            "Quick start for beginners:\n"
            "  dsa init                               Interactive 60-second beginner setup wizard\n"
            "  dsa setup                              Install VS Code / Cursor / Windsurf snippets\n"
            "  dsa new round-1 A B C D --lang py      Scaffold contest files + input.txt\n"
            "  dsa listen --lang py                   Listen for Competitive Companion problems\n"
            "  dsa run round-1/A.py                   Compile (if C++/Java), run with input.txt, time in ms\n"
            "  dsa get bit --lang cpp --copy          Copy clean Fenwick Tree to clipboard\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("-V", "--version", action="version", version=f"dsa-templates {__version__}")
    sub = parser.add_subparsers(dest="command")

    # init
    p_init = sub.add_parser(
        "init", help="Interactive beginner wizard (language, snippets, sample practice-1/, first run)"
    )
    p_init.add_argument(
        "--non-interactive",
        action="store_true",
        help="Skip interactive prompts and use defaults or provided flags",
    )
    p_init.add_argument(
        "-l", "--lang", default=None, help="Preferred language: py, cpp, java (default: py)"
    )
    p_init.add_argument(
        "--editor",
        default="auto",
        choices=("auto", "vscode", "cursor", "windsurf", "insiders", "local"),
        help="Target editor for snippets (default: auto)",
    )
    p_init.add_argument("--dir", help="Install snippets into an explicit directory path")
    p_init.add_argument("--folder", default="practice-1", help="Sample practice folder name (default: practice-1)")
    p_init.add_argument("--no-snippets", action="store_true", help="Skip snippet installation in non-interactive mode")
    p_init.add_argument("--no-practice", action="store_true", help="Skip sample folder creation in non-interactive mode")
    p_init.add_argument("-f", "--force", action="store_true", help="Overwrite existing practice files")
    p_init.set_defaults(func=cmd_init)

    # setup
    p_setup = sub.add_parser("setup", help="One-command VS Code / Cursor / Windsurf snippet setup")
    p_setup.add_argument(
        "--editor",
        default="auto",
        choices=("auto", "vscode", "cursor", "windsurf", "insiders", "local"),
        help="Target editor (default: auto-detect all installed editors)",
    )
    p_setup.add_argument(
        "--lang",
        default="all",
        choices=("all", "py", "cpp", "java"),
        help="Language snippet pack to install (default: all)",
    )
    p_setup.add_argument("--dir", help="Install snippets into an explicit directory path")
    p_setup.add_argument(
        "--prefix-only",
        action="store_true",
        help="Install only `dsa-*` triggers (disable short aliases like `cp`, `sl`, `dsu`)",
    )
    p_setup.set_defaults(func=cmd_setup)

    # list
    p_list = sub.add_parser("list", help="List all available templates and VS Code prefixes")
    p_list.add_argument(
        "category",
        nargs="?",
        choices=("starter", "data-structure", "algorithm", "math"),
        help="Optional category filter",
    )
    p_list.add_argument(
        "--json",
        action="store_true",
        help="Output matching templates as a JSON array",
    )
    p_list.set_defaults(func=cmd_list)

    # stats
    p_stats = sub.add_parser("stats", help="Show template counts by category and language")
    p_stats.add_argument("--json", action="store_true", help="Output counts as JSON")
    p_stats.set_defaults(func=cmd_stats)

    # search
    p_search = sub.add_parser("search", help="Search templates by keyword or tag")
    p_search.add_argument("query", nargs="+", help="Search keywords (e.g. xor, median, lca)")
    p_search.add_argument(
        "--json",
        action="store_true",
        help="Output matching templates as a JSON array",
    )
    p_search.set_defaults(func=cmd_search)

    # get
    p_get = sub.add_parser("get", help="Print, copy, or save any template")
    p_get.add_argument("name", help="Template ID, prefix, or short alias (e.g. fenwick, bit, sl, lca)")
    p_get.add_argument("-l", "--lang", default="py", help="Language: py, cpp, java (default: py)")
    p_get.add_argument("-c", "--copy", action="store_true", help="Copy directly to clipboard")
    p_get.add_argument("-o", "--output", help="Write template to a file path")
    p_get.add_argument("--full", action="store_true", help="Include smoke-test main() block")
    p_get.set_defaults(func=cmd_get)

    # diff
    p_diff = sub.add_parser("diff", help="Compare a clean template with a local file")
    p_diff.add_argument("name", help="Template ID, prefix, or short alias")
    p_diff.add_argument("file", help="Local file to compare")
    p_diff.add_argument("-l", "--lang", help="Override the file extension: py, cpp, java")
    p_diff.set_defaults(func=cmd_diff)

    # info
    p_info = sub.add_parser("info", help="Show compact metadata and README link for a template")
    p_info.add_argument("name", help="Template ID, prefix, or short alias (e.g. fenwick, bit, sl, lca)")
    p_info.set_defaults(func=cmd_info)

    # open
    p_open = sub.add_parser("open", help="Open the live handbook page for a template in your browser")
    p_open.add_argument("name", help="Template ID, prefix, or short alias (e.g. segtree, bit, sl, lca)")
    p_open.add_argument(
        "--print",
        dest="print_url",
        action="store_true",
        help="Print the handbook URL without launching a browser",
    )
    p_open.set_defaults(func=cmd_open)

    # random
    p_random = sub.add_parser(
        "random",
        help="Pick a random curated practice problem from topic READMEs",
    )
    p_random.add_argument(
        "topic",
        nargs="?",
        help="Optional topic filter (e.g. graphs, dp, fenwick-tree, bit)",
    )
    p_random.add_argument(
        "--seed",
        default=None,
        help="Integer seed for deterministic problem selection",
    )
    p_random.set_defaults(func=cmd_random)

    # new
    p_new = sub.add_parser("new", help="Scaffold a contest folder (e.g. `dsa new round-999 A B C D`)")
    p_new.add_argument("folder", help="Contest directory name to create")
    p_new.add_argument("problems", nargs="*", help="Problem names (default: A B C D)")
    p_new.add_argument("-l", "--lang", default="py", help="Language: py, cpp, java (default: py)")
    p_new.add_argument("--fast", action="store_true", help="Use full bulk fast-IO + @bootstrap Python starter")
    p_new.add_argument("--stress", action="store_true", help="Also copy stress_test.py into the folder")
    p_new.add_argument(
        "-e",
        "--expected",
        action="store_true",
        help="Also create a starter expected.txt matching the default input.txt sample",
    )
    p_new.add_argument("-f", "--force", action="store_true", help="Overwrite existing files")
    p_new.set_defaults(func=cmd_new)

    # snippets
    p_snip = sub.add_parser("snippets", help="Install, uninstall, or show editor snippet paths")
    p_snip.add_argument("action", choices=("install", "uninstall", "path"))
    p_snip.add_argument(
        "--editor",
        default="auto",
        choices=("auto", "vscode", "cursor", "windsurf", "insiders", "local"),
    )
    p_snip.add_argument("--lang", default="all", choices=("all", "py", "cpp", "java"))
    p_snip.add_argument("--dir", help="Explicit target directory")
    p_snip.add_argument("--prefix-only", action="store_true")
    p_snip.set_defaults(func=cmd_snippets)

    # stress
    p_stress = sub.add_parser("stress", help="Run the bundled differential stress tester")
    p_stress.add_argument("--gen", required=True, help="Generator command")
    p_stress.add_argument("--sol", required=True, help="Solution command")
    p_stress.add_argument("--brute", required=True, help="Brute-force command")
    p_stress.add_argument("--runs", type=int, default=200)
    p_stress.add_argument("--timeout", type=float, default=5.0)
    p_stress.add_argument("--save", default="failing_case.txt")
    p_stress.set_defaults(func=cmd_stress)

    # run
    p_run = sub.add_parser("run", help="Compile (C++/Java) & run a solution against input.txt with ms timing")
    p_run.add_argument("file", help="Solution file (.py, .cpp, .java)")
    p_run.add_argument("--in", dest="input_file", help="Input file (default: sibling input.txt if present)")
    p_run.add_argument("--expected", help="Expected output file for PASS/FAIL diff (default: sibling expected.txt)")
    p_run.add_argument(
        "--all",
        action="store_true",
        help="Run all numbered sibling samples (input1.txt, input2.txt, ...) with optional expectedN.txt",
    )
    p_run.add_argument(
        "--pypy",
        action="store_true",
        help="Run .py files with pypy3 (falls back to CPython with an install hint if pypy3 is missing)",
    )
    p_run.add_argument("--timeout", type=float, default=5.0, help="Execution timeout in seconds (default: 5.0)")
    p_run.add_argument(
        "--eps",
        help="Maximum absolute and relative error allowed for numeric output tokens",
    )
    p_run.set_defaults(func=cmd_run)

    # doctor
    p_doc = sub.add_parser("doctor", help="Check compilers, editors, and snippet setup")
    p_doc.set_defaults(func=cmd_doctor)

    # listen
    p_listen = sub.add_parser(
        "listen",
        help="Listen for Competitive Companion JSON POSTs and scaffold problem folders",
    )
    p_listen.add_argument("-l", "--lang", default="py", help="Language: py, cpp, java (default: py)")
    p_listen.add_argument(
        "--port",
        type=int,
        default=DEFAULT_PORT,
        help=f"Port to listen on (default: {DEFAULT_PORT})",
    )
    p_listen.add_argument(
        "--dir",
        help="Output base directory for problem folders (default: current directory)",
    )
    p_listen.add_argument(
        "--fast",
        action="store_true",
        help="Use full bulk fast-IO + @bootstrap Python starter",
    )
    p_listen.add_argument("-f", "--force", action="store_true", help="Overwrite existing files")
    p_listen.set_defaults(func=cmd_listen)

    # completion
    p_comp = sub.add_parser(
        "completion",
        help="Print shell completion script for bash, zsh, or fish",
    )
    p_comp.add_argument(
        "shell",
        nargs="?",
        help="Target shell: bash, zsh, or fish",
    )
    p_comp.set_defaults(func=cmd_completion)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "command", None):
        parser.print_help()
        return 0
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
