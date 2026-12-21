# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Tests for the executable work-branch naming contract."""

import io
import sys
from contextlib import redirect_stdout
import unittest
from unittest.mock import patch

import check_branch_name
from check_branch_name import TECHNICAL_PREFIXES, is_valid_branch_name


class BranchNameTests(unittest.TestCase):
    """Cover allowed prefixes, optional issue numbers, and invalid forms."""

    def test_all_technical_prefixes_accept_issue_numbers(self) -> None:
        """Every documented technical prefix accepts the issue-number form."""
        for prefix in TECHNICAL_PREFIXES:
            with self.subTest(prefix=prefix):
                self.assertTrue(is_valid_branch_name(f"{prefix}/42-update-dependencies"))

    def test_chore_and_vibe_accept_descriptions_without_issues(self) -> None:
        """The new technical prefixes also accept the form without an issue."""
        self.assertTrue(is_valid_branch_name("chore/update-dependencies"))
        self.assertTrue(is_valid_branch_name("vibe/update-dependencies"))

    def test_author_initials_remain_valid(self) -> None:
        """Lowercase author initials remain a valid prefix variant."""
        self.assertTrue(is_valid_branch_name("ab/42-fix-login-timeout"))
        self.assertTrue(is_valid_branch_name("ab/fixed-login"))

    def test_invalid_branch_names_fail(self) -> None:
        """Unknown prefixes, uppercase text, underscores, and extra slashes fail."""
        invalid_names = (
            "main",
            "random/42-update-dependencies",
            "chore/42-Update-dependencies",
            "vibe/42-update_dependencies",
            "fix/42-update-dependencies/extra",
            "fix/-update-dependencies",
        )
        for name in invalid_names:
            with self.subTest(name=name):
                self.assertFalse(is_valid_branch_name(name))

    def test_main_entry_point(self) -> None:
        """The branch CLI covers usage, invalid input, and successful validation."""
        cases = (([], 2), (["not-a-branch"], 1), (["vibe/valid-branch"], 0))
        for arguments, expected in cases:
            with self.subTest(arguments=arguments):
                with patch.object(sys, "argv", ["check_branch_name.py", *arguments]), redirect_stdout(io.StringIO()):
                    self.assertEqual(expected, check_branch_name.main())


if __name__ == "__main__":
    unittest.main()
