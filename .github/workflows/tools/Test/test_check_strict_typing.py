# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Tests for .github/workflows/tools/check_strict_typing.py (EG-COD-20). Synthetic data only."""

import importlib.util
import io
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import check_strict_typing as typing_gate


def completed(returncode: int, stdout: str = "") -> subprocess.CompletedProcess[str]:
    """Build a finished process result for scanner mocks.

    Args:
        returncode (int): Exit code the mock scanner reports.
        stdout (str): Output the mock scanner prints.

    Returns:
        subprocess.CompletedProcess[str]: The mocked process result.
    """
    return subprocess.CompletedProcess(["scanner"], returncode, stdout=stdout, stderr="")


class MainTests(unittest.TestCase):
    """The CLI maps scanner results to gate exit codes."""

    def run_main(self, root: Path, returncode: int) -> int:
        """Run main() against a fake repository with a mocked mypy scanner.

        Args:
            root (Path): Fake repository root containing a .github/workflows/tools directory.
            returncode (int): Exit code the mocked mypy reports.

        Returns:
            int: The exit code of main().
        """
        tools = root / ".github" / "workflows" / "tools"
        tools.mkdir(parents=True, exist_ok=True)
        (tools / "example.py").write_text("x = 1\n", encoding="utf-8")
        with (
            patch.object(typing_gate, "REPO_ROOT", root),
            patch.object(subprocess, "run", return_value=completed(returncode, "scanner output")),
            patch.object(importlib.util, "find_spec", return_value=object()),
        ):
            with redirect_stdout(io.StringIO()):
                return typing_gate.main()

    def test_clean_run_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(0, self.run_main(Path(tmp), 0))

    def test_violations_return_1(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(1, self.run_main(Path(tmp), 1))

    def test_scanner_crash_returns_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(2, self.run_main(Path(tmp), 2))

    def test_missing_scanner_returns_2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".github" / "workflows" / "tools").mkdir(parents=True)
            (root / ".github" / "workflows" / "tools" / "example.py").write_text("x = 1\n", encoding="utf-8")
            with (
                patch.object(typing_gate, "REPO_ROOT", root),
                patch.object(subprocess, "run") as run,
                patch.object(importlib.util, "find_spec", return_value=None),
            ):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(2, typing_gate.main())
                run.assert_not_called()

    def test_no_tools_skips(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with (
                patch.object(typing_gate, "REPO_ROOT", Path(tmp)),
                patch.object(importlib.util, "find_spec", return_value=object()),
            ):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(0, typing_gate.main())


if __name__ == "__main__":
    unittest.main()
