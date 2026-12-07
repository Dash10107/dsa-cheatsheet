"""
Contest-ready Python / PyPy3 starter template.

Includes:
- Bulk C-level fast I/O (`sys.stdin.buffer.read().split()`)
- Anti-hack randomized XOR wrapper for dict/set integer keys (prevents CF TLE hacks)
- Generator-based `@bootstrap` trampoline for deep recursion without RecursionError
"""

from __future__ import annotations

import random
import sys
from collections.abc import Callable, Generator
from types import GeneratorType
from typing import Any

# Randomized XOR mask prevents quadratic hash-collision hacks on Codeforces
HASH_SALT = random.getrandbits(31)


def safe_key(x: int) -> int:
    """XOR an integer key with a per-run random salt before inserting into dict/set."""
    return x ^ HASH_SALT


def bootstrap(func: Callable[..., Generator[Any, Any, Any]]) -> Callable[..., Any]:
    """
    Trampoline decorator for deep recursive DFS/DP in Python/PyPy without stack overflow.

    Usage:
        @bootstrap
        def dfs(u, parent):
            total = 1
            for v in adj[u]:
                if v != parent:
                    total += yield dfs(v, u)
            yield total
    """
    stack: list[Generator[Any, Any, Any]] = []

    def wrapped(*args: Any, **kwargs: Any) -> Any:
        if stack:
            return func(*args, **kwargs)
        to = func(*args, **kwargs)
        while True:
            if isinstance(to, GeneratorType):
                stack.append(to)
                to = next(to)
            else:
                stack.pop()
                if not stack:
                    return to
                to = stack[-1].send(to)

    return wrapped


def solve_case(tokens: list[bytes], idx: int) -> tuple[str, int]:
    """Example single test-case solver reading n and an array of n ints."""
    n = int(tokens[idx])
    idx += 1
    total = 0
    for i in range(idx, idx + n):
        total += int(tokens[i])
    return str(total), idx + n


def main() -> None:
    tokens = sys.stdin.buffer.read().split()
    if not tokens:
        return
    t = int(tokens[0])
    idx = 1
    out: list[str] = []
    for _ in range(t):
        ans, idx = solve_case(tokens, idx)
        out.append(ans)
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
