"""Timeout handling in the differential stress tester."""

import subprocess
import sys
from unittest.mock import Mock

import pytest

from tests._loader import load_module

stress = load_module("cp-kit/debugging/stress_test.py")


@pytest.mark.parametrize("role", ["generator", "brute", "solution"])
def test_timeout_on_second_case(role, tmp_path, monkeypatch, capsys):
    saved = tmp_path / "failing_case.txt"
    commands = ["generator", "brute", "solution"]
    first_case = [(0, "old\n", ""), (0, "1", ""), (0, "1", "")]
    second_case = [(0, "current\n", ""), (0, "2", "")]
    timeout = subprocess.TimeoutExpired([role], 5, output=b"partial", stderr=b"slow")
    run = Mock(side_effect=first_case + second_case[: commands.index(role)] + [timeout])
    monkeypatch.setattr(stress, "run_cmd", run)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "stress_test.py",
            "--gen",
            "generator",
            "--brute",
            "brute",
            "--sol",
            "solution",
            "--save",
            str(saved),
        ],
    )

    assert stress.main() == 1
    error = capsys.readouterr().err
    assert f"[case 2] {role} timed out" in error
    assert "stdout ---\npartial" in error
    assert "stderr ---\nslow" in error
    if role == "solution":
        assert saved.read_text(encoding="utf-8") == "current\n"
    else:
        assert not saved.exists()
