# CLI & VS Code Snippets Guide

`dsa-templates` (from [`Dash10107/dsa-cheatsheet`](https://github.com/Dash10107/dsa-cheatsheet)) is a **CLI with no dependencies**, available for both **Python** and **Node.js**. It also installs **snippet packs for VS Code, Cursor and Windsurf**.

Both CLIs share the exact same verified `registry.json`, `snippets/`, and code templates — so every command behaves identically whether you use Python or Node.

---

## 1. Install

=== "Python (`pip` / `uvx`)"

    ```bash
    # Install from PyPI
    pip install dsa-templates

    # Or run without installing globally using uv:
    uvx dsa-templates setup
    ```

=== "Node.js (`npx` / `npm`)"

    ```bash
    # Run directly without global install
    npx dsa-templates setup

    # Optional global install (gives you the short `dsa` command everywhere):
    npm i -g dsa-templates
    ```

!!! tip "Verify your setup anytime"
    Run `dsa doctor` to check Python, `g++`, `javac`, clipboard tools, and detected VS Code / Cursor / Windsurf snippet directories on your machine.

---

## 2. Commands at a Glance

| Command | Example | What it does |
| :--- | :--- | :--- |
| **`dsa init`** | `dsa init` | Interactive beginner wizard: chooses your language (`py`/`cpp`/`java`), installs editor snippets, scaffolds `practice-1/`, and runs your first `[PASS]` check (`--non-interactive` supported). |
| **`dsa setup`** | `dsa setup` | Auto-detects VS Code, Cursor & Windsurf and installs snippet files cleanly without touching your personal snippets. |
| **`dsa new`** | `dsa new round-999 A B C D --lang py --expected --stress` | Scaffolds a contest folder with fast I/O starter files (`A`–`D`), `input.txt`, an optional starter `expected.txt` (`--expected` / `-e`), and an optional stress tester. |
| **`dsa listen`** | `dsa listen --lang py --port 10043` | Listens on `http://127.0.0.1:<port>` for Competitive Companion browser extension `POST`s and scaffolds problem folders with starter code + `input1.txt`/`expected1.txt`, … |
| **`dsa run`** | `dsa run round-999/A.cpp` | Compiles C++20 (`-std=c++20 -O2 -Wall -Wextra -DLOCAL`) or Java, feeds `input.txt`, prints runtime in ms, flags TLE, and diffs `expected.txt` if present. |
| **`dsa list`** | `dsa list data-structure` | Lists all 30 curated templates with their IDs, VS Code triggers, and supported languages (`--json` supported). |
| **`dsa search`** | `dsa search xor` | Fuzzy-searches templates by algorithm name, tag, complexity keyword, or problem type (`--json` supported). |
| **`dsa get`** | `dsa get bit --lang cpp --copy` | Prints, copies to clipboard (`--copy` / `-c`), or writes (`-o file`) a clean, `main()`-free template ready to paste into a submission. |
| **`dsa diff`** | `dsa diff seg A.cpp` | Shows a unified diff between a clean template and a local file. |
| **`dsa info`** | `dsa info bit` | Displays a compact metadata summary for a template (ID, name, category, supported languages, VS Code prefix, and README link) without dumping source code. |
| **`dsa open`** | `dsa open segtree --print` | Opens the live handbook page for a template in your browser (or prints its URL with `--print`). |
| **`dsa random`** | `dsa random graphs --seed 42` | Picks a random curated practice problem (LeetCode, Codeforces, CSES, AtCoder, SPOJ, Library Checker) from topic `README.md` files; supports an optional topic filter and deterministic `--seed <int>`. |
| **`dsa snippets`** | `dsa snippets path` / `uninstall` | Inspects detected editor snippet directories or removes installed snippet files cleanly. |
| **`dsa stress`** | `dsa stress --gen "python3 gen.py" --sol "python3 sol.py" --brute "python3 brute.py" --runs 300` | Runs the bundled differential stress tester to find minimal counterexamples against a brute-force solution. |
| **`dsa doctor`** | `dsa doctor` | Checks compilers (`python3`, `g++`, `javac`), clipboard utilities, and snippet installation health. |
| **`dsa completion`** | `dsa completion bash` | Prints a shell completion script (`bash`, `zsh`, or `fish`) for all subcommands and template IDs from `registry.json`. |
| **`dsa stats`** | `dsa stats --json` | Shows template counts by category and language (`--json` supported). |

---

## 3. Your first contest

```bash
# Fastest 60-second start (interactive wizard: language + snippets + practice-1/ + first [PASS] run):
dsa init

# Step 1: One-time editor snippet install (VS Code, Cursor, Windsurf)
dsa setup

# Step 2: Scaffold a new contest folder (use --lang cpp or --lang java if preferred)
#         Add --expected (or -e) to also create a starter expected.txt matching input.txt
dsa new cf-round-1000 A B C D --lang py

# Step 3: Paste sample input into cf-round-1000/input.txt
#         (Optional: paste expected output into cf-round-1000/expected.txt, or pass -e above)

# Step 4: Run, time in ms, and auto-check against expected.txt
dsa run cf-round-1000/A.py
```

Example output from `dsa run`:

```text
6
[PASS] A.py < input.txt matched expected.txt (18.4 ms)
```

If your answer differs from `expected.txt`, `dsa run` prints a clear side-by-side diff (`[FAIL]`) and exits non-zero. If your code hangs past `--timeout <seconds>` (default `5.0`), it stops cleanly with `[TLE]` and exits with code `124`.

### Useful `dsa run` Flags

- `--in sample2.txt` — feed a custom input file instead of auto-detected `input.txt`
- `--expected out2.txt` — compare stdout against a custom expected output file
- `--all` — auto-detect and run all numbered sibling sample files (`input1.txt`, `input2.txt`, …, `input10.txt` sorted numerically) paired with optional `expected1.txt`, `expected2.txt`, …; compiles C++/Java **once** before running every sample, prints per-case status plus a `[SUMMARY]` line, and exits non-zero if any sample fails (falls back to `input.txt` / `expected.txt` when no numbered samples exist)
- `--eps <tol>` — compare whitespace-separated tokens using a finite, non-negative tolerance. The token count and all non-numeric tokens must match exactly. Without this flag, `dsa run` keeps its usual text comparison.
- `--timeout <seconds>` — change the time limit in seconds (default `5.0`), e.g. `dsa run A.py --timeout 2.0`
- `--pypy` — run `.py` files with `pypy3` instead of CPython, to check timing the way Codeforces PyPy3 submissions run (other languages ignore it)

```bash
dsa run a-two-sum/solution.py --all
dsa run A.py --timeout 2.0
dsa run A.py --eps 1e-6
dsa run cf-round-1000/A.py --pypy
```

With `--eps 1e-6`, `pi 3.1415926` matches `pi 3.141593`. For each pair of finite numbers `a` and `b`, **both** the absolute error `abs(a - b)` and the relative error `abs(a - b) / max(abs(a), abs(b))` must be at most the tolerance. Two zeros match. Identical tokens match as text. If different tokens require comparison and a decimal token exceeds 1,024 characters, the CLI reports a comparison limit error and exits with status 1. The same length limit applies to the tolerance. The same rule applies to every sample with `--all`.

The comparison uses the original decimal digits, so `10000000000000001` differs from `10000000000000000` by exactly one. Tokens that overflow or underflow the floating-point range are compared as text.

If `pypy3` is not on your `PATH`, `dsa run --pypy` prints an install hint ([pypy.org/download](https://pypy.org/download.html), `brew install pypy3`, `sudo apt install pypy3` or `conda install -c conda-forge pypy`) and runs your file with CPython instead, so the exit code is still your program's own result. `dsa doctor` shows whether `pypy3` is found. The Python and Node.js CLIs behave the same way.

### Machine-Readable Output (`--json`)

Both `dsa list` and `dsa search` accept `--json` (before or after positional arguments) to emit a clean JSON array to `stdout` with no banners or footers, and `[]` (exit code `0`) when no entries match:

```bash
dsa list --json
dsa list data-structure --json
dsa search segtree --json
```

Each entry in the JSON array has the following keys:

- `id` — template identifier (e.g., `"segtree"`)
- `name` — human-readable template title
- `category` — template category (`"starter"`, `"data-structure"`, `"algorithm"`, or `"math"`)
- `prefix` — primary VS Code snippet prefix (e.g., `"dsa-seg"`)
- `languages` — sorted array of supported language keys (e.g., `["cpp", "py"]`)

Example output for `dsa search segtree --json`:

```json
[
  {
    "id": "coord-compress",
    "name": "Coordinate Compression",
    "category": "math",
    "prefix": "dsa-compress",
    "languages": [
      "cpp",
      "py"
    ]
  },
  {
    "id": "segtree",
    "name": "Segment Tree (Iterative Monoid & Lazy)",
    "category": "data-structure",
    "prefix": "dsa-seg",
    "languages": [
      "cpp",
      "py"
    ]
  }
]
```

### Copying Templates (`dsa get --copy`)

Pass `--copy` (or `-c`) to `dsa get` to copy a template straight to your system clipboard:

```bash
dsa get fenwick --lang py --copy
dsa get bit --lang cpp -c
```

Supported OS-native clipboard utilities (zero extra dependencies):

- **macOS:** `pbcopy`
- **Linux:** `wl-copy` (Wayland), `xclip -selection clipboard` (X11), `xsel --clipboard --input` (X11) — tried in that order
- **Windows:** `clip`

If no supported clipboard utility is installed or working, both the Python and Node.js CLIs print a clear error message to `stderr` listing the utilities tried (with an install hint on Linux) and exit with status `1` instead of writing the template to `stdout`. Omit `--copy` to print to `stdout`, or use `-o <file>` to save directly to a file.

### Comparing a local file (`dsa diff`)

Start with the same clean template that `dsa get` prints. After editing your copy, compare it without compiling, running or changing the file.

```bash
dsa get seg --lang cpp -o A.cpp
# Edit A.cpp, then compare your version with the template.
dsa diff seg A.cpp
dsa diff bit notes.txt --lang py
```

The command infers the language from `.py`, `.cpp` or `.java`. Use `-l` or `--lang` to override the extension. In the unified diff, `-` marks lines from the template and `+` marks lines from your file. Line ending style and a single final newline do not affect the comparison.

The exit status is `0` for identical lines (no output), `1` for differences, or `2` for an error such as a missing file or an unavailable language.

### Template Metadata (`dsa info`)

Use `dsa info <template>` to inspect a template's metadata without printing its source code:

```bash
dsa info fenwick
```

It displays:

- `ID` — template identifier
- `Name` — human-readable template title
- `Category` — template category (`starter`, `data-structure`, `algorithm`, or `math`)
- `Languages` — supported language keys
- `Prefix` — VS Code snippet prefix (and short alias, if any)
- `README` — link to the template's documentation README

```text
ID:         fenwick
Name:       Fenwick Tree (BIT & RangeFenwick)
Category:   data-structure
Languages:  cpp, py
Prefix:     dsa-bit (short: bit)
README:     https://github.com/Dash10107/dsa-cheatsheet/blob/main/data-structures/fenwick-tree/README.md
```

### Opening Handbook Docs (`dsa open`)

Use `dsa open <id-or-prefix>` to jump directly to a template's live handbook page on GitHub Pages, or pass `--print` to print the URL without launching a browser:

```bash
dsa open segtree
dsa open segtree --print
dsa open bit --print
```

Example output for `dsa open segtree --print`:

```text
https://dash10107.github.io/dsa-cheatsheet/data-structures/segment-tree/
```

Both exact template IDs (e.g. `segtree`, `coord-compress`) and unambiguous prefixes/aliases (e.g. `bit`, `dsa-seg`) are supported. Unknown or ambiguous queries exit with status `1` and print suggestions to `stderr`.

### Random Practice Problem Picker (`dsa random`)

Use `dsa random [topic] [--seed <int>]` to pick a curated practice problem (LeetCode, Codeforces, CSES, AtCoder, SPOJ, or Library Checker) directly from the topic `README.md` files under `algorithms/`, `data-structures/`, and `utils/`:

```bash
dsa random
dsa random graphs
dsa random dp --seed 42
dsa random bit --seed 42
```

- Pass an optional `topic` filter matching a topic folder name (e.g. `graphs`, `dp`, `fenwick-tree`), a top-level directory (`algorithms`, `data-structures`), or a template ID/alias (e.g. `bit`, `segtree`).
- Pass `--seed <int>` for deterministic selection — the same integer seed picks the exact same problem in both the Python and Node.js CLIs (using a shared 32-bit Mulberry32 calculation).
- Unknown topics, topics with no curated problem links, or invalid `--seed` values print a helpful error message to `stderr` and exit with status `1`.

### Competitive Companion Integration (`dsa listen`)

```bash
dsa listen --lang py [--port 10043] [--dir .] [--fast] [--force]
```

Start `dsa listen` in your contest directory, then click the **Competitive Companion** browser extension on any Codeforces, AtCoder, or CSES problem page. For each incoming problem payload, `dsa listen` creates a kebab-case folder (e.g. `a-two-sum/`), scaffolds `solution.py` / `solution.cpp` / `Main.java`, writes 1-indexed `input1.txt` / `expected1.txt`, `input2.txt` / `expected2.txt`, …, and keeps listening until you press `Ctrl+C`.

You can then test all samples in one command (compiling C++/Java only once) or test a single sample explicitly with `dsa run`:

```bash
dsa run a-two-sum/solution.py --all
dsa run a-two-sum/solution.py --in a-two-sum/input1.txt --expected a-two-sum/expected1.txt
```

### Shell Completions (`dsa completion`)

Generate tab-completion scripts for all subcommands, categories, snippet actions, `completion` shells, and template IDs (for `dsa get`, `dsa diff`, `dsa info`, and `dsa open`) from `registry.json`:

=== "bash"

    ```bash
    # Enable for the current session (add to ~/.bashrc to persist)
    eval "$(dsa completion bash)"
    ```

=== "zsh"

    ```zsh
    # Enable for the current session (add to ~/.zshrc to persist)
    autoload -Uz compinit
    compinit
    eval "$(dsa completion zsh)"
    ```

=== "fish"

    ```fish
    # Enable for the current session (add to ~/.config/fish/config.fish to persist)
    dsa completion fish | source
    ```

Unsupported or missing shells print an error message to `stderr` and exit with status `1`. Both the Python and Node.js CLIs emit identical completion scripts.

---

## 4. VS Code / Cursor / Windsurf Snippets

Running `dsa setup` writes isolated sidecar files into your editor's `User/snippets/` folder:

- `dsa-cheatsheet-python.code-snippets`
- `dsa-cheatsheet-cpp.code-snippets`
- `dsa-cheatsheet-java.code-snippets`

**Why sidecar files?** Your personal `python.json`, `cpp.json`, or custom `.code-snippets` files are **never modified or overwritten**.

### Useful Setup Options

- `dsa setup --lang py` — install only Python snippets (`py`, `cpp`, `java`, or `all`).
- `dsa setup --prefix-only` — install only `dsa-*` triggers (`dsa-sl`, `dsa-bit`, `dsa-dsu`, …) if you want zero overlap with your own short abbreviations.
- `dsa setup --dir ./my-snippets` — write snippet files to a custom directory (e.g., workspace `.vscode/`).
- `dsa snippets uninstall` — cleanly delete all installed `dsa-cheatsheet-*.code-snippets` files.

See the complete searchable trigger table in the [VS Code Snippets Reference](snippets-reference.md).

---

## 5. Beginner & First-Year Pitfalls Solved Out of the Box

1. **Python has no built-in `std::multiset` / `OrderedSet` on Codeforces:**
   Type `sl` + `Tab` (or `dsa get sorted-list --lang py`) to insert a pure-Python sqrt-bucketed `SortedList` with $O(\sqrt{N})$ insert/delete/k-th/bisect — zero third-party packages required.
2. **Python `dict` anti-hash hack & slow I/O TLEs:**
   `dsa new --lang py` and the `cpq` snippet come with fast `sys.stdin.buffer` I/O and a randomized XOR `hash_key` wrapper.
3. **C++ `unordered_map` hacks, `int` overflows, and forgotten compiler flags:**
   `dsa new --lang cpp` includes `CustomHash` (splitmix64), `int64_t` conventions, and `dsa run` compiles with `-std=c++20 -O2 -Wall -Wextra -DLOCAL` automatically.
4. **Java `Scanner` TLEs:**
   `dsa new --lang java` scaffolds a `FastScanner` + `PrintWriter` template instead of slow `java.util.Scanner`.
5. **Large coordinate values up to $\pm 10^{18}$ in BIT / Segment Tree:**
   Type `compress` + `Tab` (or `dsa get coord-compress`) to map arbitrary values into dense `0..U-1` indices in $O(N \log N)$.
