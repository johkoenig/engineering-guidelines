# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Tests for .github/workflows/tools/check_rule_last_change.py (version markers, ADR-0002)."""

import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest import mock

import support  # noqa: F401  # puts .github/workflows/tools on sys.path for tool imports
import check_rule_last_change as chk
import rule_metadata


class ChangedRuleFilesTests(unittest.TestCase):
    """changed_rule_files filters the diff to added/modified rule files."""

    def test_filters_rule_files(self) -> None:
        out = "A\trules/EG-COD-10.md\nM\trules/EG-DOC-10.md\nM\tREADME.md\nD\trules/EG-SEC-10.md\nA\trules/index.md\n"
        with mock.patch.object(chk, "git", return_value=out):
            self.assertEqual(chk.changed_rule_files("base", "head"), ["rules/EG-COD-10.md", "rules/EG-DOC-10.md"])

    def test_rename_counted(self) -> None:
        out = "R100\trules/EG-COD-10.md\n"
        with mock.patch.object(chk, "git", return_value=out):
            self.assertEqual(chk.changed_rule_files("base", "head"), ["rules/EG-COD-10.md"])


class LastChangeAtTests(unittest.TestCase):
    """last_change_at reads the marker from a revision."""

    def test_reads_marker(self) -> None:
        completed = mock.Mock(returncode=0, stdout="---\nlast-change: 2.0.0-dev.0\n---\n")
        with mock.patch("subprocess.run", return_value=completed):
            self.assertEqual(chk.last_change_at("head", "rules/EG-COD-10.md"), "2.0.0-dev.0")

    def test_missing_marker_returns_none(self) -> None:
        completed = mock.Mock(returncode=0, stdout="---\nid: EG-COD-10\n---\n")
        with mock.patch("subprocess.run", return_value=completed):
            self.assertIsNone(chk.last_change_at("head", "rules/EG-COD-10.md"))

    def test_missing_file_returns_none(self) -> None:
        completed = mock.Mock(returncode=1, stdout="")
        with mock.patch("subprocess.run", return_value=completed):
            self.assertIsNone(chk.last_change_at("head", "rules/EG-COD-10.md"))


class MarkerErrorTests(unittest.TestCase):
    """marker_errors enforces the current version on changed rule files."""

    def test_current_marker_passes(self) -> None:
        self.assertEqual(chk.marker_errors([("rules/EG-COD-10.md", "2.0.0-dev.0")], "2.0.0-dev.0"), [])

    def test_old_marker_fails(self) -> None:
        errors = chk.marker_errors([("rules/EG-COD-10.md", "1.3.0")], "2.0.0-dev.0")
        self.assertTrue(any("current version" in error for error in errors))

    def test_missing_marker_fails(self) -> None:
        errors = chk.marker_errors([("rules/EG-COD-10.md", None)], "2.0.0-dev.0")
        self.assertTrue(any("missing last-change" in error for error in errors))

    def test_garbage_marker_fails(self) -> None:
        errors = chk.marker_errors([("rules/EG-COD-10.md", "2026-12-23")], "2.0.0-dev.0")
        self.assertTrue(errors)

    def test_stale_dev_marker_fails(self) -> None:
        errors = chk.marker_errors([("rules/EG-COD-10.md", "2.0.0-dev.1")], "2.0.0-dev.0")
        self.assertTrue(errors)

    def test_no_changes_passes(self) -> None:
        self.assertEqual(chk.marker_errors([], "2.0.0-dev.0"), [])


class MainTests(unittest.TestCase):
    """main wires diff, marker read, and validation together."""

    def run_main(
        self, argv: list[str], changes: list[tuple[str, str | None]], current: str = "2.0.0-dev.0"
    ) -> tuple[int, str]:
        """Run main() with mocked git access and return (exit code, output).

        Args:
            argv (list[str]): Command-line arguments after the script name.
            changes (list[tuple[str, str | None]]): (path, head_marker) pairs that the
                mocked diff and marker reads produce.
            current (str): Current version returned by the mocked version read.

        Returns:
            tuple[int, str]: (exit code, printed output) of main().
        """
        buffer = io.StringIO()
        with (
            mock.patch.object(sys, "argv", ["check_rule_last_change.py", *argv]),
            mock.patch.object(chk, "changed_rule_files", return_value=[path for path, _ in changes]),
            mock.patch.object(chk, "last_change_at", side_effect=lambda rev, path: dict(changes).get(path)),
            mock.patch.object(rule_metadata, "read_current_version", return_value=current),
            redirect_stdout(buffer),
        ):
            code = chk.main()
        return code, buffer.getvalue()

    def test_usage_error(self) -> None:
        buffer = io.StringIO()
        with mock.patch.object(sys, "argv", ["check_rule_last_change.py"]), redirect_stdout(buffer):
            self.assertEqual(chk.main(), 2)

    def test_git_failure_returns_2(self) -> None:
        with (
            mock.patch.object(sys, "argv", ["x", "base", "head"]),
            mock.patch.object(chk, "changed_rule_files", side_effect=RuntimeError("boom")),
            redirect_stdout(io.StringIO()),
        ):
            self.assertEqual(chk.main(), 2)

    def test_pass(self) -> None:
        code, out = self.run_main(["base", "head"], [("rules/EG-COD-10.md", "2.0.0-dev.0")])
        self.assertEqual(code, 0)
        self.assertIn("passed", out)

    def test_fail_on_old_marker(self) -> None:
        code, out = self.run_main(["base", "head"], [("rules/EG-COD-10.md", "1.3.0")])
        self.assertEqual(code, 1)
        self.assertIn("current version", out)

    def test_fail_on_missing_marker(self) -> None:
        code, out = self.run_main(["base", "head"], [("rules/EG-COD-10.md", None)])
        self.assertEqual(code, 1)
        self.assertIn("missing last-change", out)

    def test_no_changed_rules_passes(self) -> None:
        code, out = self.run_main(["base", "head"], [])
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
