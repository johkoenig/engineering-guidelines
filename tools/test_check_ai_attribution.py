# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Tests for the AI attribution check (EG-DEV-40)."""

import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import check_ai_attribution

HUMAN = ("Jane Developer", "jane@example.com")
AI = ("Mistral Vibe", "vibe@mistral.ai")


def run_check(commits):
    """Run main() against fabricated commits and return (exit code, output)."""
    with patch.object(check_ai_attribution, "get_commits", return_value=commits), \
         patch.object(sys, "argv", ["check_ai_attribution.py", "base", "head"]), \
         redirect_stdout(io.StringIO()) as out:
        code = check_ai_attribution.main()
    return code, out.getvalue()


class AiAttributionTests(unittest.TestCase):
    """Cover the DEV-40 disclosure form and its failure modes."""

    def test_plain_human_commit_passes(self) -> None:
        code, _ = run_check([(*HUMAN, "fix(core): repair parsing")])
        self.assertEqual(0, code)

    def test_dev40_form_passes(self) -> None:
        """Human author, AI co-author trailer, and one AI: <model> line."""
        msg = ("feat(api): add endpoint\n\n"
               "Co-Authored-By: Mistral Vibe <vibe@mistral.ai>\n"
               "AI: mistral-large-4-0")
        code, _ = run_check([(*HUMAN, msg)])
        self.assertEqual(0, code)

    def test_ai_involvement_without_model_line_fails(self) -> None:
        msg = "feat(api): add endpoint\n\nCo-Authored-By: Mistral Vibe <vibe@mistral.ai>"
        code, out = run_check([(*HUMAN, msg)])
        self.assertEqual(1, code)
        self.assertIn("AI: <model>", out)

    def test_assisted_by_line_is_retired(self) -> None:
        msg = "fix(core): repair parsing\n\nAssisted-by: mistral-large-4-0"
        code, out = run_check([(*HUMAN, msg)])
        self.assertEqual(1, code)
        self.assertIn("retired", out)

    def test_model_line_without_ai_coauthor_fails(self) -> None:
        msg = "fix(core): repair parsing\n\nAI: mistral-large-4-0"
        code, out = run_check([(*HUMAN, msg)])
        self.assertEqual(1, code)
        self.assertIn("Co-Authored-By", out)

    def test_ai_author_without_human_operator_fails(self) -> None:
        msg = "feat(api): add endpoint\n\nAI: mistral-large-4-0"
        code, out = run_check([(*AI, msg)])
        self.assertEqual(1, code)
        self.assertIn("operator", out)

    def test_ai_author_with_human_coauthor_and_model_passes(self) -> None:
        msg = ("feat(api): add endpoint\n\n"
               "Co-Authored-By: Jane Developer <jane@example.com>\n"
               "AI: mistral-large-4-0")
        code, _ = run_check([(*AI, msg)])
        self.assertEqual(0, code)


if __name__ == "__main__":
    unittest.main()
