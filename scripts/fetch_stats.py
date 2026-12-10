#!/usr/bin/env python3
"""
Fetch live download, install, and traffic stats for `dsa-templates` across:
  - PyPI (pypistats.org)
  - npm (api.npmjs.org)
  - Visual Studio Marketplace (marketplace.visualstudio.com gallery API)
  - GitHub repository stats (and 14-day views/clones when `gh` is authenticated)

Zero external dependencies (Python standard library only).

Usage:
    python3 scripts/fetch_stats.py             # Pretty terminal report
    python3 scripts/fetch_stats.py --markdown  # GitHub-flavored Markdown summary
    python3 scripts/fetch_stats.py --json      # Machine-readable JSON
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

PYPI_PKG = "dsa-templates"
NPM_PKG = "dsa-templates"
VSCODE_EXT = "dash10107.dsa-templates"
GH_REPO = "Dash10107/dsa-cheatsheet"
LAUNCH_DATE = "2026-12-07"
USER_AGENT = "dsa-cheatsheet-stats/1.0 (+https://github.com/Dash10107/dsa-cheatsheet)"


def _http_json(
    url: str,
    *,
    method: str = "GET",
    body: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout: float = 12.0,
) -> tuple[int, Any]:
    req_headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    data = json.dumps(body).encode("utf-8") if body is not None else None
    if data is not None:
        req_headers.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, None
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return 0, None


def fetch_pypi() -> dict[str, Any]:
    meta_status, meta = _http_json(f"https://pypi.org/pypi/{PYPI_PKG}/json")
    version = meta["info"]["version"] if meta_status == 200 and meta else None

    recent_status, recent = _http_json(f"https://pypistats.org/api/packages/{PYPI_PKG}/recent")
    overall_status, overall = _http_json(
        f"https://pypistats.org/api/packages/{PYPI_PKG}/overall?mirrors=false"
    )

    out: dict[str, Any] = {
        "package": PYPI_PKG,
        "version": version,
        "last_day": None,
        "last_week": None,
        "last_month": None,
        "total_no_mirrors": None,
        "status": "ok",
    }
    if recent_status == 200 and isinstance(recent, dict) and "data" in recent:
        data = recent["data"]
        out["last_day"] = data.get("last_day")
        out["last_week"] = data.get("last_week")
        out["last_month"] = data.get("last_month")
    elif recent_status == 404:
        out["status"] = "indexing (updates ~24h after first publish)"
    else:
        out["status"] = f"unavailable (HTTP {recent_status})"

    if overall_status == 200 and isinstance(overall, dict) and "data" in overall:
        out["total_no_mirrors"] = sum(
            int(row.get("downloads", 0))
            for row in overall["data"]
            if row.get("category") == "without_mirrors"
        )
    return out


def fetch_npm() -> dict[str, Any]:
    meta_status, meta = _http_json(f"https://registry.npmjs.org/{NPM_PKG}/latest")
    version = meta.get("version") if meta_status == 200 and isinstance(meta, dict) else None

    today = dt.date.today().isoformat()
    day_s, day_d = _http_json(f"https://api.npmjs.org/downloads/point/last-day/{NPM_PKG}")
    week_s, week_d = _http_json(f"https://api.npmjs.org/downloads/point/last-week/{NPM_PKG}")
    month_s, month_d = _http_json(f"https://api.npmjs.org/downloads/point/last-month/{NPM_PKG}")
    total_s, total_d = _http_json(
        f"https://api.npmjs.org/downloads/point/{LAUNCH_DATE}:{today}/{NPM_PKG}"
    )

    out: dict[str, Any] = {
        "package": NPM_PKG,
        "version": version,
        "last_day": day_d.get("downloads") if day_s == 200 and isinstance(day_d, dict) else None,
        "last_week": week_d.get("downloads") if week_s == 200 and isinstance(week_d, dict) else None,
        "last_month": (
            month_d.get("downloads") if month_s == 200 and isinstance(month_d, dict) else None
        ),
        "total_since_launch": (
            total_d.get("downloads") if total_s == 200 and isinstance(total_d, dict) else None
        ),
        "status": "ok",
    }
    if month_s == 404:
        out["status"] = "indexing (updates ~24h after first publish)"
    elif month_s != 200:
        out["status"] = f"unavailable (HTTP {month_s})"
    return out


def fetch_vscode() -> dict[str, Any]:
    status, data = _http_json(
        "https://marketplace.visualstudio.com/_apis/public/gallery/extensionquery",
        method="POST",
        headers={"Accept": "application/json;api-version=3.0-preview.1"},
        body={
            "filters": [{"criteria": [{"filterType": 7, "value": VSCODE_EXT}]}],
            "flags": 914,
        },
    )
    out: dict[str, Any] = {
        "extension": VSCODE_EXT,
        "version": None,
        "installs": 0,
        "downloads": 0,
        "updates": 0,
        "rating": None,
        "rating_count": 0,
        "status": "ok",
    }
    if status != 200 or not isinstance(data, dict):
        out["status"] = f"unavailable (HTTP {status})"
        return out

    results = data.get("results") or []
    extensions = results[0].get("extensions", []) if results else []
    if not extensions:
        out["status"] = "not found / still indexing"
        return out

    ext = extensions[0]
    versions = ext.get("versions") or []
    if versions:
        out["version"] = versions[0].get("version")

    stats = {s["statisticName"]: s["value"] for s in ext.get("statistics") or []}
    out["installs"] = int(stats.get("install", 0))
    out["downloads"] = int(stats.get("downloadCount", 0))
    out["updates"] = int(stats.get("updateCount", 0))
    out["rating_count"] = int(stats.get("ratingcount", 0))
    if "weightedRating" in stats and out["rating_count"] > 0:
        out["rating"] = round(float(stats["weightedRating"]), 2)
    return out


def fetch_openvsx() -> dict[str, Any]:
    namespace, name = VSCODE_EXT.split(".", 1)
    status, data = _http_json(f"https://open-vsx.org/api/{namespace}/{name}")
    out: dict[str, Any] = {
        "extension": VSCODE_EXT,
        "version": None,
        "downloads": 0,
        "status": "ok",
    }
    if status == 404:
        out["status"] = "not published yet"
        return out
    if status != 200 or not isinstance(data, dict):
        out["status"] = f"unavailable (HTTP {status})"
        return out
    out["version"] = data.get("version")
    out["downloads"] = int(data.get("downloadCount", 0))
    return out


def fetch_github() -> dict[str, Any]:
    headers: dict[str, str] = {}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    status, data = _http_json(f"https://api.github.com/repos/{GH_REPO}", headers=headers)
    out: dict[str, Any] = {
        "repo": GH_REPO,
        "stars": None,
        "forks": None,
        "open_issues": None,
        "views_14d": None,
        "unique_visitors_14d": None,
        "clones_14d": None,
        "unique_cloners_14d": None,
        "status": "ok" if status == 200 else f"unavailable (HTTP {status})",
    }
    if status == 200 and isinstance(data, dict):
        out["stars"] = data.get("stargazers_count")
        out["forks"] = data.get("forks_count")
        out["open_issues"] = data.get("open_issues_count")

    # Traffic endpoints require push access; automatically read them when local `gh` is logged in.
    if shutil.which("gh"):
        for endpoint, count_key, uniq_key in (
            ("traffic/views", "views_14d", "unique_visitors_14d"),
            ("traffic/clones", "clones_14d", "unique_cloners_14d"),
        ):
            proc = subprocess.run(
                ["gh", "api", f"repos/{GH_REPO}/{endpoint}"],
                capture_output=True,
                text=True,
                check=False,
            )
            if proc.returncode == 0:
                try:
                    t = json.loads(proc.stdout)
                    out[count_key] = t.get("count")
                    out[uniq_key] = t.get("uniques")
                except json.JSONDecodeError:
                    pass
    return out


def _fmt(val: Any) -> str:
    if val is None:
        return "—"
    if isinstance(val, int):
        return f"{val:,}"
    return str(val)


def render_markdown(stats: dict[str, Any]) -> str:
    p = stats["pypi"]
    n = stats["npm"]
    v = stats["vscode"]
    o = stats["openvsx"]
    g = stats["github"]
    lines = [
        f"# `dsa-templates` & `dsa-cheatsheet` Stats ({stats['fetched_at_utc']})",
        "",
        "## Package Downloads & Extension Installs",
        "",
        "| Platform | Latest | Last Day | Last Week | Last Month | Total / Installs | Status |",
        "| :--- | :---: | ---: | ---: | ---: | ---: | :--- |",
        (
            f"| [PyPI](https://pypi.org/project/{PYPI_PKG}/) | `{_fmt(p['version'])}` | "
            f"{_fmt(p['last_day'])} | {_fmt(p['last_week'])} | {_fmt(p['last_month'])} | "
            f"{_fmt(p['total_no_mirrors'])} | {p['status']} |"
        ),
        (
            f"| [npm](https://www.npmjs.com/package/{NPM_PKG}) | `{_fmt(n['version'])}` | "
            f"{_fmt(n['last_day'])} | {_fmt(n['last_week'])} | {_fmt(n['last_month'])} | "
            f"{_fmt(n['total_since_launch'])} | {n['status']} |"
        ),
        (
            f"| [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName={VSCODE_EXT}) | "
            f"`{_fmt(v['version'])}` | — | — | — | {_fmt(v['installs'])} installs · "
            f"{_fmt(v['downloads'])} downloads ({_fmt(v['updates'])} updates) | {v['status']} |"
        ),
        (
            f"| [Open VSX](https://open-vsx.org/extension/{VSCODE_EXT.replace('.', '/')}) | "
            f"`{_fmt(o['version'])}` | — | — | — | {_fmt(o['downloads'])} downloads | {o['status']} |"
        ),
        "",
        "## GitHub Repository",
        "",
        f"- **Stars:** {_fmt(g['stars'])} · **Forks:** {_fmt(g['forks'])} · **Open Issues & PRs:** {_fmt(g['open_issues'])}",
    ]
    if g["views_14d"] is not None or g["clones_14d"] is not None:
        lines.append(
            f"- **14-Day Traffic:** {_fmt(g['views_14d'])} views ({_fmt(g['unique_visitors_14d'])} unique) · "
            f"{_fmt(g['clones_14d'])} clones ({_fmt(g['unique_cloners_14d'])} unique)"
        )
    lines.extend(
        [
            "",
            "## Live External Dashboards",
            "",
            f"- **PyPI:** [pepy.tech](https://pepy.tech/projects/{PYPI_PKG}) · [pypistats.org](https://pypistats.org/packages/{PYPI_PKG})",
            f"- **npm:** [npm-stat.com](https://npm-stat.com/charts.html?package={NPM_PKG}) · [npmjs.com](https://www.npmjs.com/package/{NPM_PKG})",
            f"- **VS Code Marketplace:** [Publisher Hub](https://marketplace.visualstudio.com/manage/publishers/dash10107/extensions/{PYPI_PKG}/hub)",
            f"- **GitHub Traffic:** [Insights → Traffic](https://github.com/{GH_REPO}/graphs/traffic)",
            "- **Docs Search Traffic:** [Google Search Console](https://search.google.com/search-console)",
        ]
    )
    return "\n".join(lines) + "\n"


def render_text(stats: dict[str, Any]) -> str:
    p = stats["pypi"]
    n = stats["npm"]
    v = stats["vscode"]
    o = stats["openvsx"]
    g = stats["github"]
    lines = [
        f"=== dsa-templates / dsa-cheatsheet stats ({stats['fetched_at_utc']}) ===",
        "",
        f"PyPI ({PYPI_PKG} v{_fmt(p['version'])}) [{p['status']}]:",
        f"  day: {_fmt(p['last_day'])} | week: {_fmt(p['last_week'])} | month: {_fmt(p['last_month'])} | total (no mirrors): {_fmt(p['total_no_mirrors'])}",
        f"npm ({NPM_PKG} v{_fmt(n['version'])}) [{n['status']}]:",
        f"  day: {_fmt(n['last_day'])} | week: {_fmt(n['last_week'])} | month: {_fmt(n['last_month'])} | total (since {LAUNCH_DATE}): {_fmt(n['total_since_launch'])}",
        f"VS Code Marketplace ({VSCODE_EXT} v{_fmt(v['version'])}) [{v['status']}]:",
        f"  installs: {_fmt(v['installs'])} | downloads: {_fmt(v['downloads'])} | updates: {_fmt(v['updates'])} | rating: {_fmt(v['rating'])} ({_fmt(v['rating_count'])} ratings)",
        f"Open VSX ({VSCODE_EXT} v{_fmt(o['version'])}) [{o['status']}]:",
        f"  downloads: {_fmt(o['downloads'])}",
        f"GitHub ({GH_REPO}):",
        f"  stars: {_fmt(g['stars'])} | forks: {_fmt(g['forks'])} | open issues/PRs: {_fmt(g['open_issues'])}",
    ]
    if g["views_14d"] is not None or g["clones_14d"] is not None:
        lines.append(
            f"  14d views: {_fmt(g['views_14d'])} ({_fmt(g['unique_visitors_14d'])} unique) | "
            f"14d clones: {_fmt(g['clones_14d'])} ({_fmt(g['unique_cloners_14d'])} unique)"
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch PyPI, npm, VS Code Marketplace, and GitHub stats.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--markdown", action="store_true", help="Output GitHub-flavored Markdown.")
    group.add_argument("--json", action="store_true", help="Output raw JSON.")
    parser.add_argument(
        "--summary-file",
        type=Path,
        help="Also append the Markdown report to this file (e.g. $GITHUB_STEP_SUMMARY).",
    )
    args = parser.parse_args()

    stats = {
        "fetched_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "pypi": fetch_pypi(),
        "npm": fetch_npm(),
        "vscode": fetch_vscode(),
        "openvsx": fetch_openvsx(),
        "github": fetch_github(),
    }

    if args.summary_file:
        with args.summary_file.open("a", encoding="utf-8") as fh:
            fh.write(render_markdown(stats))

    if args.json:
        print(json.dumps(stats, indent=2))
    elif args.markdown:
        print(render_markdown(stats), end="")
    else:
        print(render_text(stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
