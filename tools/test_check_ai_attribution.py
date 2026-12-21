# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Tests for both AI authorship variants allowed by EG-GIT-21."""

import io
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


if __name__ == "__main__":
    unittest.main()
