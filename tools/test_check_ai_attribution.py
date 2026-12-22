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

    def test_variant_a_human_author_with_assisted_by_pass(self) -> None:
        """Variant A: human Author with Assisted-by line satisfies the contract."""
        commits = [(
            "Example Developer",
            "dev@example.com",
            "feat(scope): add endpoint\n\nAssisted-by: example-model-1-0",
        )]
        status, _ = self.run_check(commits)
        self.assertEqual(0, status)

    def test_variant_b_ai_author_and_human_coauthor_pass(self) -> None:
        """Variant B: AI Author with human Co-Author and AI line satisfies the contract."""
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

    def test_variant_a_with_ai_coauthor_fails(self) -> None:
        """Variant A must not credit an AI tool as Co-Author."""
        commits = [(
            "Example Developer",
            "dev@example.com",
            "feat(scope): add endpoint\n\nCo-Authored-By: Mistral Vibe <vibe@mistral.ai>\nAssisted-by: example-model-1-0",
        )]
        status, _ = self.run_check(commits)
        self.assertEqual(1, status)

    def test_variant_a_with_ai_line_fails(self) -> None:
        """Variant A must not have both Assisted-by and AI lines."""
        commits = [(
            "Example Developer",
            "dev@example.com",
            "feat(scope): add endpoint\n\nAssisted-by: example-model-1-0\nAI: example-model-1-0",
        )]
        status, _ = self.run_check(commits)
        self.assertEqual(1, status)

    def test_variant_b_without_ai_line_fails(self) -> None:
        """Variant B (AI Author) requires an AI: model line."""
        commits = [(
            "Mistral Vibe",
            "vibe@mistral.ai",
            "feat(scope): add endpoint\n\nCo-Authored-By: Example Developer <dev@example.com>",
        )]
        status, _ = self.run_check(commits)
        self.assertEqual(1, status)

    def test_variant_b_without_human_coauthor_fails(self) -> None:
        """Variant B (AI Author) requires a human Co-Authored-By trailer."""
        commits = [(
            "Mistral Vibe",
            "vibe@mistral.ai",
            "feat(scope): add endpoint\n\nAI: example-model-1-0",
        )]
        status, _ = self.run_check(commits)
        self.assertEqual(1, status)

    def test_variant_b_with_assisted_by_fails(self) -> None:
        """Variant B (AI Author) must not use Assisted-by (Variant A format)."""
        commits = [(
            "Mistral Vibe",
            "vibe@mistral.ai",
            "feat(scope): add endpoint\n\nCo-Authored-By: Example Developer <dev@example.com>\nAssisted-by: example-model-1-0",
        )]
        status, _ = self.run_check(commits)
        self.assertEqual(1, status)

    def test_ai_line_with_human_author_fails(self) -> None:
        """AI: line (Variant B) requires AI tool as Author, not human."""
        commits = [(
            "Example Developer",
            "dev@example.com",
            "feat(scope): add endpoint\n\nAI: example-model-1-0",
        )]
        status, _ = self.run_check(commits)
        self.assertEqual(1, status)

    def test_legacy_ai_coauthor_without_model_line_fails(self) -> None:
        """Legacy format: AI Co-Author without Assisted-by or AI line fails."""
        commits = [(
            "Example Developer",
            "dev@example.com",
            "feat(scope): add endpoint\n\nCo-Authored-By: Mistral Vibe <vibe@mistral.ai>",
        )]
        status, _ = self.run_check(commits)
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


if __name__ == "__main__":
    unittest.main()
