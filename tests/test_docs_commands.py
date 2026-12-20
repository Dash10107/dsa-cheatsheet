"""Check that every `dsa ...` command shown in the Markdown docs is valid.

Commands in code blocks are parsed with the real CLI argument parser (nothing is executed),
and template names passed to `dsa get` must exist in the registry. Inline mentions in prose, such
as "`dsa new --lang cpp` creates...", are often partial, so for those only the subcommand and the
option names are checked. This catches docs drifting from the CLI, such as a renamed flag or a
removed template.
"""

from __future__ import annotations

import argparse
import re
import shlex
from pathlib import Path

import pytest

from dsa_cli.catalog import find_template
from dsa_cli.cli import build_parser

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"site_docs", "node_modules", ".git", ".venv", "venv", "dist", "build"}

FENCE_RE = re.compile(r"^\s*```")
INLINE_RE = re.compile(r"`((?:dsa|npx dsa-templates|uvx dsa-templates) [^`]+)`")
RUNNER_RE = re.compile(r"^(?:\$\s+)?(?:npx |uvx )?(?:dsa-templates|dsa)(?=\s|$)")
# Placeholders and syntax summaries rather than literal commands.
PLACEHOLDER_RE = re.compile(r"<[^>]+>|\.\.\.|\[[^\]]*\]|\w\\?\|\w")


def markdown_files() -> list[Path]:
    return sorted(
        p for p in ROOT.rglob("*.md") if not SKIP_DIRS.intersection(p.relative_to(ROOT).parts)
    )


def extract_commands(path: Path) -> list[tuple[int, str, bool]]:
    """Return (line number, command, is_complete) for each literal `dsa` command in a Markdown file."""
    commands: list[tuple[int, str, bool]] = []
    in_fence = False
    pending = ""
    pending_line = 0
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            pending = ""
            continue
        if in_fence:
            text = line.strip()
            if pending:
                text = pending + " " + text
            elif RUNNER_RE.match(text):
                pending_line = lineno
            else:
                continue
            if text.endswith("\\"):
                pending = text[:-1].strip()
                continue
            pending = ""
            commands.append((pending_line, text, True))
        else:
            for match in INLINE_RE.finditer(line):
                commands.append((lineno, match.group(1), False))
    return [(n, c, full) for n, c, full in commands if not PLACEHOLDER_RE.search(c)]


def to_argv(command: str) -> list[str]:
    tokens = shlex.split(command, comments=True)
    if tokens and tokens[0] == "$":
        tokens = tokens[1:]
    if tokens and tokens[0] in {"npx", "uvx"}:
        tokens = tokens[1:]
    if "|" in tokens:
        tokens = tokens[: tokens.index("|")]
    assert tokens and tokens[0] in {"dsa", "dsa-templates"}, command
    return tokens[1:]


def test_to_argv_ignores_shell_pipeline_after_cli_command() -> None:
    assert to_argv("dsa completion fish | source") == ["completion", "fish"]


DOC_COMMANDS = [
    pytest.param(command, complete, id=f"{path.relative_to(ROOT)}:{lineno}")
    for path in markdown_files()
    for lineno, command, complete in extract_commands(path)
]


def test_docs_contain_commands() -> None:
    assert len(DOC_COMMANDS) >= 20, "expected to find the CLI examples in the docs"


def check_partial(command: str, argv: list[str]) -> None:
    """For an inline mention, check that the subcommand exists and every option it uses is real."""
    parser = build_parser()
    subcommands = next(
        a for a in parser._actions if isinstance(a, argparse._SubParsersAction)
    ).choices
    assert argv[0] in subcommands, f"`{command}`: unknown subcommand {argv[0]!r}"
    known = set(subcommands[argv[0]]._option_string_actions)
    for token in argv[1:]:
        if token.startswith("-"):
            assert token.split("=")[0] in known, f"`{command}`: unknown option {token!r}"


@pytest.mark.parametrize(("command", "complete"), DOC_COMMANDS)
def test_documented_command_is_valid(command: str, complete: bool) -> None:
    argv = to_argv(command)
    if argv in (["--help"], ["-h"], ["--version"], ["-V"]):
        return
    if not complete:
        check_partial(command, argv)
        return
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        pytest.fail(f"`{command}` is not a valid command (argparse exit {exc.code})")
    if getattr(args, "command", None) == "get":
        assert find_template(args.name) is not None, f"`{command}`: unknown template {args.name!r}"
