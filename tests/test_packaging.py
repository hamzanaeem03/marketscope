"""Catch missing package installation independently of the working directory."""

import subprocess
import sys
from pathlib import Path

import marketscope


def test_module_runs_outside_checkout(tmp_path: Path) -> None:
    """The installed package must work without the repo on Python's search path."""
    result = subprocess.run(
        [sys.executable, "-I", "-m", f"{marketscope.__name__}.main"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert "MarketScope" in result.stdout
