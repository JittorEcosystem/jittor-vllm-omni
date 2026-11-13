#!/usr/bin/env python3
"""Run the host contracts. Runtime/device tests are not part of this repo."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    args = sys.argv[1:]
    if args[:1] == ["--"]:
        args = args[1:]
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", *args], cwd=ROOT, check=False,
        env={**__import__("os").environ, "PYTHONDONTWRITEBYTECODE": "1"},
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
