# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Tests for .github/workflows/tools/stamp_release_markers.py (ADR-0002 release stamping)."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import support  # noqa: F401  # puts .github/workflows/tools on sys.path for tool imports
import stamp_release_markers as stamp

RULE_TEMPLATE = """---
id: {rule_id}
title: {title}
enforcement: pipeline
binding: MUST
last-change: {marker}
---

# {title}

Rationale sentence.
"""


def rule_text(rule_id: str, marker: str, title: str = "T") -> str:
    """Return a minimal valid rule file content with the given marker.

    Args:
        rule_id (str): Rule ID for the frontmatter.
        marker (str): last-change version marker for the frontmatter.
        title (str): Rule title for the frontmatter and the heading.

    Returns:
        str: Content of a minimal valid rule file.
    """
    return RULE_TEMPLATE.format(rule_id=rule_id, title=title, marker=marker)


class StampTextTests(unittest.TestCase):
    """stamp_text replaces prerelease markers unconditionally."""

    def test_dev_marker_stamped(self) -> None:
        new_text, changed = stamp.stamp_text(rule_text("EG-COD-10", "2.0.0-dev.0"), "2.0.0")
        self.assertTrue(changed)
        self.assertIn("last-change: 2.0.0\n", new_text)
        self.assertNotIn("dev", new_text)

    def test_alpha_and_rc_markers_stamped(self) -> None:
        for marker in ("2.0.0-alpha.1", "2.0.0-rc.2"):
            new_text, changed = stamp.stamp_text(rule_text("EG-COD-10", marker), "2.0.0")
            self.assertTrue(changed)
            self.assertIn("last-change: 2.0.0\n", new_text)

    def test_higher_dev_marker_stamped_without_comparison(self) -> None:
        # Owner requirement: stamp even when the dev marker sorts higher than
        # the release version; no semver gate applies.
        new_text, changed = stamp.stamp_text(rule_text("EG-COD-10", "2.1.0-dev.0"), "2.0.0")
        self.assertTrue(changed)
        self.assertIn("last-change: 2.0.0\n", new_text)

    def test_plain_release_marker_untouched(self) -> None:
        text = rule_text("EG-COD-10", "1.3.0")
        new_text, changed = stamp.stamp_text(text, "2.0.0")
        self.assertFalse(changed)
        self.assertEqual(new_text, text)

    def test_marker_equal_to_release_untouched(self) -> None:
        text = rule_text("EG-COD-10", "2.0.0")
        new_text, changed = stamp.stamp_text(text, "2.0.0")
        self.assertFalse(changed)
        self.assertEqual(new_text, text)

    def test_missing_marker_fails(self) -> None:
        with self.assertRaises(ValueError):
            stamp.stamp_text("---\nid: EG-COD-10\n---\n", "2.0.0")

    def test_garbage_marker_fails(self) -> None:
        with self.assertRaises(ValueError):
            stamp.stamp_text(rule_text("EG-COD-10", "2026-12-23"), "2.0.0")

    def test_only_marker_line_changes(self) -> None:
        text = rule_text("EG-COD-10", "2.0.0-dev.0")
        new_text, _ = stamp.stamp_text(text, "2.0.0")
        self.assertEqual(new_text.replace("last-change: 2.0.0\n", "last-change: 2.0.0-dev.0\n"), text)


class StampRulesTests(unittest.TestCase):
    """stamp_rules stamps the rules directory and refreshes the index."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.rules_dir = self.root / "rules"
        self.rules_dir.mkdir()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def write_rule(self, rule_id: str, marker: str) -> None:
        """Write one rule file with the given marker into the temporary rules directory.

        Args:
            rule_id (str): Rule ID, also used as the file name.
            marker (str): last-change version marker for the frontmatter.
        """
        (self.rules_dir / f"{rule_id}.md").write_text(rule_text(rule_id, marker), encoding="utf-8")

    def test_stamps_prerelease_and_keeps_plain_markers(self) -> None:
        self.write_rule("EG-COD-10", "2.0.0-dev.0")
        self.write_rule("EG-COD-20", "1.3.0")
        self.write_rule("EG-DOC-10", "2.0.0-rc.1")
        stamped = stamp.stamp_rules(self.root, "2.0.0")
        self.assertEqual(stamped, ["EG-COD-10.md", "EG-DOC-10.md"])
        self.assertIn("last-change: 2.0.0\n", (self.rules_dir / "EG-COD-10.md").read_text(encoding="utf-8"))
        self.assertIn("last-change: 1.3.0\n", (self.rules_dir / "EG-COD-20.md").read_text(encoding="utf-8"))
        self.assertIn("last-change: 2.0.0\n", (self.rules_dir / "EG-DOC-10.md").read_text(encoding="utf-8"))

    def test_index_refreshed_with_stamped_markers(self) -> None:
        self.write_rule("EG-COD-10", "2.0.0-dev.0")
        stamp.stamp_rules(self.root, "2.0.0")
        index = (self.rules_dir / "index.md").read_text(encoding="utf-8")
        self.assertIn("2.0.0 · [EG-COD-10", index)
        self.assertNotIn("dev", index)

    def test_idempotent(self) -> None:
        self.write_rule("EG-COD-10", "2.0.0-dev.0")
        stamp.stamp_rules(self.root, "2.0.0")
        self.assertEqual(stamp.stamp_rules(self.root, "2.0.0"), [])

    def test_invalid_marker_fails(self) -> None:
        self.write_rule("EG-COD-10", "2.0.0-dev.0")
        self.write_rule("EG-COD-20", "garbage")
        with self.assertRaises(ValueError):
            stamp.stamp_rules(self.root, "2.0.0")


class MainTests(unittest.TestCase):
    """main guards on a plain release version and stamps the working tree."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "rules").mkdir()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_main(self) -> tuple[int, str]:
        """Run stamp.main() against the temporary repository root.

        Returns:
            tuple[int, str]: Exit code and captured stdout of the run.
        """
        buffer = io.StringIO()
        with mock.patch.object(stamp, "REPO_ROOT", self.root), redirect_stdout(buffer):
            code = stamp.main()
        return code, buffer.getvalue()

    def test_dev_version_refused(self) -> None:
        (self.root / ".eg.yaml").write_text("guidelines_version: 2.0.0-dev.0\n", encoding="utf-8")
        code, out = self.run_main()
        self.assertEqual(code, 2)
        self.assertIn("not a release version", out)

    def test_missing_version_file_refused(self) -> None:
        code, out = self.run_main()
        self.assertEqual(code, 2)
        self.assertIn("ERROR", out)

    def test_release_version_stamps(self) -> None:
        (self.root / ".eg.yaml").write_text("guidelines_version: 2.0.0\n", encoding="utf-8")
        (self.root / "rules" / "EG-COD-10.md").write_text(rule_text("EG-COD-10", "2.0.0-dev.0"), encoding="utf-8")
        code, out = self.run_main()
        self.assertEqual(code, 0)
        self.assertIn("Stamped 1 rule marker(s) to 2.0.0", out)
        self.assertIn("last-change: 2.0.0\n", (self.root / "rules" / "EG-COD-10.md").read_text(encoding="utf-8"))

    def test_nothing_to_stamp(self) -> None:
        (self.root / ".eg.yaml").write_text("guidelines_version: 2.0.0\n", encoding="utf-8")
        (self.root / "rules" / "EG-COD-10.md").write_text(rule_text("EG-COD-10", "1.3.0"), encoding="utf-8")
        code, out = self.run_main()
        self.assertEqual(code, 0)
        self.assertIn("Stamped 0 rule marker(s)", out)


if __name__ == "__main__":
    unittest.main()
