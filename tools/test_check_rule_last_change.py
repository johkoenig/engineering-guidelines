# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Tests for the rule last-change bump check (ADR-0002)."""

import unittest
from unittest import mock

import check_rule_last_change

TODAY = "2026-12-23"


class BumpErrorTests(unittest.TestCase):
    """The pure bump logic distinguishes fresh, forgotten, and broken dates."""

    def test_bumped_date_passes(self) -> None:
        """A raised date on a later-day change passes."""
        changes = [("rules/EG-COD-10.md", "2026-12-01", "2026-12-23")]
        self.assertEqual([], check_rule_last_change.bump_errors(changes, TODAY))

    def test_forgotten_bump_on_later_day_fails(self) -> None:
        """An unchanged date while the base date is older than today fails."""
        changes = [("rules/EG-COD-10.md", "2026-12-01", "2026-12-01")]
        errors = check_rule_last_change.bump_errors(changes, TODAY)
        self.assertEqual(1, len(errors))
        self.assertIn("not bumped", errors[0])

    def test_same_day_change_keeps_date(self) -> None:
        """A same-day change may keep its date; the date stays true."""
        changes = [("rules/EG-COD-10.md", TODAY, TODAY)]
        self.assertEqual([], check_rule_last_change.bump_errors(changes, TODAY))

    def test_backwards_date_fails(self) -> None:
        """A date that moves backwards fails even on the same day."""
        changes = [("rules/EG-COD-10.md", TODAY, "2026-12-01")]
        errors = check_rule_last_change.bump_errors(changes, TODAY)
        self.assertEqual(1, len(errors))
        self.assertIn("backwards", errors[0])

    def test_new_file_needs_date_only(self) -> None:
        """A new rule file (no base date) needs a present last-change."""
        self.assertEqual([], check_rule_last_change.bump_errors([("rules/EG-COD-10.md", None, TODAY)], TODAY))
        errors = check_rule_last_change.bump_errors([("rules/EG-COD-10.md", None, None)], TODAY)
        self.assertEqual(1, len(errors))
        self.assertIn("missing", errors[0])


class GitWrapperTests(unittest.TestCase):
    """The git wrappers parse name-status output and file contents."""

    def test_changed_rule_files_filters_status_and_pattern(self) -> None:
        """Only added/modified/renamed rule files are returned, deletions skipped."""
        sample = (
            "M\trules/EG-COD-10.md\n"
            "A\trules/EG-DOC-11.md\n"
            "D\trules/EG-SEC-10.md\n"
            "M\trules/index.md\n"
            "M\tREADME.md\n"
        )
        with mock.patch.object(check_rule_last_change, "git", return_value=sample):
            paths = check_rule_last_change.changed_rule_files("base", "head")
        self.assertEqual(["rules/EG-COD-10.md", "rules/EG-DOC-11.md"], paths)

    def test_last_change_at_reads_date_or_none(self) -> None:
        """The date is extracted from file content; missing files yield None."""
        content = "---\nid: EG-COD-10\nlast-change: 2026-12-23\n---\n"
        with mock.patch.object(check_rule_last_change.subprocess, "run") as run:
            run.return_value = mock.Mock(returncode=0, stdout=content)
            self.assertEqual("2026-12-23", check_rule_last_change.last_change_at("head", "rules/EG-COD-10.md"))
            run.return_value = mock.Mock(returncode=128, stdout="")
            self.assertIsNone(check_rule_last_change.last_change_at("base", "rules/EG-COD-10.md"))

    def test_main_usage_and_git_failure(self) -> None:
        """Wrong arguments and git failures return 2 instead of passing."""
        with mock.patch.object(check_rule_last_change.sys, "argv", ["check_rule_last_change.py"]):
            self.assertEqual(2, check_rule_last_change.main())
        with (
            mock.patch.object(check_rule_last_change.sys, "argv", ["check_rule_last_change.py", "a", "b"]),
            mock.patch.object(check_rule_last_change, "changed_rule_files", side_effect=RuntimeError("boom")),
        ):
            self.assertEqual(2, check_rule_last_change.main())

    def test_main_pass_and_fail(self) -> None:
        """main() returns 0 for fresh dates and 1 for violations."""
        with (
            mock.patch.object(check_rule_last_change.sys, "argv", ["check_rule_last_change.py", "a", "b"]),
            mock.patch.object(check_rule_last_change, "changed_rule_files", return_value=["rules/EG-COD-10.md"]),
            mock.patch.object(check_rule_last_change, "last_change_at", side_effect=["2026-12-01", "2026-12-23"]),
        ):
            self.assertEqual(0, check_rule_last_change.main())
        with (
            mock.patch.object(check_rule_last_change.sys, "argv", ["check_rule_last_change.py", "a", "b"]),
            mock.patch.object(check_rule_last_change, "changed_rule_files", return_value=["rules/EG-COD-10.md"]),
            mock.patch.object(check_rule_last_change, "last_change_at", side_effect=["2026-12-01", "2026-12-01"]),
        ):
            self.assertEqual(1, check_rule_last_change.main())


if __name__ == "__main__":
    unittest.main()
