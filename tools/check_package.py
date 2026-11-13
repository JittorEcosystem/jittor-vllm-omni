#!/usr/bin/env python3
"""Host checks for the pin: import the package and run its contracts."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    sys.path.insert(0, str(ROOT))
    import jittor_vllm_omni  # noqa: F401
    from jittor_vllm_omni import pins

    data = pins.compatibility()
    if data["framework_source"]["commit"] != pins.FRAMEWORK_COMMIT:
        print("framework pin disagrees with compatibility.json", file=sys.stderr)
        return 1
    if data["upstream"]["vllm_omni"]["commit"] != pins.VLLM_OMNI_COMMIT:
        print("vllm-omni pin disagrees with compatibility.json", file=sys.stderr)
        return 1
    if data["upstream"]["vllm"]["release"] != pins.VLLM_RELEASE:
        print("vllm pin disagrees with compatibility.json", file=sys.stderr)
        return 1
    print("pin ok:", pins.describe_versions())
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q"], cwd=ROOT, check=False,
        env={**__import__("os").environ, "PYTHONDONTWRITEBYTECODE": "1"},
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
