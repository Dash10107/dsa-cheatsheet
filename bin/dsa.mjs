#!/usr/bin/env node
/**
 * Zero-dependency Node.js CLI for `dsa-templates` (`npx dsa-templates <cmd>` / `dsa <cmd>`).
 * 100% command parity with the Python CLI (`dsa_cli`), sharing `registry.json`, `snippets/`,
 * and verified templates directly as a single source of truth.
 */

import fs from "node:fs";
import http from "node:http";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import readline from "node:readline/promises";
import { unifiedDiff } from "./unified-diff.mjs";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT = path.resolve(__dirname, "..");

const PKG = JSON.parse(fs.readFileSync(path.join(ROOT, "package.json"), "utf8"));
const REGISTRY = JSON.parse(fs.readFileSync(path.join(ROOT, "registry.json"), "utf8"));
const DOCS_BASE_URL = "https://dash10107.github.io/dsa-cheatsheet";
const TOPIC_DIRS = ["algorithms", "data-structures", "utils"];
const PROBLEM_LINK_RE =
  /\[([^\]]+)\]\((https?:\/\/(?:www\.)?(?:leetcode\.com\/problems\/|codeforces\.com\/problemset\/problem\/|cses\.fi\/problemset\/task\/|atcoder\.jp\/contests\/[^)\s]+\/tasks\/|spoj\.com\/problems\/|judge\.yosupo\.jp\/problem\/)[^)\s]*)\)/g;
const PLATFORM_LABELS = [
  ["leetcode.com", "LeetCode"],
  ["codeforces.com", "Codeforces"],
  ["cses.fi", "CSES"],
  ["atcoder.jp", "AtCoder"],
  ["spoj.com", "SPOJ"],
  ["judge.yosupo.jp", "Library Checker"],
];
const SUPPORTED_SHELLS = ["bash", "zsh", "fish"];
const SUBCOMMANDS = [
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
];
const CATEGORIES = ["starter", "data-structure", "algorithm", "math"];
const SNIPPET_ACTIONS = ["install", "uninstall", "path"];

const LANG_ALIASES = {
  py: "py",
  python: "py",
  cpp: "cpp",
  "c++": "cpp",
  cc: "cpp",
  java: "java",
};

const SNIPPET_FILES = {
  py: "dsa-cheatsheet-python.code-snippets",
  cpp: "dsa-cheatsheet-cpp.code-snippets",
  java: "dsa-cheatsheet-java.code-snippets",
};

const EDITOR_APPS = {
  vscode: ["Code", "Code"],
  insiders: ["Code - Insiders", "Code - Insiders"],
  cursor: ["Cursor", "Cursor"],
  windsurf: ["Windsurf", "Windsurf"],
};

const BEGINNER_PY_STARTER = `import sys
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
`;

function beginnerJavaStarter(className) {
  return `import java.io.*;
import java.util.*;

public class ${className} {
    static class FastScanner {
        private final InputStream in;
        private final byte[] buffer = new byte[1 << 16];
        private int ptr = 0, len = 0;

        FastScanner(InputStream in) { this.in = in; }

        private int readByte() throws IOException {
            if (ptr >= len) {
                len = in.read(buffer);
                ptr = 0;
                if (len <= 0) return -1;
            }
            return buffer[ptr++];
        }

        int nextInt() throws IOException {
            int c, sign = 1, val = 0;
            do { c = readByte(); } while (c <= ' ' && c != -1);
            if (c == '-') { sign = -1; c = readByte(); }
            while (c > ' ') { val = val * 10 + (c - '0'); c = readByte(); }
            return val * sign;
        }
    }

    public static void main(String[] args) throws Exception {
        FastScanner fs = new FastScanner(System.in);
        StringBuilder out = new StringBuilder();
        int t = fs.nextInt();
        while (t-- > 0) {
            int n = fs.nextInt();
            long sum = 0;
            for (int i = 0; i < n; i++) sum += fs.nextInt();
            out.append(sum).append('\\n');
        }
        System.out.print(out);
    }
}
`;
}

const CHEAT_CARD = `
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

Next step: run \`npx dsa-templates new round-1 A B C D --lang py\` and \`npx dsa-templates run round-1/A.py\`!
`;

const DEFAULT_LISTEN_PORT = 10043;
const LISTEN_STARTER_FILENAMES = {
  py: "solution.py",
  cpp: "solution.cpp",
  java: "Main.java",
};

function getStarterContent(lang, { fastPy = false, className = "Main" } = {}) {
  const norm = normalizeLang(lang);
  if (norm === "py") {
    return fastPy
      ? fs.readFileSync(path.join(ROOT, "cp-kit/templates/starter_fast_io.py"), "utf8")
      : BEGINNER_PY_STARTER;
  }
  if (norm === "cpp") {
    return fs.readFileSync(path.join(ROOT, "cp-kit/templates/starter_cpp20.cpp"), "utf8");
  }
  return beginnerJavaStarter(className);
}

function normalizeLang(raw) {
  const key = String(raw || "py").trim().toLowerCase();
  if (!(key in LANG_ALIASES)) {
    throw new Error(`Unsupported language '${raw}'. Choose from: py, cpp, java.`);
  }
  return LANG_ALIASES[key];
}

function normalizeOutput(text) {
  return String(text || "")
    .trim()
    .split(/\r?\n/)
    .map((l) => l.trimEnd())
    .join("\n");
}

const DECIMAL_RE = /^([+-]?(?:\d+(?:\.\d*)?|\.\d+))(?:[eE]([+-]?\d+))?$/;

// Match Python str.split(), including its four extra ASCII separators (but not BOM).
const TOKEN_RE = /[^\p{White_Space}\u001c-\u001f]+/gu;

function decimalRatio(token) {
  // Bound exact arithmetic even when an exponent offsets a very long mantissa.
  if (token.length > 1024) return null;
  const match = DECIMAL_RE.exec(token);
  if (!match) return null;
  const [, mantissa, exponent = "0"] = match;
  // Only use Number to bound the exponent before expanding powers of ten.
  const approximate = Number(token);
  if (!Number.isFinite(approximate)) return null;
  if (approximate === 0) return /[1-9]/.test(mantissa) ? null : { num: 0n, den: 1n };

  const [whole, fraction = ""] = mantissa.split(".");
  const num = BigInt(whole + fraction);
  const places = fraction.length - Number(exponent);
  if (places < 0) return { num: num * 10n ** BigInt(-places), den: 1n };
  return { num, den: 10n ** BigInt(places) };
}

function absBigInt(value) {
  return value < 0n ? -value : value;
}

function outputsMatch(actual, expected, eps) {
  if (eps === undefined) return normalizeOutput(actual) === normalizeOutput(expected);

  const actualTokens = actual.match(TOKEN_RE) || [];
  const expectedTokens = expected.match(TOKEN_RE) || [];
  if (actualTokens.length !== expectedTokens.length) return false;
  return actualTokens.every((left, i) => {
    const right = expectedTokens[i];
    if (left === right) return true;
    if ([left, right].some((token) => token.length > 1024 && DECIMAL_RE.test(token))) {
      throw new RangeError("decimal token exceeds the 1024-character comparison limit");
    }
    const a = decimalRatio(left);
    const b = decimalRatio(right);
    if (!a || !b) return false;

    // Put both values over a common denominator and test both limits without division.
    const x = a.num * b.den;
    const y = b.num * a.den;
    const error = absBigInt(x - y) * eps.den;
    const ax = absBigInt(x);
    const ay = absBigInt(y);
    const scale = ax > ay ? ax : ay;
    return error <= eps.num * a.den * b.den && error <= eps.num * scale;
  });
}

const PYPY_MISSING_HINT =
  "[pypy] pypy3 not found on PATH; running with CPython instead (timings will be slower).\n" +
  "Install PyPy 3 from https://pypy.org/download.html " +
  "(or: `brew install pypy3`, `sudo apt install pypy3`, `conda install -c conda-forge pypy`).\n" +
  "Run `dsa doctor` to check your setup.";

function whichExe(bin) {
  const cmd = process.platform === "win32" ? "where" : "which";
  const res = spawnSync(cmd, [bin], { encoding: "utf8" });
  return res.status === 0 ? res.stdout.trim().split(/\r?\n/)[0] : null;
}

function editorUserDir(editor) {
  const [macName, otherName] = EDITOR_APPS[editor];
  const home = os.homedir();
  if (process.platform === "darwin") {
    return path.join(home, "Library", "Application Support", macName, "User");
  }
  if (process.platform === "win32") {
    const appdata = process.env.APPDATA || path.join(home, "AppData", "Roaming");
    return path.join(appdata, otherName, "User");
  }
  const xdg = process.env.XDG_CONFIG_HOME || path.join(home, ".config");
  return path.join(xdg, otherName, "User");
}

function detectEditors() {
  const found = [];
  for (const ed of ["vscode", "cursor", "windsurf", "insiders"]) {
    const userDir = editorUserDir(ed);
    if (fs.existsSync(userDir) || fs.existsSync(path.dirname(userDir))) {
      found.push([ed, path.join(userDir, "snippets")]);
    }
  }
  return found;
}

function resolveTargets(editor = "auto", customDir = null) {
  if (customDir) return [["custom", path.resolve(customDir)]];
  if (editor === "local") return [["local (.vscode)", path.join(process.cwd(), ".vscode")]];
  if (editor === "auto") {
    const detected = detectEditors();
    return detected.length ? detected : [["local (.vscode)", path.join(process.cwd(), ".vscode")]];
  }
  if (!(editor in EDITOR_APPS)) {
    throw new Error(`Unknown editor '${editor}'. Choose from: auto, local, vscode, cursor, windsurf, insiders.`);
  }
  return [[editor, path.join(editorUserDir(editor), "snippets")]];
}

function stripSmokeMain(code, lang) {
  let text = code.replace(/\r\n/g, "\n").trim();
  if (lang === "py") {
    let idx = text.indexOf('\nif __name__ == "__main__":');
    if (idx === -1) idx = text.indexOf("\nif __name__ == '__main__':");
    if (idx !== -1) text = text.slice(0, idx).trimEnd();
  } else if (lang === "cpp") {
    const m = text.match(/\nint\s+main\s*\([^)]*\)\s*\{/);
    if (m && m.index !== undefined) text = text.slice(0, m.index).trimEnd();
  } else if (lang === "java") {
    text = text.replace(/\n    \/\/ BEGIN TEMPLATE SMOKE TESTS[\s\S]*?\n    \/\/ END TEMPLATE SMOKE TESTS/, "").trimEnd();
  }
  return text + "\n";
}

function getClipboardCandidates() {
  if (process.platform === "darwin") return [["pbcopy"]];
  if (process.platform === "win32") return [["clip"]];
  return [
    ["wl-copy"],
    ["xclip", "-selection", "clipboard"],
    ["xsel", "--clipboard", "--input"],
  ];
}

function clipboardMissingMessage() {
  if (process.platform === "darwin") {
    return "No working clipboard utility found (tried: pbcopy). Ensure pbcopy is available, or omit --copy / use -o <file>.";
  }
  if (process.platform === "win32") {
    return "No working clipboard utility found (tried: clip). Ensure clip.exe is available, or omit --copy / use -o <file>.";
  }
  return "No working clipboard utility found (tried: wl-copy, xclip, xsel). Install one (e.g., wl-clipboard, xclip, or xsel), or omit --copy / use -o <file>.";
}

function copyToClipboard(text) {
  for (const [bin, ...args] of getClipboardCandidates()) {
    const input = process.platform === "win32" ? Buffer.from(text, "utf16le") : text;
    const res = spawnSync(bin, args, { input, encoding: "utf8" });
    if (!res.error && res.status === 0) return true;
  }
  return false;
}

function serializeTemplateEntry(item) {
  return {
    id: item.id,
    name: item.name,
    category: item.category,
    prefix: item.prefix,
    languages: Object.keys(item.files || {}).sort(),
  };
}

function formatTable(items) {
  if (!items.length) return "No matching templates found. Try `dsa list` to see everything.";
  const lines = [
    `${"ID".padEnd(16)} ${"PREFIX".padEnd(14)} ${"SHORT".padEnd(10)} ${"LANGS".padEnd(13)} DESCRIPTION`,
    "-".repeat(92),
  ];
  for (const item of items) {
    const langs = Object.keys(item.files).sort().join(",");
    const shortP = item.short_prefix || "-";
    const desc = item.description.length > 52 ? item.description.slice(0, 49) + "..." : item.description;
    lines.push(
      `${item.id.padEnd(16)} ${item.prefix.padEnd(14)} ${shortP.padEnd(10)} ${langs.padEnd(13)} ${desc}`
    );
  }
  return lines.join("\n");
}

function parseFlags(argv, extraBoolFlags = null) {
  const positional = [];
  const flags = {};
  
  const boolFlags = new Set(["copy", "full", "fast", "stress", "force", "prefix-only", "pypy", "non-interactive", "no-snippets", "no-practice", "json", "print", "help", "version"]);
  if (extraBoolFlags) {
    for (const f of extraBoolFlags) boolFlags.add(f);
  }

  for (let i = 0; i < argv.length; i++) {
    const tok = argv[i];
    if (tok.startsWith("--")) {
      const eq = tok.indexOf("=");
      if (eq !== -1) {
        flags[tok.slice(2, eq)] = tok.slice(eq + 1);
      } else {
        const key = tok.slice(2);
        if (boolFlags.has(key)) {
          flags[key] = true;
        } else if (i + 1 < argv.length) {
          flags[key] = argv[++i];
        } else {
          flags[key] = true;
        }
      }
    } else if (tok.startsWith("-") && tok.length === 2) {
      const map = { l: "lang", c: "copy", o: "output", f: "force", e: "expected", h: "help", V: "version" };
      const key = map[tok[1]] || tok[1];
      if (boolFlags.has(key)) {
        flags[key] = true;
      } else if (i + 1 < argv.length) {
        flags[key] = argv[++i];
      } else if (key === "lang") {
        flags.lang = true;
      }
    } else {
      positional.push(tok);
    }
  }
  return { positional, flags };
}

function printHelp() {
  console.log(`dsa-templates v${PKG.version} — Beginner-friendly DSA & CP CLI + VS Code Snippets

Usage:
  dsa init [--non-interactive] [--lang py|cpp|java] [--editor ...] [--dir PATH]
  dsa setup [--editor auto|vscode|cursor|windsurf|local] [--lang all|py|cpp|java] [--prefix-only]
  dsa new <folder> [A B C D ...] [--lang py|cpp|java] [--fast] [--stress] [--expected] [--force]
  dsa listen [--lang py|cpp|java] [--port 10043] [--dir PATH] [--fast] [--force]
  dsa run <file> [--in input.txt] [--expected expected.txt] [--all] [--pypy] [--timeout 5] [--eps <tol>]
  dsa list [starter|data-structure|algorithm|math] [--json]
  dsa search <keyword...> [--json]
  dsa stats [--json]
  dsa get <name> [--lang py|cpp|java] [--copy] [-o FILE] [--full]
  dsa diff <name> <file> [--lang py|cpp|java]
  dsa info <template>
  dsa open <id-or-prefix> [--print]
  dsa random [topic] [--seed <int>]
  dsa snippets <install|uninstall|path> [--editor ...] [--dir PATH]
  dsa stress --gen CMD --sol CMD --brute CMD [--runs 200]
  dsa doctor
  dsa completion <bash|zsh|fish>

Quick start for beginners:
  dsa init                           Interactive 60-second beginner setup wizard
  dsa setup                          Install VS Code / Cursor / Windsurf snippets
  dsa new round-1 A B C D --lang py  Scaffold contest files + input.txt
  dsa run round-1/A.py               Compile (if C++/Java), run with input.txt, time in ms
  dsa get bit --lang cpp --copy      Copy clean Fenwick Tree straight to clipboard
`);
}

function cmdStats(flags) {
  const templates = REGISTRY.templates;
  const count = (fn) => templates.filter(fn).length;
  const stats = {
    total: templates.length,
    categories: Object.fromEntries(CATEGORIES.map((c) => [c, count((t) => t.category === c)])),
    languages: Object.fromEntries(["py", "cpp", "java"].map((l) => [l, count((t) => l in t.files)])),
  };
  if (flags.json) {
    console.log(JSON.stringify(stats, null, 2));
    return 0;
  }
  console.log(`Total templates: ${stats.total}`);
  for (const [title, key] of [["By category", "categories"], ["By language", "languages"]]) {
    console.log(`\n${title}:`);
    for (const [name, n] of Object.entries(stats[key])) {
      console.log(`  ${name.padEnd(16)} ${n}`);
    }
  }
  return 0;
}

function cmdSetup(flags) {
  const langs = !flags.lang || flags.lang === "all" ? ["py", "cpp", "java"] : [normalizeLang(flags.lang)];
  const targets = resolveTargets(flags.editor || "auto", flags.dir || null);
  const srcDir = path.join(ROOT, "snippets");
  const installed = [];

  for (const [label, destDir] of targets) {
    fs.mkdirSync(destDir, { recursive: true });
    for (const lang of langs) {
      const fname = SNIPPET_FILES[lang];
      const src = path.join(srcDir, fname);
      if (!fs.existsSync(src)) continue;
      const dst = path.join(destDir, fname);
      if (flags["prefix-only"]) {
        const raw = JSON.parse(fs.readFileSync(src, "utf8"));
        const filtered = {};
        for (const [k, v] of Object.entries(raw)) {
          const prefs = Array.isArray(v.prefix) ? v.prefix : [v.prefix];
          const dsaOnly = prefs.filter((p) => p.startsWith("dsa-"));
          filtered[k] = { ...v, prefix: dsaOnly.length ? dsaOnly : prefs.slice(0, 1) };
        }
        fs.writeFileSync(dst, JSON.stringify(filtered, null, 2) + "\n", "utf8");
      } else {
        fs.copyFileSync(src, dst);
      }
      installed.push([label, dst]);
    }
  }

  console.log("Installed VS Code / Editor snippets:");
  for (const [label, p] of installed) console.log(`  [ok] (${label}) ${p}`);
  console.log(CHEAT_CARD.trimEnd());
  return 0;
}

function findTemplate(query) {
  const q = query.trim().toLowerCase();
  const exact = REGISTRY.templates.find(
    (t) =>
      t.id.toLowerCase() === q ||
      t.prefix.toLowerCase() === q ||
      (t.short_prefix || "").toLowerCase() === q
  );
  if (exact) return exact;

  const partial = REGISTRY.templates.filter(
    (t) =>
      t.id.toLowerCase().includes(q) ||
      t.prefix.toLowerCase().includes(q) ||
      (t.short_prefix || "").toLowerCase().includes(q)
  );
  return partial.length === 1 ? partial[0] : null;
}

function searchTemplates(query) {
  const q = String(query || "").trim().toLowerCase();
  return REGISTRY.templates.filter((t) =>
    [t.id, t.name, t.prefix, t.short_prefix || "", t.description, ...(t.tags || [])]
      .join(" ")
      .toLowerCase()
      .includes(q)
  );
}

function resolveTemplateOrError(query) {
  const item = findTemplate(query);
  if (item) return item;
  const suggestions = searchTemplates(query);
  console.error(`Template '${query}' not found.`);
  if (suggestions.length) {
    console.error(`Did you mean: ${suggestions.slice(0, 5).map((s) => s.id).join(", ")}`);
  }
  return null;
}

function getReadmeRelPath(item) {
  if (typeof item.readme === "string" && item.readme.trim()) {
    return item.readme.trim();
  }
  const files = Object.values(item.files || {});
  if (files.length) {
    const parent = path.posix.dirname(files[0]);
    const grandParent = path.posix.dirname(parent);
    for (const candidate of [`${parent}/README.md`, `${grandParent}/README.md`]) {
      const normalized = candidate.replace(/^\.\//, "");
      if (fs.existsSync(path.join(ROOT, normalized))) {
        return normalized;
      }
    }
  }
  return "README.md";
}

function getReadmeLink(item) {
  const repo = String(REGISTRY.repository || "").replace(/\/+$/, "");
  const rel = getReadmeRelPath(item);
  if (/^https?:\/\//.test(rel)) return rel;
  return repo ? `${repo}/blob/main/${rel.replace(/^\/+/, "")}` : rel;
}

function getDocsUrl(item) {
  const rel = getReadmeRelPath(item);
  if (/^https?:\/\//.test(rel)) return rel;
  let clean = rel.replace(/^\/+/, "");
  if (clean === "README.md") return `${DOCS_BASE_URL}/`;
  if (clean.endsWith("/README.md")) {
    clean = clean.slice(0, -"/README.md".length);
  } else if (clean.endsWith(".md")) {
    clean = clean.slice(0, -3);
  }
  clean = clean.replace(/^\/+|\/+$/g, "");
  return clean ? `${DOCS_BASE_URL}/${clean}/` : `${DOCS_BASE_URL}/`;
}

function openInBrowser(url) {
  if (process.platform === "win32") {
    const res = spawnSync("cmd", ["/c", "start", "", url], { stdio: "ignore", shell: false });
    return !res.error && res.status === 0;
  }
  const opener = process.platform === "darwin" ? "open" : "xdg-open";
  const res = spawnSync(opener, [url], { stdio: "ignore", shell: false });
  return !res.error && res.status === 0;
}

function readTemplateCode(item, lang, full = false) {
  if (!item.files[lang]) {
    throw new Error(
      `Template '${item.id}' does not have a '${lang}' version yet (available: ${Object.keys(item.files).join(", ")}).`
    );
  }
  const raw = fs.readFileSync(path.join(ROOT, item.files[lang]), "utf8");
  return full || item.category === "starter" ? raw : stripSmokeMain(raw, lang);
}

function cmdGet(positional, flags) {
  const query = positional[0];
  if (!query) {
    console.error("Usage: dsa get <name> [--lang py|cpp|java] [--copy] [-o file]");
    return 1;
  }
  const item = resolveTemplateOrError(query);
  if (!item) return 1;
  const lang = normalizeLang(flags.lang || "py");
  const code = readTemplateCode(item, lang, flags.full);

  if (flags.output) {
    const outPath = path.resolve(flags.output);
    fs.mkdirSync(path.dirname(outPath), { recursive: true });
    fs.writeFileSync(outPath, code, "utf8");
    console.log(`Wrote ${item.id} (${lang}) -> ${outPath}`);
    return 0;
  }
  if (flags.copy) {
    if (copyToClipboard(code)) {
      console.log(`Copied ${item.id} (${lang}) to clipboard!`);
      return 0;
    }
    console.error(clipboardMissingMessage());
    return 1;
  }
  process.stdout.write(code);
  return 0;
}

async function cmdDiff(positional, flags) {
  if (positional.length !== 2 || flags.lang === true) {
    console.error("Usage: dsa diff <name> <file> [--lang py|cpp|java]");
    return 2;
  }
  const [name, file] = positional;
  const item = resolveTemplateOrError(name);
  if (!item) return 2;
  const extensions = { ".py": "py", ".cpp": "cpp", ".java": "java" };
  const language = flags.lang || extensions[path.extname(file).toLowerCase()];
  if (!language) {
    console.error("Cannot infer language. Pass --lang py, cpp, or java.");
    return 2;
  }
  const lang = normalizeLang(language);
  const template = readTemplateCode(item, lang);
  const local = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(fs.readFileSync(file));
  const diff = unifiedDiff(template, local, item.files[lang], file);
  if (!diff) return 0;
  await new Promise((resolve) => process.stdout.write(diff, resolve));
  return 1;
}

function cmdInfo(positional) {
  const query = positional[0];
  if (!query) {
    console.error("Usage: dsa info <template>");
    return 1;
  }
  const item = resolveTemplateOrError(query);
  if (!item) return 1;

  const langs = Object.keys(item.files || {}).sort().join(", ");
  const prefixStr = item.short_prefix ? `${item.prefix} (short: ${item.short_prefix})` : item.prefix;
  const readmeLink = getReadmeLink(item);

  console.log(`ID:         ${item.id}`);
  console.log(`Name:       ${item.name}`);
  console.log(`Category:   ${item.category}`);
  console.log(`Languages:  ${langs}`);
  console.log(`Prefix:     ${prefixStr}`);
  console.log(`README:     ${readmeLink}`);
  return 0;
}

function cmdOpen(positional, flags) {
  const query = positional[0];
  if (!query) {
    console.error("Usage: dsa open <id-or-prefix> [--print]");
    return 1;
  }
  const item = resolveTemplateOrError(query);
  if (!item) return 1;

  const url = getDocsUrl(item);
  console.log(url);
  if (flags.print) return 0;

  if (!openInBrowser(url)) {
    console.error("Could not open a browser automatically; open the URL above manually.");
    return 1;
  }
  return 0;
}

function detectPlatform(url) {
  const lower = url.toLowerCase();
  for (const [domain, label] of PLATFORM_LABELS) {
    if (lower.includes(domain)) return label;
  }
  return "Practice";
}

function parseProblemsFromMarkdown(text, topic, readme) {
  const problems = [];
  const seenUrls = new Set();
  PROBLEM_LINK_RE.lastIndex = 0;
  let match;
  while ((match = PROBLEM_LINK_RE.exec(text)) !== null) {
    const title = match[1].trim();
    const url = match[2].trim();
    if (!title || seenUrls.has(url)) continue;
    seenUrls.add(url);
    problems.push({
      topic,
      title,
      platform: detectPlatform(url),
      url,
      readme,
    });
  }
  return problems;
}

function collectTopicReadmes(dir, baseRoot, out) {
  if (!fs.existsSync(dir)) return;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      collectTopicReadmes(full, baseRoot, out);
    } else if (entry.isFile() && entry.name === "README.md") {
      const rel = path.relative(baseRoot, full).split(path.sep).join("/");
      out.push([rel, full]);
    }
  }
}

function collectProblems(baseRoot = ROOT) {
  const readmes = [];
  for (const top of TOPIC_DIRS) {
    const topDir = path.join(baseRoot, top);
    if (!fs.existsSync(topDir) || !fs.statSync(topDir).isDirectory()) continue;
    collectTopicReadmes(topDir, baseRoot, readmes);
  }
  readmes.sort((a, b) => (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0));

  const problems = [];
  for (const [rel, fullPath] of readmes) {
    const topic = path.posix.basename(path.posix.dirname(rel));
    const text = fs.readFileSync(fullPath, "utf8");
    problems.push(...parseProblemsFromMarkdown(text, topic, rel));
  }
  return problems;
}

function filterProblemsByTopic(problems, topic) {
  const q = String(topic || "").trim().toLowerCase();
  const exact = problems.filter((p) => p.topic.toLowerCase() === q);
  if (exact.length) return exact;

  const byDir = problems.filter((p) => p.readme.toLowerCase().startsWith(`${q}/`));
  if (byDir.length) return byDir;

  const item = findTemplate(q);
  if (item) {
    const readmeRel = getReadmeRelPath(item).toLowerCase();
    const byTemplate = problems.filter((p) => p.readme.toLowerCase() === readmeRel);
    if (byTemplate.length) return byTemplate;
  }

  const topicSet = new Set(
    problems.filter((p) => p.topic.toLowerCase().includes(q)).map((p) => p.topic)
  );
  if (topicSet.size === 1) {
    const [target] = topicSet;
    return problems.filter((p) => p.topic === target);
  }
  return [];
}

function mulberry32Index(seed, count) {
  let t = seed >>> 0;
  t = (t + 0x6d2b79f5) >>> 0;
  let x = Math.imul(t ^ (t >>> 15), t | 1) >>> 0;
  x = (x ^ (x + Math.imul(x ^ (x >>> 7), x | 61))) >>> 0;
  const val = (x ^ (x >>> 14)) >>> 0;
  return val % count;
}

function parseSeedValue(rawSeed) {
  if (typeof rawSeed === "boolean") return null;
  const stripped = String(rawSeed).trim();
  if (!stripped || !/^[+-]?\d+$/.test(stripped)) return null;
  const num = BigInt(stripped);
  return Number(num & 0xffffffffn);
}

function cmdRandom(positional, flags) {
  let seed = null;
  if (flags.seed !== undefined) {
    seed = parseSeedValue(flags.seed);
    if (seed === null) {
      console.error(`Invalid --seed value '${flags.seed}'. Must be an integer.`);
      return 1;
    }
  }

  const problems = collectProblems();
  if (!problems.length) {
    console.error("No curated practice problems found.");
    return 1;
  }

  const topic = positional[0];
  let matches = problems;
  if (topic) {
    matches = filterProblemsByTopic(problems, topic);
    if (!matches.length) {
      const available = [...new Set(problems.map((p) => p.topic))].sort().join(", ");
      console.error(`No curated problems found for topic '${topic}'.`);
      if (available) console.error(`Available topics: ${available}`);
      return 1;
    }
  }

  const idx = seed !== null ? mulberry32Index(seed, matches.length) : Math.floor(Math.random() * matches.length);
  const picked = matches[idx];
  console.log(`Topic:      ${picked.topic}`);
  console.log(`Problem:    ${picked.title}`);
  console.log(`Platform:   ${picked.platform}`);
  console.log(`URL:        ${picked.url}`);
  console.log(`README:     ${picked.readme}`);
  return 0;
}

function cmdNew(positional, flags) {
  const folder = positional[0];
  if (!folder) {
    console.error("Usage: dsa new <folder> [A B C D] [--lang py|cpp|java]");
    return 1;
  }
  const lang = normalizeLang(flags.lang || "py");
  const probs = positional.length > 1 ? positional.slice(1) : ["A", "B", "C", "D"];
  const dir = path.resolve(folder);
  fs.mkdirSync(dir, { recursive: true });

  const ext = { py: ".py", cpp: ".cpp", java: ".java" }[lang];
  const starter = lang === "java" ? "" : getStarterContent(lang, { fastPy: Boolean(flags.fast) });

  const created = [];
  for (const prob of probs) {
    const target = path.join(dir, `${prob}${ext}`);
    if (fs.existsSync(target) && !flags.force) continue;
    const content = lang === "java" ? getStarterContent(lang, { className: prob }) : starter;
    fs.writeFileSync(target, content, "utf8");
    created.push(path.relative(process.cwd(), target));
  }
  const inp = path.join(dir, "input.txt");
  if (!fs.existsSync(inp) || flags.force) {
    fs.writeFileSync(inp, "1\n3\n1 2 3\n", "utf8");
    created.push(path.relative(process.cwd(), inp));
  }
  if (flags.expected) {
    const exp = path.join(dir, "expected.txt");
    if (!fs.existsSync(exp) || flags.force) {
      fs.writeFileSync(exp, "6\n", "utf8");
      created.push(path.relative(process.cwd(), exp));
    }
  }
  if (flags.stress) {
    const dst = path.join(dir, "stress_test.py");
    if (!fs.existsSync(dst) || flags.force) {
      fs.copyFileSync(path.join(ROOT, "cp-kit/debugging/stress_test.py"), dst);
      created.push(path.relative(process.cwd(), dst));
    }
  }
  if (!created.length) {
    console.log(`No new files created in ${folder} (use --force to overwrite existing files).`);
    return 0;
  }
  console.log(`Scaffolded contest workspace in ${folder}/:`);
  for (const p of created) console.log(`  + ${p}`);
  return 0;
}

const SAMPLE_INPUT_RE = /^input(\d+)\.txt$/;

function discoverSamples(solutionDir) {
  const numbered = [];
  for (const entry of fs.readdirSync(solutionDir, { withFileTypes: true })) {
    if (!entry.isFile()) continue;
    const match = SAMPLE_INPUT_RE.exec(entry.name);
    if (!match) continue;
    const numStr = match[1];
    const inFile = path.join(solutionDir, entry.name);
    const expCandidate = path.join(solutionDir, `expected${numStr}.txt`);
    const expFile = fs.existsSync(expCandidate) && fs.statSync(expCandidate).isFile() ? expCandidate : null;
    numbered.push([Number(numStr), entry.name, inFile, expFile]);
  }

  if (numbered.length) {
    numbered.sort((a, b) => a[0] - b[0] || (a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : 0));
    return numbered.map((item) => [item[2], item[3]]);
  }

  const autoIn = path.join(solutionDir, "input.txt");
  const autoExp = path.join(solutionDir, "expected.txt");
  const inFile = fs.existsSync(autoIn) && fs.statSync(autoIn).isFile() ? autoIn : null;
  const expFile = fs.existsSync(autoExp) && fs.statSync(autoExp).isFile() ? autoExp : null;
  return [[inFile, expFile]];
}

function executeSample(bin, runArgs, fileName, inFile, expFile, options) {
  const { timeoutSec, timeoutMs, eps, includeSrcInErrors } = options;
  const stdinData = inFile && fs.existsSync(inFile) ? fs.readFileSync(inFile, "utf8") : undefined;
  const srcNote = inFile ? ` < ${path.basename(inFile)}` : "";
  const errSrc = includeSrcInErrors ? srcNote : "";

  const t0 = performance.now();
  const res = spawnSync(bin, runArgs, { input: stdinData, encoding: "utf8", timeout: timeoutMs });
  const ms = (performance.now() - t0).toFixed(1);

  if (res.error?.code === "ETIMEDOUT") {
    console.error(`[TLE] ${fileName}${errSrc} exceeded ${timeoutSec.toFixed(1)}s timeout.`);
    return 124;
  }
  if (res.stderr) process.stderr.write(res.stderr);
  if (res.stdout) {
    process.stdout.write(res.stdout);
    if (!res.stdout.endsWith("\n")) process.stdout.write("\n");
  }
  if (res.status !== 0) {
    console.error(`[RUNTIME ERROR] ${fileName}${errSrc} exited with code ${res.status} (${ms} ms)`);
    return res.status || 1;
  }
  if (expFile && fs.existsSync(expFile)) {
    const expected = fs.readFileSync(expFile, "utf8");
    let matches;
    try {
      matches = outputsMatch(res.stdout, expected, eps);
    } catch (error) {
      if (!(error instanceof RangeError)) throw error;
      console.error(`[ERROR] ${fileName}${srcNote}: ${error.message}`);
      return 1;
    }
    if (matches) {
      console.error(`[PASS] ${fileName}${srcNote} matched ${path.basename(expFile)} (${ms} ms)`);
      return 0;
    }
    console.error(`[FAIL] ${fileName}${srcNote} differed from ${path.basename(expFile)} (${ms} ms)`);
    console.error(`--- expected ---\n${expected.trim()}`);
    console.error(`--- actual ---\n${String(res.stdout || "").trim()}`);
    return 1;
  }
  console.error(`[OK] ${fileName}${srcNote} finished in ${ms} ms`);
  return 0;
}

function cmdRun(positional, flags) {
  const target = positional[0];
  if (!target) {
    console.error("Usage: dsa run <file> [--in input.txt] [--expected expected.txt] [--eps <tol>]");
    return 1;
  }
  const filePath = path.resolve(target);
  if (!fs.existsSync(filePath)) {
    console.error(`File not found: ${target}`);
    return 1;
  }
  const ext = path.extname(filePath).toLowerCase();
  const dir = path.dirname(filePath);
  const runAll = Boolean(flags.all);
  let samples;
  if (runAll) {
    samples = discoverSamples(dir);
  } else {
    const autoIn = path.join(dir, "input.txt");
    const autoExp = path.join(dir, "expected.txt");
    const inFile = flags.in ? path.resolve(flags.in) : fs.existsSync(autoIn) ? autoIn : null;
    const expFile = flags.expected ? path.resolve(flags.expected) : fs.existsSync(autoExp) ? autoExp : null;
    samples = [[inFile, expFile]];
  }
  const rawTimeout = flags.timeout === undefined ? 5.0 : flags.timeout;
  const timeoutSec = Number(rawTimeout);
  if (rawTimeout === true || rawTimeout === "" || !Number.isFinite(timeoutSec) || timeoutSec <= 0) {
    console.error(`Invalid --timeout value '${flags.timeout}'. Must be a positive number of seconds.`);
    return 1;
  }
  const timeoutMs = Math.max(1, Math.round(timeoutSec * 1000));
  const eps = flags.eps === undefined ? undefined : decimalRatio(flags.eps);
  if (eps !== undefined && (!eps || eps.num < 0n)) {
    console.error(`Invalid --eps value '${flags.eps}'. Use a non-negative decimal within the floating-point range.`);
    return 1;
  }
  const options = { timeoutSec, timeoutMs, eps, includeSrcInErrors: runAll };

  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "dsa_run_"));
  try {
    let bin, runArgs;
    if (ext === ".py") {
      bin = flags.pypy ? whichExe("pypy3") : null;
      if (!bin) {
        if (flags.pypy) console.error(PYPY_MISSING_HINT);
        bin = whichExe("python3") ? "python3" : "python";
      }
      runArgs = [filePath];
    } else if ([".cpp", ".cc", ".cxx"].includes(ext)) {
      const compiler = whichExe("g++") || whichExe("clang++");
      if (!compiler) {
        console.error("C++ compiler (g++/clang++) not found. Run `dsa doctor`.");
        return 1;
      }
      const outBin = path.join(tmpDir, process.platform === "win32" ? "sol.exe" : "sol");
      const comp = spawnSync(
        compiler,
        ["-std=c++20", "-O2", "-Wall", "-Wextra", "-DLOCAL", filePath, "-o", outBin],
        { encoding: "utf8" }
      );
      if (comp.status !== 0) {
        console.error(`[COMPILE ERROR] ${path.basename(filePath)}:\n${comp.stderr}`);
        return comp.status || 1;
      }
      if (comp.stderr?.trim()) console.error(`[warnings]\n${comp.stderr.trim()}`);
      bin = outBin;
      runArgs = [];
    } else if (ext === ".java") {
      const comp = spawnSync("javac", ["-d", tmpDir, filePath], { encoding: "utf8" });
      if (comp.status !== 0) {
        console.error(`[COMPILE ERROR] ${path.basename(filePath)}:\n${comp.stderr}`);
        return comp.status || 1;
      }
      bin = "java";
      runArgs = ["-cp", tmpDir, path.basename(filePath, ext)];
    } else {
      console.error(`Unsupported file extension '${ext}'. Use .py, .cpp, or .java.`);
      return 1;
    }

    const fileName = path.basename(filePath);
    if (!runAll) {
      const [inFile, expFile] = samples[0];
      return executeSample(bin, runArgs, fileName, inFile, expFile, options);
    }

    let passed = 0;
    let failed = 0;
    for (const [inFile, expFile] of samples) {
      const rc = executeSample(bin, runArgs, fileName, inFile, expFile, options);
      if (rc === 0) passed++;
      else failed++;
    }
    const total = samples.length;
    if (failed === 0) {
      console.error(`[SUMMARY] ${passed}/${total} passed`);
      return 0;
    }
    console.error(`[SUMMARY] ${passed}/${total} passed, ${failed} failed`);
    return 1;
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

function cmdStress(flags) {
  if (!flags.gen || !flags.sol || !flags.brute) {
    console.error("Usage: dsa stress --gen CMD --sol CMD --brute CMD [--runs 200]");
    return 1;
  }
  const py = whichExe("python3") || whichExe("python");
  if (!py) {
    console.error("python3 is required to run the bundled stress_test.py harness.");
    return 1;
  }
  const script = path.join(ROOT, "cp-kit/debugging/stress_test.py");
  const args = [
    script,
    "--gen",
    flags.gen,
    "--sol",
    flags.sol,
    "--brute",
    flags.brute,
    "--runs",
    String(flags.runs || 200),
    "--timeout",
    String(flags.timeout || 5.0),
    "--save",
    String(flags.save || "failing_case.txt"),
  ];
  const res = spawnSync(py, args, { stdio: "inherit" });
  return res.status ?? 1;
}

function sanitizeProblemName(name) {
  const slug = String(name || "")
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
  return slug || "problem";
}

function safeChildPath(parentDir, filename) {
  const resolvedParent = path.resolve(parentDir);
  const child = path.resolve(resolvedParent, filename);
  if (!child.startsWith(resolvedParent + path.sep)) {
    throw new Error(`Invalid file path: ${filename}`);
  }
  return child;
}

function scaffoldProblem(payload, baseDir, { lang = "py", fastPy = false, force = false } = {}) {
  const norm = normalizeLang(lang);
  const name = String(payload.name || "problem");
  const slug = sanitizeProblemName(name);
  const resolvedBaseDir = path.resolve(baseDir);
  const problemDir = path.resolve(resolvedBaseDir, slug);
  if (!problemDir.startsWith(resolvedBaseDir + path.sep)) {
    throw new Error("Invalid problem directory path");
  }
  fs.mkdirSync(problemDir, { recursive: true });

  const starterPath = safeChildPath(problemDir, LISTEN_STARTER_FILENAMES[norm]);
  if (!fs.existsSync(starterPath) || force) {
    const content = getStarterContent(norm, { fastPy, className: "Main" });
    fs.writeFileSync(starterPath, content, "utf8");
  }

  let testCount = 0;
  if (Array.isArray(payload.tests)) {
    payload.tests.forEach((tc, i) => {
      if (!tc || typeof tc !== "object" || Array.isArray(tc)) return;
      testCount++;
      const idx = i + 1;
      const inPath = safeChildPath(problemDir, `input${idx}.txt`);
      const expPath = safeChildPath(problemDir, `expected${idx}.txt`);
      if (!fs.existsSync(inPath) || force) {
        fs.writeFileSync(inPath, String(tc.input ?? ""), "utf8");
      }
      if (!fs.existsSync(expPath) || force) {
        fs.writeFileSync(expPath, String(tc.output ?? ""), "utf8");
      }
    });
  }

  return { problemDir, testCount };
}

function sendJson(res, status, body) {
  const raw = Buffer.from(JSON.stringify(body), "utf8");
  res.writeHead(status, {
    "Content-Type": "application/json",
    "Content-Length": raw.length,
  });
  res.end(raw);
}

async function cmdListen(flags) {
  const lang = normalizeLang(flags.lang || "py");
  const port = flags.port !== undefined ? Number(flags.port) : DEFAULT_LISTEN_PORT;
  if (!Number.isInteger(port) || port < 0 || port > 65535) {
    console.error(`Invalid port '${flags.port}'. Must be an integer between 0 and 65535.`);
    return 1;
  }
  const baseDir = path.resolve(flags.dir || ".");
  const fastPy = Boolean(flags.fast);
  const force = Boolean(flags.force);

  const server = http.createServer((req, res) => {
    if (req.method !== "POST") {
      sendJson(res, 405, { error: "Method not allowed; send POST" });
      return;
    }
    const chunks = [];
    req.on("data", (chunk) => chunks.push(chunk));
    req.on("end", () => {
      let payload;
      try {
        payload = JSON.parse(Buffer.concat(chunks).toString("utf8"));
      } catch {
        sendJson(res, 400, { error: "Invalid JSON payload" });
        return;
      }
      if (!payload || typeof payload !== "object" || Array.isArray(payload)) {
        sendJson(res, 400, { error: "JSON payload must be an object" });
        return;
      }
      let result;
      try {
        result = scaffoldProblem(payload, baseDir, { lang, fastPy, force });
      } catch (err) {
        sendJson(res, 400, { error: err.message || String(err) });
        return;
      }
      const { problemDir, testCount } = result;
      const name = payload.name || path.basename(problemDir);
      console.log(`[listen] ${name} -> ${problemDir} (${testCount} test(s))`);
      sendJson(res, 200, { status: "ok" });
    });
  });

  return await new Promise((resolve, reject) => {
    let settled = false;
    const shutdown = () => {
      if (settled) return;
      settled = true;
      process.off("SIGINT", shutdown);
      process.off("SIGTERM", shutdown);
      server.close(() => {
        console.log("\nListener stopped.");
        resolve(0);
      });
    };

    server.on("error", (err) => {
      if (settled) return;
      settled = true;
      process.off("SIGINT", shutdown);
      process.off("SIGTERM", shutdown);
      reject(err);
    });

    process.on("SIGINT", shutdown);
    process.on("SIGTERM", shutdown);

    server.listen(port, "127.0.0.1", () => {
      const addr = server.address();
      const boundPort = typeof addr === "object" && addr ? addr.port : port;
      console.log(
        `Listening for Competitive Companion on http://127.0.0.1:${boundPort} (lang=${lang}, dir=${baseDir})...`
      );
    });
  });
}

function generateCompletion(shell, templateIds) {
  const cmds = SUBCOMMANDS.join(" ");
  const quotePosix = (value) => `'${value.replace(/'/g, "'\\''")}'`;
  const quoteFish = (value) => `'${value.replace(/\\/g, "\\\\").replace(/'/g, "\\'")}'`;
  const templates = templateIds.map(quotePosix).join(" ");
  const fishTemplates = templateIds.map(quoteFish).join(" ");
  const categories = CATEGORIES.join(" ");
  const snipActions = SNIPPET_ACTIONS.join(" ");
  const shells = SUPPORTED_SHELLS.join(" ");

  if (shell === "bash") {
    return (
      "# bash completion for dsa (dsa-templates)\n" +
      "_dsa_completion() {\n" +
      '    local cur="${COMP_WORDS[COMP_CWORD]}"\n' +
      `    local commands="${cmds}"\n` +
      `    local -a templates=(${templates})\n` +
      "    local i positional_count=0\n" +
      "\n" +
      "    if [[ ${COMP_CWORD} -eq 1 ]]; then\n" +
      '        COMPREPLY=( $(compgen -W "${commands}" -- "${cur}") )\n' +
      "        return 0\n" +
      "    fi\n" +
      "\n" +
      '    case "${COMP_WORDS[1]}" in\n' +
      "        get|diff|info|open)\n" +
      "            for ((i = 2; i < COMP_CWORD; i++)); do\n" +
      '                case "${COMP_WORDS[i]}" in\n' +
      "                    --lang|-l)\n" +
      "                        if (( i + 1 == COMP_CWORD )); then\n" +
      "                            positional_count=1\n" +
      "                            break\n" +
      "                        fi\n" +
      "                        ((i += 1))\n" +
      "                        ;;\n" +
      "                    --*) ;;\n" +
      "                    *) ((positional_count += 1)) ;;\n" +
      "                esac\n" +
      "            done\n" +
      "            if [[ ${positional_count} -eq 0 ]]; then\n" +
      "                COMPREPLY=()\n" +
      "                local template\n" +
      '                for template in "${templates[@]}"; do\n' +
      '                    [[ "${template}" == "${cur}"* ]] && COMPREPLY+=("${template}")\n' +
      "                done\n" +
      "            fi\n" +
      "            ;;\n" +
      "        list)\n" +
      "            if [[ ${COMP_CWORD} -eq 2 ]]; then\n" +
      `                COMPREPLY=( $(compgen -W "${categories}" -- "\${cur}") )\n` +
      "            fi\n" +
      "            ;;\n" +
      "        snippets)\n" +
      "            if [[ ${COMP_CWORD} -eq 2 ]]; then\n" +
      `                COMPREPLY=( $(compgen -W "${snipActions}" -- "\${cur}") )\n` +
      "            fi\n" +
      "            ;;\n" +
      "        completion)\n" +
      "            if [[ ${COMP_CWORD} -eq 2 ]]; then\n" +
      `                COMPREPLY=( $(compgen -W "${shells}" -- "\${cur}") )\n` +
      "            fi\n" +
      "            ;;\n" +
      "    esac\n" +
      "}\n" +
      "complete -o default -F _dsa_completion dsa\n"
    );
  }

  if (shell === "zsh") {
    return (
      "#compdef dsa\n" +
      "# zsh completion for dsa (dsa-templates)\n" +
      "_dsa() {\n" +
      "    local -a commands templates categories snippet_actions shells\n" +
      "    local i positional_count=0\n" +
      "    commands=(\n" +
      `        ${cmds}\n` +
      "    )\n" +
      "    templates=(\n" +
      `        ${templates}\n` +
      "    )\n" +
      `    categories=(${categories})\n` +
      `    snippet_actions=(${snipActions})\n` +
      `    shells=(${shells})\n` +
      "\n" +
      "    if (( CURRENT == 2 )); then\n" +
      '        compadd -- "${commands[@]}"\n' +
      "        return\n" +
      "    fi\n" +
      "\n" +
      '    case "${words[2]}" in\n' +
      "        get|diff|info|open)\n" +
      "            for (( i=3; i<CURRENT; i++ )); do\n" +
      '                case "${words[i]}" in\n' +
      "                    --lang|-l)\n" +
      "                        if (( i + 1 == CURRENT )); then\n" +
      "                            return\n" +
      "                        fi\n" +
      "                        (( i += 1 ))\n" +
      "                        ;;\n" +
      "                    --*) ;;\n" +
      "                    *) (( positional_count += 1 )) ;;\n" +
      "                esac\n" +
      "            done\n" +
      "            if (( positional_count == 0 )); then\n" +
      '                compadd -- "${templates[@]}"\n' +
      '            elif [[ "${words[2]}" == diff ]] && (( positional_count == 1 )); then\n' +
      "                _files\n" +
      "            fi\n" +
      "            ;;\n" +
      "        list)\n" +
      '            (( CURRENT == 3 )) && compadd -- "${categories[@]}"\n' +
      "            ;;\n" +
      "        snippets)\n" +
      '            (( CURRENT == 3 )) && compadd -- "${snippet_actions[@]}"\n' +
      "            ;;\n" +
      "        completion)\n" +
      '            (( CURRENT == 3 )) && compadd -- "${shells[@]}"\n' +
      "            ;;\n" +
      "    esac\n" +
      "}\n" +
      "compdef _dsa dsa\n"
    );
  }

  return (
    "# fish completion for dsa (dsa-templates)\n" +
    `set -l __dsa_commands ${cmds}\n` +
    `set -l __dsa_templates ${fishTemplates}\n` +
    "\n" +
    "function __dsa_diff_needs_template\n" +
    "    set -l args (commandline -opc)\n" +
    '    test "$args[2]" = diff; or return 1\n' +
    "    set -e args[1..2]\n" +
    "    argparse l/lang= -- $args 2>/dev/null; or return 1\n" +
    "    test (count $argv) -eq 0\n" +
    "end\n" +
    "\n" +
    'complete -c dsa -f -n "not __fish_seen_subcommand_from $__dsa_commands" -a "$__dsa_commands"\n' +
    'complete -c dsa -f -n "__fish_seen_subcommand_from get info open" -a "$__dsa_templates"\n' +
    'complete -c dsa -f -n __dsa_diff_needs_template -a "$__dsa_templates"\n' +
    `complete -c dsa -f -n "__fish_seen_subcommand_from list" -a "${categories}"\n` +
    `complete -c dsa -f -n "__fish_seen_subcommand_from snippets" -a "${snipActions}"\n` +
    `complete -c dsa -f -n "__fish_seen_subcommand_from completion" -a "${shells}"\n`
  );
}

function cmdCompletion(positional) {
  const rawShell = positional[0];
  if (!rawShell) {
    console.error("Usage: dsa completion <bash|zsh|fish>");
    return 1;
  }
  const shell = rawShell.trim().toLowerCase();
  if (!SUPPORTED_SHELLS.includes(shell)) {
    console.error(`Unsupported shell '${rawShell}'. Choose from: ${SUPPORTED_SHELLS.join(", ")}.`);
    return 1;
  }
  const templateIds = (REGISTRY.templates || []).map((t) => t.id).sort();
  process.stdout.write(generateCompletion(shell, templateIds));
  return 0;
}

function cmdDoctor() {
  console.log(`dsa-templates v${PKG.version} (Node ${process.version}) environment check\n`);
  for (const exe of ["python3", "pypy3", "g++", "javac", "node"]) {
    const found = whichExe(exe);
    const status = found ? `OK (${found})` : "not found";
    console.log(`  ${exe.padEnd(10)} ${status}`);
  }
  console.log("\nDetected editors & installed snippet packs:");
  const detected = detectEditors();
  if (!detected.length) {
    console.log("  None detected globally. Run `npx dsa-templates setup --editor local` for `.vscode/`.");
  } else {
    for (const [label, dir] of detected) {
      const present = Object.entries(SNIPPET_FILES)
        .filter(([, fn]) => fs.existsSync(path.join(dir, fn)))
        .map(([lang]) => lang);
      console.log(`  ${label.padEnd(10)} ${dir} [${present.length ? present.join(", ") : "not installed yet"}]`);
    }
  }
  return 0;
}

function createLinePrompter() {
  if (process.stdin.isTTY) {
    const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
    return {
      async ask(question) {
        return await rl.question(question);
      },
      close() {
        rl.close();
      },
    };
  }
  const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
  const it = rl[Symbol.asyncIterator]();
  return {
    async ask(question) {
      process.stdout.write(question);
      const { value, done } = await it.next();
      return done ? "" : value;
    },
    close() {
      rl.close();
    },
  };
}

async function cmdInit(flags) {
  const folder = flags.folder || "practice-1";
  let lang;
  let installSnips;
  let createPractice;

  let defaultLang;
  try {
    defaultLang = normalizeLang(flags.lang || "py");
  } catch (err) {
    console.error(err.message);
    return 1;
  }

  if (flags["non-interactive"]) {
    lang = defaultLang;
    installSnips = !flags["no-snippets"];
    createPractice = !flags["no-practice"];
  } else {
    console.log("Welcome to dsa-templates! Let's get you set up in 3 quick steps.\n");
    const prompter = createLinePrompter();
    try {
      while (true) {
        const rawLang = (
          await prompter.ask(`1/3 Preferred language (py / cpp / java) [${defaultLang}]: `)
        ).trim();
        if (!rawLang) {
          lang = defaultLang;
          break;
        }
        try {
          lang = normalizeLang(rawLang);
          break;
        } catch (err) {
          console.log(`${err.message} Please try again.`);
        }
      }

      while (true) {
        const rawSnip = (
          await prompter.ask("2/3 Install VS Code / Cursor / Windsurf snippets now? [Y/n]: ")
        )
          .trim()
          .toLowerCase();
        if (!rawSnip || rawSnip === "y" || rawSnip === "yes") {
          installSnips = true;
          break;
        }
        if (rawSnip === "n" || rawSnip === "no") {
          installSnips = false;
          break;
        }
        console.log("Please enter 'y' or 'n'.");
      }

      while (true) {
        const rawPrac = (
          await prompter.ask(`3/3 Create sample ${folder}/ folder and run a first test? [Y/n]: `)
        )
          .trim()
          .toLowerCase();
        if (!rawPrac || rawPrac === "y" || rawPrac === "yes") {
          createPractice = true;
          break;
        }
        if (rawPrac === "n" || rawPrac === "no") {
          createPractice = false;
          break;
        }
        console.log("Please enter 'y' or 'n'.");
      }
    } finally {
      prompter.close();
    }
    console.log("");
  }

  if (installSnips) {
    const setupRc = cmdSetup({
      lang: "all",
      editor: flags.editor || "auto",
      dir: flags.dir || null,
      "prefix-only": false,
    });
    if (setupRc !== 0) return setupRc;
    console.log("");
  }

  if (createPractice) {
    const dir = path.resolve(folder);
    fs.mkdirSync(dir, { recursive: true });
    const ext = { py: ".py", cpp: ".cpp", java: ".java" }[lang];
    const starter =
      lang === "py"
        ? BEGINNER_PY_STARTER
        : lang === "cpp"
          ? fs.readFileSync(path.join(ROOT, "cp-kit/templates/starter_cpp20.cpp"), "utf8")
          : beginnerJavaStarter("A");

    const created = [];
    const targetFile = path.join(dir, `A${ext}`);
    if (!fs.existsSync(targetFile) || flags.force) {
      fs.writeFileSync(targetFile, starter, "utf8");
      created.push(path.relative(process.cwd(), targetFile));
    }
    const inpFile = path.join(dir, "input.txt");
    if (!fs.existsSync(inpFile) || flags.force) {
      fs.writeFileSync(inpFile, "1\n3\n1 2 3\n", "utf8");
      created.push(path.relative(process.cwd(), inpFile));
    }
    const expFile = path.join(dir, "expected.txt");
    if (!fs.existsSync(expFile) || flags.force) {
      fs.writeFileSync(expFile, "6\n", "utf8");
      created.push(path.relative(process.cwd(), expFile));
    }

    console.log(`Scaffolded sample workspace in ${folder}/:`);
    for (const p of created) console.log(`  + ${p}`);

    const relTarget = path.join(folder, `A${ext}`);
    if (lang === "cpp" && !(whichExe("g++") || whichExe("clang++"))) {
      console.log(
        `Note: C++ compiler (g++/clang++) not found locally — install one and run \`dsa run ${relTarget}\` (check with \`dsa doctor\`).`
      );
      return 0;
    }
    if (lang === "java" && !whichExe("javac")) {
      console.log(
        `Note: Java compiler (javac) not found locally — install JDK 17+ and run \`dsa run ${relTarget}\` (check with \`dsa doctor\`).`
      );
      return 0;
    }

    console.log(`\nRunning your first test (\`dsa run ${relTarget}\`)...`);
    return cmdRun([relTarget], {});
  }

  if (!installSnips) {
    console.log("Setup complete! Run `dsa --help` anytime to explore commands.");
  }
  return 0;
}

async function main() {
  const args = process.argv.slice(2);
  if (!args.length || args[0] === "-h" || args[0] === "--help") {
    printHelp();
    return 0;
  }
  if (args[0] === "-V" || args[0] === "--version") {
    console.log(`dsa-templates ${PKG.version}`);
    return 0;
  }

  const cmd = args[0];
  const extraBoolFlags = cmd === "new" ? ["expected"] : cmd === "run" ? ["all"] : null;
  const { positional, flags } = parseFlags(args.slice(1), extraBoolFlags);
  if (flags.help) {
    printHelp();
    return 0;
  }

  try {
    if (cmd === "init") return await cmdInit(flags);
    if (cmd === "setup") return cmdSetup(flags);
    if (cmd === "list") {
      const cat = positional[0]?.toLowerCase();
      const items = cat ? REGISTRY.templates.filter((t) => t.category === cat) : REGISTRY.templates;
      if (flags.json) {
        console.log(JSON.stringify(items.map(serializeTemplateEntry), null, 2));
        return 0;
      }
      console.log(formatTable(items));
      return 0;
    }
    if (cmd === "stats") return cmdStats(flags);

    if (cmd === "search") {
      const items = searchTemplates(positional.join(" "));
      if (flags.json) {
        console.log(JSON.stringify(items.map(serializeTemplateEntry), null, 2));
        return 0;
      }
      console.log(formatTable(items));
      return 0;
    }
    if (cmd === "get") return cmdGet(positional, flags);
    if (cmd === "diff") return await cmdDiff(positional, flags);
    if (cmd === "info") return cmdInfo(positional);
    if (cmd === "open") return cmdOpen(positional, flags);
    if (cmd === "random") return cmdRandom(positional, flags);
    if (cmd === "new") return cmdNew(positional, flags);
    if (cmd === "listen") return await cmdListen(flags);
    if (cmd === "run") return cmdRun(positional, flags);
    if (cmd === "stress") return cmdStress(flags);
    if (cmd === "snippets") {
      const action = positional[0];
      if (action === "install") return cmdSetup(flags);
      if (action === "uninstall") {
        const targets = resolveTargets(flags.editor || "auto", flags.dir || null);
        let removed = 0;
        for (const [, dir] of targets) {
          for (const fn of Object.values(SNIPPET_FILES)) {
            const p = path.join(dir, fn);
            if (fs.existsSync(p)) {
              fs.unlinkSync(p);
              console.log(`  [removed] ${p}`);
              removed++;
            }
          }
        }
        if (!removed) console.log("No dsa-cheatsheet snippet files found to remove.");
        return 0;
      }
      if (action === "path") {
        for (const [label, dir] of detectEditors()) console.log(`  ${label.padEnd(10)} -> ${dir}`);
        return 0;
      }
      console.error("Usage: dsa snippets <install|uninstall|path>");
      return 1;
    }
    if (cmd === "doctor") return cmdDoctor();
    if (cmd === "completion") return cmdCompletion(positional);
    console.error(`Unknown command '${cmd}'. Run \`dsa --help\` for usage.`);
    return 1;
  } catch (err) {
    console.error(err.message || String(err));
    return cmd === "diff" ? 2 : 1;
  }
}

process.exit(await main());
