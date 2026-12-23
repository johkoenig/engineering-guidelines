# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Tests for the rule index generator (EG-DOC-10, ADR-0002)."""

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import generate_rule_index

RULE_TEMPLATE = """---
id: {rule_id}
title: {title}
enforcement: {enforcement}
binding: MUST
last-change: {last_change}
---

<!-- SPDX-License-Identifier: MIT -->

# {title}

Body.
"""


def write_rule(directory: Path, rule_id: str, title: str, enforcement: str, last_change: str = "2026-12-23",
               extra_fields: str = "") -> None:
    """Write one synthetic rule file into the given directory."""
    content = RULE_TEMPLATE.format(rule_id=rule_id, title=title, enforcement=enforcement, last_change=last_change)
    if extra_fields:
        content = content.replace("last-change:", extra_fields + "last-change:")
    (directory / f"{rule_id}.md").write_text(content, encoding="utf-8")


class ParseTests(unittest.TestCase):
    """Frontmatter parsing validates the ADR-0002 metadata form."""

    def test_parse_rule_derives_subject_from_prefix(self) -> None:
        """All fields are returned; the subject comes from the ID prefix."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "EG-DOC-10.md"
            write_rule(Path(directory), "EG-DOC-10", "One location", "review")
            self.assertEqual(
                ("EG-DOC-10", "One location", "docs", "review", "MUST", "2026-12-23"),
                generate_rule_index.parse_rule(path),
            )

    def test_parse_rule_rejects_stored_subject(self) -> None:
        """A stored subject field is rejected: it is derivable (ADR-0002)."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "EG-COD-10.md"
            write_rule(Path(directory), "EG-COD-10", "Clear layers", "pipeline", extra_fields="subject: code\n")
            with self.assertRaises(ValueError):
                generate_rule_index.parse_rule(path)

    def test_parse_rule_rejects_unknown_prefix(self) -> None:
        """An ID prefix outside the five subjects is a hard error."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "EG-XXX-10.md"
            write_rule(Path(directory), "EG-XXX-10", "Unknown", "pipeline")
            with self.assertRaises(ValueError):
                generate_rule_index.parse_rule(path)

    def test_parse_rule_rejects_bad_and_future_dates(self) -> None:
        """Malformed and future last-change dates are hard errors."""
        with tempfile.TemporaryDirectory() as directory:
            for bad in ("23.12.2026", "2026-13-01", "2999-01-01"):
                with self.subTest(bad=bad):
                    path = Path(directory) / "EG-COD-10.md"
                    write_rule(Path(directory), "EG-COD-10", "Clear layers", "pipeline", last_change=bad)
                    with self.assertRaises(ValueError):
                        generate_rule_index.parse_rule(path)

    def test_parse_rule_rejects_missing_frontmatter(self) -> None:
        """A rule file without frontmatter is a hard error."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "EG-COD-10.md"
            path.write_text("# No frontmatter\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                generate_rule_index.parse_rule(path)


class RenderTests(unittest.TestCase):
    """The index groups by subject and enforcement and sorts by last change."""

    def test_render_groups_links_and_date_order(self) -> None:
        """Both group views link every rule; the date view sorts newest first."""
        rules = [
            ("EG-COD-10", "Clear layers", "code", "pipeline", "MUST", "2026-12-23"),
            ("EG-COD-12", "Descriptive names", "code", "review", "SHOULD", "2026-01-15"),
            ("EG-DOC-10", "One location", "docs", "review", "MUST", "2026-06-30"),
        ]
        text = generate_rule_index.render(rules)
        self.assertIn("### code (2)", text)
        self.assertIn("### docs (1)", text)
        self.assertIn("### pipeline (1)", text)
        self.assertIn("### review (2)", text)
        self.assertIn("## By last change", text)
        self.assertIn("- [EG-COD-10 — Clear layers](EG-COD-10.md)", text)
        date_view = text.split("## By last change")[1]
        self.assertLess(date_view.index("2026-12-23"), date_view.index("2026-06-30"))
        self.assertLess(date_view.index("2026-06-30"), date_view.index("2026-01-15"))
        self.assertIn("- 2026-12-23 · [EG-COD-10 — Clear layers](EG-COD-10.md)", date_view)


class MainTests(unittest.TestCase):
    """main() writes the index and --check detects staleness."""

    def test_write_then_check_roundtrip(self) -> None:
        """A fresh index passes --check; a stale one fails."""
        with tempfile.TemporaryDirectory() as directory:
            rules_dir = Path(directory) / "rules"
            rules_dir.mkdir()
            write_rule(rules_dir, "EG-COD-10", "Clear layers", "pipeline")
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
                write_rule(rules_dir, "EG-DOC-10", "One location", "review")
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
