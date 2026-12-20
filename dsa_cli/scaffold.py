"""Contest directory scaffolding (`dsa new round-999 A B C D`)."""

from __future__ import annotations

import shutil
from pathlib import Path

from dsa_cli.catalog import get_asset_root, normalize_lang

BEGINNER_PY_STARTER = '''import sys
input = sys.stdin.readline


def solve() -> None:
    n = int(input())
    arr = list(map(int, input().split()))
    print(sum(arr))


def main() -> None:
    t = int(input())
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
'''

BEGINNER_JAVA_STARTER = '''import java.io.*;
import java.util.*;

public class {class_name} {{
    static class FastScanner {{
        private final InputStream in;
        private final byte[] buffer = new byte[1 << 16];
        private int ptr = 0, len = 0;

        FastScanner(InputStream in) {{ this.in = in; }}

        private int readByte() throws IOException {{
            if (ptr >= len) {{
                len = in.read(buffer);
                ptr = 0;
                if (len <= 0) return -1;
            }}
            return buffer[ptr++];
        }}

        int nextInt() throws IOException {{
            int c, sign = 1, val = 0;
            do {{ c = readByte(); }} while (c <= ' ' && c != -1);
            if (c == '-') {{ sign = -1; c = readByte(); }}
            while (c > ' ') {{ val = val * 10 + (c - '0'); c = readByte(); }}
            return val * sign;
        }}
    }}

    public static void main(String[] args) throws Exception {{
        FastScanner fs = new FastScanner(System.in);
        StringBuilder out = new StringBuilder();
        int t = fs.nextInt();
        while (t-- > 0) {{
            int n = fs.nextInt();
            long sum = 0;
            for (int i = 0; i < n; i++) sum += fs.nextInt();
            out.append(sum).append('\\n');
        }}
        System.out.print(out);
    }}
}}
'''


EXT_MAP = {"py": ".py", "cpp": ".cpp", "java": ".java"}


def get_starter_content(lang: str, fast_py: bool = False, class_name: str = "Main") -> str:
    """Return starter template content for the normalized language."""
    norm = normalize_lang(lang)
    root = get_asset_root()
    if norm == "py":
        if fast_py:
            return (root / "cp-kit" / "templates" / "starter_fast_io.py").read_text(encoding="utf-8")
        return BEGINNER_PY_STARTER
    if norm == "cpp":
        return (root / "cp-kit" / "templates" / "starter_cpp20.cpp").read_text(encoding="utf-8")
    return BEGINNER_JAVA_STARTER.format(class_name=class_name)


def scaffold_contest(
    contest_dir: Path,
    problems: list[str] | None = None,
    lang: str = "py",
    fast_py: bool = False,
    include_stress: bool = False,
    include_expected: bool = False,
    force: bool = False,
) -> list[Path]:
    """Create a clean contest directory with ready-to-run starter files and input.txt."""
    norm = normalize_lang(lang)
    probs = problems if problems else ["A", "B", "C", "D"]
    contest_dir.mkdir(parents=True, exist_ok=True)
    root = get_asset_root()
    created: list[Path] = []

    ext = EXT_MAP[norm]
    starter = "" if norm == "java" else get_starter_content(norm, fast_py=fast_py)

    for prob in probs:
        safe_name = prob.strip()
        if not safe_name:
            continue
        target = contest_dir / f"{safe_name}{ext}"
        if target.exists() and not force:
            continue
        content = (
            get_starter_content(norm, fast_py=fast_py, class_name=safe_name)
            if norm == "java"
            else starter
        )
        target.write_text(content, encoding="utf-8")
        created.append(target)

    inp = contest_dir / "input.txt"
    if not inp.exists() or force:
        inp.write_text("1\n3\n1 2 3\n", encoding="utf-8")
        created.append(inp)

    if include_expected:
        exp = contest_dir / "expected.txt"
        if not exp.exists() or force:
            exp.write_text("6\n", encoding="utf-8")
            created.append(exp)

    if include_stress:
        src_stress = root / "cp-kit" / "debugging" / "stress_test.py"
        dst_stress = contest_dir / "stress_test.py"
        if src_stress.exists() and (not dst_stress.exists() or force):
            shutil.copy2(src_stress, dst_stress)
            created.append(dst_stress)

    return created
