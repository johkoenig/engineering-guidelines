# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Tests for the executable work-branch naming contract (EG-DEV-21)."""

import io
import sys
from contextlib import redirect_stdout
import unittest
from unittest.mock import patch

import support  # noqa: F401  # puts .github/workflows/tools on sys.path for tool imports
import check_branch_name
from check_branch_name import TECHNICAL_PREFIXES, is_valid_branch_name


class BranchNameTests(unittest.TestCase):
    """Cover allowed prefixes, optional issue numbers, and invalid forms."""

    def test_all_technical_prefixes_accept_issue_numbers(self) -> None:
        """Every derived technical prefix accepts the issue-number form."""
        for prefix in TECHNICAL_PREFIXES:
            with self.subTest(prefix=prefix):
                self.assertTrue(is_valid_branch_name(f"{prefix}/42-update-dependencies"))

    def test_type_list_is_derived_from_commitlint_config(self) -> None:
        """The prefixes come from commitlint.config.mjs, feat written out as feature."""
        self.assertIn("feature", TECHNICAL_PREFIXES)
        self.assertNotIn("feat", TECHNICAL_PREFIXES)
        self.assertIn("fix", TECHNICAL_PREFIXES)
        self.assertIn("chore", TECHNICAL_PREFIXES)
        self.assertIn("dependabot", TECHNICAL_PREFIXES)
        self.assertIn("vibe", TECHNICAL_PREFIXES)

    def test_written_out_feature_and_extras_accept_descriptions_without_issues(self) -> None:
        """Feature (written out) and the additional prefixes accept the form without an issue."""
        self.assertTrue(is_valid_branch_name("feature/update-dependencies"))
        self.assertTrue(is_valid_branch_name("dependabot/update-dependencies"))
        self.assertTrue(is_valid_branch_name("vibe/update-dependencies"))

    def test_dependabot_native_names_are_valid(self) -> None:
        """Dependabot branches keep their native generated names (EG-DEV-21)."""
        valid_names = (
            "dependabot/github_actions/actions/checkout-7.0.1",
            "dependabot/github_actions/actions/setup-python-7.1.0",
            "dependabot/github_actions/actions/setup-node-7.2.0",
            "dependabot/pip/requests-2.32.0",
            "dependabot/npm_and_yarn/package-1.0.0",
        )
        for name in valid_names:
            with self.subTest(name=name):
                self.assertTrue(is_valid_branch_name(name))

    def test_dependabot_native_names_stay_lowercase_and_nonempty(self) -> None:
        """Uppercase or empty native dependabot names fail."""
        for name in ("dependabot/github_actions/Actions/checkout-7.0.1", "dependabot/"):
            with self.subTest(name=name):
                self.assertFalse(is_valid_branch_name(name))

    def test_vibe_branches_keep_the_standard_pattern(self) -> None:
        """Vibe branches do not get the native name form (no evidence, strict pattern)."""
        self.assertFalse(is_valid_branch_name("vibe/42-update_dependencies"))
        self.assertFalse(is_valid_branch_name("vibe/some_feature.x"))

    def test_author_initials_remain_valid(self) -> None:
        """Lowercase author initials remain a valid prefix variant."""
        self.assertTrue(is_valid_branch_name("ab/42-fix-login-timeout"))
        self.assertTrue(is_valid_branch_name("ab/fixed-login"))

    def test_retired_prefixes_fail(self) -> None:
        """Feat (abbreviated), release, and maint are no longer allowed prefixes."""
        for name in ("feat/42-new-login", "release/42-v1-2-0", "maint/42-cleanup"):
            with self.subTest(name=name):
                self.assertFalse(is_valid_branch_name(name))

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
        cases: tuple[tuple[list[str], int], ...] = (([], 2), (["not-a-branch"], 1), (["vibe/valid-branch"], 0))
        for arguments, expected in cases:
            with self.subTest(arguments=arguments):
                with patch.object(sys, "argv", ["check_branch_name.py", *arguments]), redirect_stdout(io.StringIO()):
                    self.assertEqual(expected, check_branch_name.main())


if __name__ == "__main__":
    unittest.main()
