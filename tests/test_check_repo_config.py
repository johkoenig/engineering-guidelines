# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Tests for .github/workflows/tools/check_repo_config.py (EG-DEV-20, EG-DEV-22). Synthetic data only."""

import io
import json
import os
import unittest
from contextlib import redirect_stdout
from typing import Any
from unittest.mock import patch

import support  # noqa: F401  # puts .github/workflows/tools on sys.path for tool imports
import check_repo_config as repo_config

GOOD_RULESET: dict[str, Any] = {
    "name": "main protection",
    "target": "branch",
    "enforcement": "active",
    "conditions": {"ref_name": {"include": ["main"]}},
    "rules": [
        {"type": "pull_request"},
        {"type": "non_fast_forward"},
        {"type": "required_status_checks", "parameters": {"required_checks": [{"context": "DEV-50: all checks are green"}]}},
    ],
}

GOOD_REPO: dict[str, Any] = {"delete_branch_on_merge": True}


class MainRulesetTests(unittest.TestCase):
    """The default-branch ruleset is selected by target, state, and ref names."""

    def test_active_main_ruleset_is_found(self) -> None:
        self.assertEqual(GOOD_RULESET, repo_config.main_ruleset([GOOD_RULESET]))

    def test_default_branch_pattern_is_accepted(self) -> None:
        ruleset: dict[str, Any] = dict(GOOD_RULESET, conditions={"ref_name": {"include": ["~DEFAULT_BRANCH"]}})
        self.assertEqual(ruleset, repo_config.main_ruleset([ruleset]))

    def test_inactive_ruleset_is_ignored(self) -> None:
        ruleset: dict[str, Any] = dict(GOOD_RULESET, enforcement="evaluate")
        self.assertIsNone(repo_config.main_ruleset([ruleset]))

    def test_tag_ruleset_is_ignored(self) -> None:
        ruleset: dict[str, Any] = dict(GOOD_RULESET, target="tag")
        self.assertIsNone(repo_config.main_ruleset([ruleset]))

    def test_other_branch_is_ignored(self) -> None:
        ruleset: dict[str, Any] = dict(GOOD_RULESET, conditions={"ref_name": {"include": ["release"]}})
        self.assertIsNone(repo_config.main_ruleset([ruleset]))


class EvaluateSettingsTests(unittest.TestCase):
    """Findings name each setting that violates a repo-config rule."""

    def test_matching_settings_pass(self) -> None:
        self.assertEqual([], repo_config.evaluate_settings(GOOD_REPO, [GOOD_RULESET]))

    def test_delete_on_merge_disabled_is_reported(self) -> None:
        findings = repo_config.evaluate_settings({"delete_branch_on_merge": False}, [GOOD_RULESET])
        self.assertEqual(1, len(findings))
        self.assertIn("EG-DEV-22", findings[0])

    def test_missing_ruleset_is_reported(self) -> None:
        findings = repo_config.evaluate_settings(GOOD_REPO, [])
        self.assertEqual(2, len(findings))
        self.assertIn("EG-DEV-20", findings[0])
        self.assertIn("EG-DEV-50", findings[1])

    def test_missing_pull_request_rule_is_reported(self) -> None:
        ruleset: dict[str, Any] = dict(GOOD_RULESET, rules=[rule for rule in GOOD_RULESET["rules"] if rule["type"] != "pull_request"])
        findings = repo_config.evaluate_settings(GOOD_REPO, [ruleset])
        self.assertTrue(any("pull requests" in finding for finding in findings))

    def test_missing_non_fast_forward_is_reported(self) -> None:
        ruleset: dict[str, Any] = dict(GOOD_RULESET, rules=[rule for rule in GOOD_RULESET["rules"] if rule["type"] != "non_fast_forward"])
        findings = repo_config.evaluate_settings(GOOD_REPO, [ruleset])
        self.assertTrue(any("history rewrites" in finding for finding in findings))

    def test_empty_required_checks_are_reported(self) -> None:
        ruleset: dict[str, Any] = dict(
            GOOD_RULESET,
            rules=[dict(rule, parameters={"required_checks": []}) if rule["type"] == "required_status_checks" else rule for rule in GOOD_RULESET["rules"]],
        )
        findings = repo_config.evaluate_settings(GOOD_REPO, [ruleset])
        self.assertTrue(any("EG-DEV-50" in finding for finding in findings))


class PerRuleTests(unittest.TestCase):
    """Each rule can be audited alone through its own step."""

    def test_single_rule_scope(self) -> None:
        findings = repo_config.evaluate_settings({"delete_branch_on_merge": False}, [], "EG-DEV-20")
        self.assertEqual(1, len(findings))
        self.assertIn("EG-DEV-20", findings[0])
        self.assertNotIn("EG-DEV-22", findings[0])

    def test_single_rule_reports_only_its_own_findings(self) -> None:
        findings = repo_config.evaluate_settings({"delete_branch_on_merge": False}, [], "EG-DEV-22")
        self.assertEqual(1, len(findings))
        self.assertIn("EG-DEV-22", findings[0])

    def test_unknown_rule_raises(self) -> None:
        with self.assertRaises(repo_config.RepoConfigError):
            repo_config.evaluate_rule("EG-XXX-99", GOOD_REPO, [GOOD_RULESET])

    def test_dev50_without_ruleset_is_reported(self) -> None:
        findings = repo_config.evaluate_settings(GOOD_REPO, [], "EG-DEV-50")
        self.assertEqual(1, len(findings))
        self.assertIn("EG-DEV-50", findings[0])


class FetchJsonTests(unittest.TestCase):
    """API access fails closed on gh errors and invalid JSON."""

    def test_valid_json_is_decoded(self) -> None:
        with patch("subprocess.run") as run:
            run.return_value.returncode = 0
            run.return_value.stdout = json.dumps({"delete_branch_on_merge": True})
            self.assertEqual({"delete_branch_on_merge": True}, repo_config.fetch_json("repos/o/r", "token"))

    def test_gh_failure_raises(self) -> None:
        with patch("subprocess.run") as run:
            run.return_value.returncode = 1
            run.return_value.stdout = ""
            with self.assertRaises(repo_config.RepoConfigError):
                repo_config.fetch_json("repos/o/r", "token")

    def test_invalid_json_raises(self) -> None:
        with patch("subprocess.run") as run:
            run.return_value.returncode = 0
            run.return_value.stdout = "not json"
            with self.assertRaises(repo_config.RepoConfigError):
                repo_config.fetch_json("repos/o/r", "token")


class MainTests(unittest.TestCase):
    """The CLI reads configuration from the environment."""

    def test_missing_configuration_returns_2(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            with redirect_stdout(io.StringIO()):
                self.assertEqual(2, repo_config.main())

    def test_api_error_returns_2(self) -> None:
        with patch.dict(os.environ, {"GH_TOKEN": "token", "GITHUB_REPOSITORY": "o/r"}):
            with patch("check_repo_config.fetch_json", side_effect=repo_config.RepoConfigError("boom")):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(2, repo_config.main())

    def test_findings_return_1(self) -> None:
        with patch.dict(os.environ, {"GH_TOKEN": "token", "GITHUB_REPOSITORY": "o/r"}):
            with patch("check_repo_config.fetch_json", side_effect=[{"delete_branch_on_merge": False}, []]):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(1, repo_config.main())

    def test_matching_settings_return_0(self) -> None:
        with patch.dict(os.environ, {"GH_TOKEN": "token", "GITHUB_REPOSITORY": "o/r"}):
            with patch("check_repo_config.fetch_json", side_effect=[GOOD_REPO, [GOOD_RULESET]]):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(0, repo_config.main())

    def test_unknown_rule_returns_2(self) -> None:
        with redirect_stdout(io.StringIO()):
            self.assertEqual(2, repo_config.main("EG-XXX-99"))

    def test_single_rule_step_returns_0(self) -> None:
        with patch.dict(os.environ, {"GH_TOKEN": "token", "GITHUB_REPOSITORY": "o/r"}):
            with patch("check_repo_config.fetch_json", side_effect=[GOOD_REPO, [GOOD_RULESET]]):
                with redirect_stdout(io.StringIO()):
                    self.assertEqual(0, repo_config.main("EG-DEV-22"))


class RepositoryTests(unittest.TestCase):
    """The real repository settings match when API credentials are available."""

    @unittest.skipUnless(os.environ.get("GH_TOKEN") and os.environ.get("GITHUB_REPOSITORY"), "GitHub API credentials not available")
    def test_repository_settings_match(self) -> None:
        output = io.StringIO()
        with redirect_stdout(output):
            code = repo_config.main()
        self.assertEqual(code, 0, output.getvalue())


if __name__ == "__main__":
    unittest.main()
