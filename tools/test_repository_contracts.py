# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Repository-contract tests for issue metadata and branch enforcement."""

from pathlib import Path
import unittest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def read_frontmatter(path: Path) -> dict[str, str]:
    """Read simple scalar frontmatter fields from an issue template."""
    parts = path.read_text(encoding="utf-8").split("---", 2)
    if len(parts) != 3:
        raise ValueError(f"Invalid frontmatter: {path}")
    fields = {}
    for line in parts[1].splitlines():
        if ": " in line:
            key, value = line.split(": ", 1)
            fields[key] = value
    return fields


class RepositoryContractTests(unittest.TestCase):
    """Keep templates, workflows, and CI aligned with the metadata rules."""

    def test_issue_templates_set_native_types_and_labels(self) -> None:
        """Root and template copies declare the expected independent metadata."""
        expected = {
            "bug_report.md": ("Bug", "[bug]"),
            "feature_request.md": ("Feature", "[enhancement]"),
            "documentation_task.md": ("Task", "[documentation]"),
        }
        directories = (
            REPOSITORY_ROOT / ".github" / "ISSUE_TEMPLATE",
            REPOSITORY_ROOT / "template" / ".github" / "ISSUE_TEMPLATE",
        )
        for directory in directories:
            for filename, (issue_type, labels) in expected.items():
                with self.subTest(directory=directory, filename=filename):
                    fields = read_frontmatter(directory / filename)
                    self.assertEqual(issue_type, fields.get("type"))
                    self.assertEqual(labels, fields.get("labels"))

    def test_metadata_workflow_covers_type_and_label_changes(self) -> None:
        """Issue triage and PR metadata validation cover the relevant events."""
        issue_workflow = (REPOSITORY_ROOT / ".github" / "workflows" / "issue.yaml").read_text(encoding="utf-8")
        self.assertIn("types: [opened, edited, labeled, unlabeled, typed, untyped]", issue_workflow)
        self.assertIn("run: python3 tools/issue_triage_bot.py", issue_workflow)
        self.assertIn("TRIAGE_DELAY_SECONDS", issue_workflow)
        self.assertIn("issue-triage-", issue_workflow)
        root_ci = (REPOSITORY_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        self.assertIn("run: python3 tools/check_issue_metadata.py", root_ci)
        # Template mirrors the same two-workflow architecture.
        template_issue = (
            REPOSITORY_ROOT / "template" / ".github" / "workflows" / "issue.yaml"
        ).read_text(encoding="utf-8")
        self.assertIn("types: [opened, edited, labeled, unlabeled, typed, untyped]", template_issue)
        self.assertIn("run: python3 tools/issue_triage_bot.py", template_issue)
        self.assertIn("TRIAGE_DELAY_SECONDS", template_issue)
        template_ci = (
            REPOSITORY_ROOT / "template" / ".github" / "workflows" / "ci.yml"
        ).read_text(encoding="utf-8")
        self.assertIn("run: python3 tools/check_issue_metadata.py", template_ci)

    def test_ci_runs_branch_and_tool_checks(self) -> None:
        """Root and template CI execute the branch check; root CI runs tool tests."""
        root_ci = (REPOSITORY_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        template_ci = (REPOSITORY_ROOT / "template" / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        self.assertIn("python3 tools/check_branch_name.py", root_ci)
        self.assertIn("python3 tools/check_branch_name.py", template_ci)
        self.assertIn("python3 -m unittest discover -s tools -p 'test_*.py'", root_ci)


if __name__ == "__main__":
    unittest.main()
