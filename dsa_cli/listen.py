"""Competitive Companion HTTP listener (`dsa listen --lang py|cpp|java`)."""

from __future__ import annotations

import json
import os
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


def _resolve_within(base_real: str, child_name: str, error_msg: str) -> str:
    """Resolve child_name inside base_real and reject any path traversal."""
    if not child_name or child_name in {".", ".."} or os.path.basename(child_name) != child_name:
        raise ValueError(error_msg)
    child_real = os.path.realpath(os.path.join(base_real, child_name))
    if not child_real.startswith(base_real + os.sep):
        raise ValueError(error_msg)
    return child_real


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
    base_real = os.path.realpath(os.fspath(base_dir))
    if not slug or slug in {".", ".."} or os.path.basename(slug) != slug:
        raise ValueError("Invalid problem directory path")
    target_dir = os.path.realpath(os.path.join(base_real, slug))
    if not target_dir.startswith(base_real + os.sep):
        raise ValueError("Invalid problem directory path")
    os.makedirs(target_dir, exist_ok=True)

    starter_path = _resolve_within(
        target_dir, STARTER_FILENAMES[norm], "Invalid child file path"
    )
    if not os.path.exists(starter_path) or force:
        content = get_starter_content(norm, fast_py=fast_py, class_name="Main")
        with open(starter_path, "w", encoding="utf-8") as f:
            f.write(content)

    tests = payload.get("tests")
    test_count = 0
    if isinstance(tests, list):
        for idx, case in enumerate(tests, start=1):
            if not isinstance(case, dict):
                continue
            test_count += 1
            in_path = _resolve_within(target_dir, f"input{idx}.txt", "Invalid child file path")
            exp_path = _resolve_within(
                target_dir, f"expected{idx}.txt", "Invalid child file path"
            )
            if not os.path.exists(in_path) or force:
                with open(in_path, "w", encoding="utf-8") as f:
                    f.write(str(case.get("input", "")))
            if not os.path.exists(exp_path) or force:
                with open(exp_path, "w", encoding="utf-8") as f:
                    f.write(str(case.get("output", "")))

    return Path(target_dir), test_count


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
