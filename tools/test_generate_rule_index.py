# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Tests for the rule index generator (EG-DOC-10)."""

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import generate_rule_index

RULE_TEMPLATE = """---
id: {rule_id}
title: {title}
subject: {subject}
enforcement: {enforcement}
binding: MUST
---

<!-- SPDX-License-Identifier: MIT -->

# {title}

Body.
"""


def write_rule(directory: Path, rule_id: str, title: str, subject: str, enforcement: str) -> None:
    """Write one synthetic rule file into the given directory."""
    (directory / f"{rule_id}.md").write_text(
        RULE_TEMPLATE.format(rule_id=rule_id, title=title, subject=subject, enforcement=enforcement),
        encoding="utf-8",
    )


class ParseTests(unittest.TestCase):
    """Frontmatter parsing reads all five fields."""

    def test_parse_rule_reads_frontmatter(self) -> None:
        """All five frontmatter fields are returned in order."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "EG-COD-10.md"
            write_rule(Path(directory), "EG-COD-10", "Clear layers", "code", "pipeline")
            self.assertEqual(
                ("EG-COD-10", "Clear layers", "code", "pipeline", "MUST"),
                generate_rule_index.parse_rule(path),
            )

    def test_parse_rule_rejects_missing_frontmatter(self) -> None:
        """A rule file without frontmatter is a hard error."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "EG-COD-10.md"
            path.write_text("# No frontmatter\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                generate_rule_index.parse_rule(path)


class RenderTests(unittest.TestCase):
    """The index groups by subject and enforcement with links and titles only."""

    def test_render_groups_and_links(self) -> None:
        """Both views list every rule once per group with a relative link."""
        rules = [
            ("EG-COD-10", "Clear layers", "code", "pipeline", "MUST"),
            ("EG-COD-12", "Descriptive names", "code", "review", "SHOULD"),
            ("EG-DOC-10", "One location", "docs", "review", "MUST"),
        ]
        text = generate_rule_index.render(rules)
        self.assertIn("### code (2)", text)
        self.assertIn("### docs (1)", text)
        self.assertIn("### pipeline (1)", text)
        self.assertIn("### review (2)", text)
        self.assertIn("- [EG-COD-10 — Clear layers](EG-COD-10.md)", text)
        self.assertEqual(2, text.count("[EG-COD-10 — Clear layers](EG-COD-10.md)"))


class MainTests(unittest.TestCase):
    """main() writes the index and --check detects staleness."""

    def test_write_then_check_roundtrip(self) -> None:
        """A fresh index passes --check; a stale one fails."""
        with tempfile.TemporaryDirectory() as directory:
            rules_dir = Path(directory) / "rules"
            rules_dir.mkdir()
            write_rule(rules_dir, "EG-COD-10", "Clear layers", "code", "pipeline")
            index = rules_dir / "index.md"
            with (
                mock.patch.object(generate_rule_index, "RULES_DIR", rules_dir),
                mock.patch.object(generate_rule_index, "INDEX", index),
                mock.patch.object(sys, "argv", ["generate_rule_index.py"]),
            ):
                self.assertEqual(0, generate_rule_index.main())
                self.assertTrue(index.exists())
            with (
                mock.patch.object(generate_rule_index, "RULES_DIR", rules_dir),
                mock.patch.object(generate_rule_index, "INDEX", index),
                mock.patch.object(sys, "argv", ["generate_rule_index.py", "--check"]),
            ):
                self.assertEqual(0, generate_rule_index.main())
                write_rule(rules_dir, "EG-DOC-10", "One location", "docs", "review")
                self.assertEqual(1, generate_rule_index.main())

    def test_no_rules_is_not_a_pass(self) -> None:
        """An empty rules directory reports SKIP instead of success (EG-COD-54)."""
        with tempfile.TemporaryDirectory() as directory:
            with (
                mock.patch.object(generate_rule_index, "RULES_DIR", Path(directory)),
                mock.patch.object(sys, "argv", ["generate_rule_index.py"]),
            ):
                self.assertEqual(2, generate_rule_index.main())


class RepositoryTests(unittest.TestCase):
    """The repository's own rule catalog and index are consistent."""

    def test_rule_catalog_is_complete_and_index_fresh(self) -> None:
        """54 rules exist and the committed index matches them (EG-DOC-10)."""
        rules = [generate_rule_index.parse_rule(path) for path in sorted(generate_rule_index.RULES_DIR.glob("EG-*.md"))]
        self.assertEqual(54, len(rules))
        ids = [rule[0] for rule in rules]
        self.assertEqual(len(ids), len(set(ids)))
        with mock.patch.object(sys, "argv", ["generate_rule_index.py", "--check"]):
            self.assertEqual(0, generate_rule_index.main())


if __name__ == "__main__":
    unittest.main()
