# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Tests for both AI authorship variants allowed by EG-GIT-21."""

import io
import subprocess
import sys
from contextlib import redirect_stdout
import unittest
from unittest.mock import patch

import check_ai_attribution


class AttributionTests(unittest.TestCase):
    """Exercise the attribution gate with synthetic commit metadata."""

    def run_check(self, commits: list[tuple[str, str, str]]) -> tuple[int, str]:
        """Run the attribution entry point against supplied synthetic commits."""
        output = io.StringIO()
        with (
            patch.object(check_ai_attribution, "get_commits", return_value=commits),
            patch.object(sys, "argv", ["check_ai_attribution.py", "base", "head"]),
            redirect_stdout(output),
        ):
            status = check_ai_attribution.main()
        return status, output.getvalue()

    def test_human_author_and_ai_coauthor_pass(self) -> None:
        """The human-Author variant satisfies the attribution contract."""
        commits = [(
            "Example Developer",
            "dev@example.com",
            "feat(scope): add endpoint\n\nCo-Authored-By: Mistral Vibe <vibe@mistral.ai>\nAI: example-model-1-0",
        )]
        status, _ = self.run_check(commits)
        self.assertEqual(0, status)

    def test_ai_author_and_human_coauthor_pass(self) -> None:
        """The AI-Author variant satisfies the attribution contract."""
        commits = [(
            "Mistral Vibe",
            "vibe@mistral.ai",
            "feat(scope): add endpoint\n\nCo-Authored-By: Example Developer <dev@example.com>\nAI: example-model-1-0",
        )]
        status, _ = self.run_check(commits)
        self.assertEqual(0, status)

    def test_commit_without_ai_needs_no_attribution(self) -> None:
        """A human-only commit remains valid without authorship trailers."""
        commits = [("Example Developer", "dev@example.com", "fix(scope): correct parsing")]
        status, _ = self.run_check(commits)
        self.assertEqual(0, status)

    def test_incomplete_ai_attribution_fails(self) -> None:
        """Missing model lines and missing human Co-Authors remain blocking."""
        commits = (
            (
                "Example Developer",
                "dev@example.com",
                "feat(scope): add endpoint\n\nCo-Authored-By: Mistral Vibe <vibe@mistral.ai>",
            ),
            (
                "Mistral Vibe",
                "vibe@mistral.ai",
                "feat(scope): add endpoint\n\nAI: example-model-1-0",
            ),
        )
        for commit in commits:
            with self.subTest(commit=commit):
                status, _ = self.run_check([commit])
                self.assertEqual(1, status)

    def test_get_commits_parses_git_records(self) -> None:
        """Git log records are parsed and malformed records are skipped."""
        result = subprocess.CompletedProcess(
            args=["git"],
            returncode=0,
            stdout=" Example Developer \x1f dev@example.com \x1f feat(scope): add endpoint \x1e\x1einvalid\x1e",
            stderr="",
        )
        with patch.object(check_ai_attribution.subprocess, "run", return_value=result) as run:
            commits = check_ai_attribution.get_commits("base", "head")
        self.assertEqual([("Example Developer", "dev@example.com", "feat(scope): add endpoint")], commits)
        run.assert_called_once_with(
            ["git", "log", "--format=%an%x1f%ae%x1f%B%x1e", "base..head"],
            capture_output=True,
            text=True,
            check=True,
        )

    def test_ai_tool_name_matching(self) -> None:
        """Known tool names match even when the email is not recognized."""
        self.assertTrue(check_ai_attribution.matches_ai_tool("GitHub Copilot", "user@example.com"))
        self.assertFalse(check_ai_attribution.matches_ai_tool("Example Developer", "dev@example.com"))

    def test_main_rejects_invalid_argument_count(self) -> None:
        """The attribution CLI rejects missing revision arguments."""
        with patch.object(sys, "argv", ["check_ai_attribution.py"]), redirect_stdout(io.StringIO()):
            self.assertEqual(1, check_ai_attribution.main())

    def test_remaining_attribution_error_paths(self) -> None:
        """AI Authors without models and model lines without AI parties fail."""
        commits = (
            ("Mistral Vibe", "vibe@mistral.ai", "feat(scope): add endpoint"),
            ("Example Developer", "dev@example.com", "feat(scope): add endpoint\n\nAI: example-model-1-0"),
        )
        for commit in commits:
            with self.subTest(commit=commit):
                status, _ = self.run_check([commit])
                self.assertEqual(1, status)


if __name__ == "__main__":
    unittest.main()
