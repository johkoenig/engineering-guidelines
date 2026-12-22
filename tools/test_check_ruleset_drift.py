# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Tests for ruleset drift detection (EG-CI-09)."""

import io
import os
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import check_ruleset_drift


class DriftTests(unittest.TestCase):
    """Exercise the drift check with synthetic data."""

    def test_extracts_job_names_from_workflows(self) -> None:
        """Job name values are extracted from workflow YAML files."""
        names = check_ruleset_drift.get_workflow_job_names()
        # The repo's own workflows must be detected
        self.assertIn("markdown lint, format, headers, AI attribution", names)
        self.assertIn("ci-gate", names)
        self.assertIn("issue and pull request metadata", names)

    def test_no_token_skips_gracefully(self) -> None:
        """Without GITHUB_TOKEN the check skips with exit 0."""
        output = io.StringIO()
        with (
            patch.dict(os.environ, {}, clear=True),
            redirect_stdout(output),
        ):
            status = check_ruleset_drift.main()
        self.assertEqual(0, status)
        self.assertIn("SKIP", output.getvalue())

    def test_matching_contexts_pass(self) -> None:
        """When all required contexts match job names, exit 0."""
        output = io.StringIO()
        with (
            patch.dict(os.environ, {
                "GITHUB_TOKEN": "fake",
                "GITHUB_REPOSITORY": "owner/repo",
            }),
            patch.object(
                check_ruleset_drift,
                "get_ruleset_required_contexts",
                return_value={"ci-gate"},
            ),
            patch.object(
                check_ruleset_drift,
                "get_workflow_job_names",
                return_value={"ci-gate", "quality"},
            ),
            redirect_stdout(output),
        ):
            status = check_ruleset_drift.main()
        self.assertEqual(0, status)
        self.assertIn("OK", output.getvalue())

    def test_drift_detected_fails(self) -> None:
        """When a required context matches no job name, exit 1."""
        output = io.StringIO()
        with (
            patch.dict(os.environ, {
                "GITHUB_TOKEN": "fake",
                "GITHUB_REPOSITORY": "owner/repo",
            }),
            patch.object(
                check_ruleset_drift,
                "get_ruleset_required_contexts",
                return_value={"old-job-name"},
            ),
            patch.object(
                check_ruleset_drift,
                "get_workflow_job_names",
                return_value={"ci-gate", "new-job-name"},
            ),
            redirect_stdout(output),
        ):
            status = check_ruleset_drift.main()
        self.assertEqual(1, status)
        self.assertIn("DRIFT DETECTED", output.getvalue())
        self.assertIn("old-job-name", output.getvalue())


if __name__ == "__main__":
    unittest.main()
