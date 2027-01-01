# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Contract tests for EG-COD-51 productive code coverage scope classification.

These fixtures verify that the coverage workflow configuration measures only
productive source code and excludes accompanying code.
"""

from pathlib import Path
import unittest

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


class ProductiveCoverageScopeTests(unittest.TestCase):
    """Verify EG-COD-51 productive-only coverage measurement scope."""

    def setUp(self) -> None:
        """Load the EG workflow for inspection."""
        workflow = REPOSITORY_ROOT / ".github" / "workflows" / "eg-pipeline.yml"
        self.workflow_content = workflow.read_text(encoding="utf-8")

    def test_coverage_source_is_productive_scope(self) -> None:
        """CV-02: Coverage measures .github/workflows/tools/ as productive source."""
        self.assertIn("--source='.github/workflows/tools'", self.workflow_content)

    def test_coverage_excludes_accompanying_code(self) -> None:
        """CV-03: Coverage does not use --source=. (which would include tests, CI, etc.)."""
        # The old pattern --source=. should not be present in the coverage job
        self.assertNotIn("coverage run --source=. ", self.workflow_content)
        self.assertNotIn("coverage run --source=. -m", self.workflow_content)
        self.assertNotIn("coverage run --source=.", self.workflow_content)

    def test_floor_is_80_percent(self) -> None:
        """CV-04: The 80% floor is enforced on productive code."""
        self.assertIn("--fail-under=80", self.workflow_content)

    def test_coverage_job_name_reflects_productive_scope(self) -> None:
        """CV-05: The coverage job name reflects the productive-code scope."""
        self.assertIn("COD-51: productive code coverage meets floor", self.workflow_content)

    def test_rule_title_updated(self) -> None:
        """CV-01: EG-COD-51 rule has the new title."""
        rule_file = REPOSITORY_ROOT / "rules" / "EG-COD-51.md"
        content = rule_file.read_text(encoding="utf-8")
        self.assertIn("title: Productive code coverage is at least 80 percent", content)
        self.assertIn("# Productive code coverage is at least 80 percent", content)

    def test_rule_defines_productive_and_accompanying(self) -> None:
        """CV-01: EG-COD-51 defines productive and accompanying code categories."""
        rule_file = REPOSITORY_ROOT / "rules" / "EG-COD-51.md"
        content = rule_file.read_text(encoding="utf-8")
        self.assertIn("## Definitions", content)
        self.assertIn("**Productive source code**", content)
        self.assertIn("**Accompanying code**", content)
        self.assertIn("80 percent", content)

    def test_rule_last_change_marker_updated(self) -> None:
        """CV-06: EG-COD-51 last-change marker is bumped to 2.2.0-dev.0."""
        rule_file = REPOSITORY_ROOT / "rules" / "EG-COD-51.md"
        content = rule_file.read_text(encoding="utf-8")
        self.assertIn("last-change: 2.2.0-dev.0", content)

    def test_rule_references_updated(self) -> None:
        """CV-06: EG-COD-52 references the new EG-COD-51 title (EG-COD-50 removed, #227)."""
        for rule_id in ["EG-COD-52"]:
            rule_file = REPOSITORY_ROOT / "rules" / f"{rule_id}.md"
            content = rule_file.read_text(encoding="utf-8")
            self.assertIn(
                "EG-COD-51 (Productive code coverage is at least 80 percent)",
                content,
                f"{rule_id} should reference the new EG-COD-51 title",
            )
            self.assertNotIn(
                "EG-COD-51 (Code coverage is at least 80 percent)",
                content,
                f"{rule_id} should not reference the old EG-COD-51 title",
            )

    def test_changelog_entry_added(self) -> None:
        """CV-06: CHANGELOG.md Unreleased section links #208."""
        changelog = REPOSITORY_ROOT / "CHANGELOG.md"
        content = changelog.read_text(encoding="utf-8")
        self.assertIn("#208", content)
        self.assertIn("EG-COD-51: limit coverage measurement to productive code", content)

    def test_template_todo_wording_updated(self) -> None:
        """CV-07: Template TODO wording names productive-code coverage."""
        template = REPOSITORY_ROOT / "template" / ".github" / "workflows" / "eg-pipeline.yml"
        content = template.read_text(encoding="utf-8")
        self.assertIn("productive code coverage floor 80", content)
        # Should not have the old wording
        self.assertNotIn("pytest with coverage floor 80 (blocking, EG-COD-51)", content)

    def test_rule_index_regenerated(self) -> None:
        """CV-06: rules/index.md contains the new EG-COD-51 title."""
        index = REPOSITORY_ROOT / "rules" / "index.md"
        content = index.read_text(encoding="utf-8")
        self.assertIn("EG-COD-51 — Productive code coverage is at least 80 percent", content)
        self.assertNotIn("EG-COD-51 — Code coverage is at least 80 percent", content)


if __name__ == "__main__":
    unittest.main()
