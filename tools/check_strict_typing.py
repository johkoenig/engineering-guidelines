# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Enforce strict typing over the Python tools (EG-COD-20).

Strict typing surfaces as many errors as possible in the IDE or at compile
time instead of at runtime. This gate runs mypy --strict (pinned in
requirements-ci.txt) over the tools/ directory next to this script and fails
on any violation. The mypy module cache is redirected to a temporary
directory so runs leave no artifacts in the repository.

Usage:
    python3 tools/check_strict_typing.py
"""

import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    """Run mypy --strict over the tools directory.

    Returns:
        int: 0 when clean, 1 on typing violations, 2 on scanner failure.
    """
    if importlib.util.find_spec("mypy") is None:
        print("ERROR: mypy is not installed; install the pinned CI toolchain (requirements-ci.txt) (EG-COD-20)")
        return 2
    target = REPO_ROOT / "tools"
    if not target.is_dir() or not any(target.glob("*.py")):
        print("SKIP: no Python tools found (EG-COD-20).")
        return 0
    with tempfile.TemporaryDirectory() as cache_dir:
        result = subprocess.run(
            [sys.executable, "-m", "mypy", "--strict", "--cache-dir", cache_dir, "tools"],
            capture_output=True,
            text=True,
            cwd=REPO_ROOT,
        )
    output = (result.stdout + result.stderr).strip()
    if output:
        print(output)
    if result.returncode == 0:
        print("Strict typing clean (EG-COD-20).")
        return 0
    if result.returncode == 1:
        return 1
    print(f"ERROR: mypy failed unexpectedly (exit {result.returncode}) (EG-COD-20)")
    return 2


if __name__ == "__main__":
    sys.exit(main())
