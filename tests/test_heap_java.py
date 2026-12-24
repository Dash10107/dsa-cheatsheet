import shutil
import subprocess
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.skipif(not shutil.which("javac") or not shutil.which("java"), reason="JDK required")
def test_java_heap(tmp_path):
    template = ROOT / "data-structures/heap/Template.java"
    harness = ROOT / "tests/java/HeapTest.java"
    subprocess.run(["javac", "-d", str(tmp_path), str(template), str(harness)], check=True)
    subprocess.run(["java", "-cp", str(tmp_path), "HeapTest"], check=True)
