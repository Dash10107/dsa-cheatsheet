"""Competitive Companion HTTP listener (`dsa listen --lang py|cpp|java`)."""

from __future__ import annotations

import json
import re
import signal
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any

from dsa_cli.catalog import normalize_lang
from dsa_cli.scaffold import get_starter_content

DEFAULT_PORT = 10043
STARTER_FILENAMES = {
    "py": "solution.py",
    "cpp": "solution.cpp",
    "java": "Main.java",
}


def sanitize_problem_name(name: str) -> str:
    """Convert a Competitive Companion problem name into a clean kebab-case folder slug."""
    slug = re.sub(r"[^a-z0-9]+", "-", str(name).strip().lower()).strip("-")
    return slug or "problem"


def _safe_child_path(parent: Path, filename: str) -> Path:
    resolved_parent = parent.resolve()
    child = (resolved_parent / filename).resolve()
    if not child.is_relative_to(resolved_parent) or child == resolved_parent:
        raise ValueError(f"Invalid path: {filename}")
    return child


def scaffold_problem(
    payload: dict[str, Any],
    base_dir: Path,
    lang: str = "py",
    fast_py: bool = False,
    force: bool = False,
) -> tuple[Path, int]:
    """Create a problem directory with starter template and 1-indexed input/expected files."""
    norm = normalize_lang(lang)
    name = str(payload.get("name") or "problem")
    slug = sanitize_problem_name(name)
    resolved_base = Path(base_dir).resolve()
    problem_dir = (resolved_base / slug).resolve()
    if not problem_dir.is_relative_to(resolved_base) or problem_dir == resolved_base:
        raise ValueError("Invalid problem directory path")
    problem_dir.mkdir(parents=True, exist_ok=True)

    starter_path = _safe_child_path(problem_dir, STARTER_FILENAMES[norm])
    if not starter_path.exists() or force:
        content = get_starter_content(norm, fast_py=fast_py, class_name="Main")
        starter_path.write_text(content, encoding="utf-8")

    tests = payload.get("tests")
    test_count = 0
    if isinstance(tests, list):
        for idx, case in enumerate(tests, start=1):
            if not isinstance(case, dict):
                continue
            test_count += 1
            in_path = _safe_child_path(problem_dir, f"input{idx}.txt")
            exp_path = _safe_child_path(problem_dir, f"expected{idx}.txt")
            if not in_path.exists() or force:
                in_path.write_text(str(case.get("input", "")), encoding="utf-8")
            if not exp_path.exists() or force:
                exp_path.write_text(str(case.get("output", "")), encoding="utf-8")

    return problem_dir, test_count


def create_listener_server(
    port: int = DEFAULT_PORT,
    base_dir: Path | None = None,
    lang: str = "py",
    fast_py: bool = False,
    force: bool = False,
    host: str = "127.0.0.1",
) -> HTTPServer:
    """Create an HTTPServer configured to receive Competitive Companion POST payloads."""
    norm = normalize_lang(lang)
    resolved_dir = (base_dir or Path.cwd()).resolve()

    class CompanionHandler(BaseHTTPRequestHandler):
        def _send_json(self, status: int, body: dict[str, Any]) -> None:
            raw = json.dumps(body).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_POST(self) -> None:  # noqa: N802
            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                self._send_json(400, {"error": "Invalid Content-Length"})
                return

            raw_body = self.rfile.read(length) if length > 0 else b""
            try:
                payload = json.loads(raw_body.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                self._send_json(400, {"error": "Invalid JSON payload"})
                return

            if not isinstance(payload, dict):
                self._send_json(400, {"error": "JSON payload must be an object"})
                return

            try:
                problem_dir, test_count = scaffold_problem(
                    payload=payload,
                    base_dir=resolved_dir,
                    lang=norm,
                    fast_py=fast_py,
                    force=force,
                )
            except ValueError as exc:
                self._send_json(400, {"error": str(exc)})
                return
            name = payload.get("name") or problem_dir.name
            print(
                f"[listen] {name} -> {problem_dir} ({test_count} test(s))",
                flush=True,
            )
            self._send_json(200, {"status": "ok"})

        def do_GET(self) -> None:  # noqa: N802
            self._send_json(405, {"error": "Method not allowed; send POST"})

        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            return

    return HTTPServer((host, port), CompanionHandler)


def run_listener(
    port: int = DEFAULT_PORT,
    base_dir: Path | None = None,
    lang: str = "py",
    fast_py: bool = False,
    force: bool = False,
    host: str = "127.0.0.1",
) -> int:
    """Start the Competitive Companion listener and block until interrupted."""
    norm = normalize_lang(lang)
    resolved_dir = (base_dir or Path.cwd()).resolve()
    server = create_listener_server(
        port=port,
        base_dir=resolved_dir,
        lang=norm,
        fast_py=fast_py,
        force=force,
        host=host,
    )

    def _handle_sigterm(_signum: int, _frame: Any) -> None:
        raise KeyboardInterrupt

    prev_sigterm = None
    try:
        prev_sigterm = signal.signal(signal.SIGTERM, _handle_sigterm)
    except (ValueError, OSError):
        pass

    print(
        f"Listening for Competitive Companion on http://{host}:{server.server_port} "
        f"(lang={norm}, dir={resolved_dir})...",
        flush=True,
    )
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nListener stopped.", flush=True)
    finally:
        server.server_close()
        if prev_sigterm is not None:
            try:
                signal.signal(signal.SIGTERM, prev_sigterm)
            except (ValueError, OSError):
                pass
    return 0
