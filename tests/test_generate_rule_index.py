# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Tests for .github/workflows/tools/generate_rule_index.py (version markers, ADR-0002)."""

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

import support  # noqa: F401  # puts .github/workflows/tools on sys.path for tool imports
import generate_rule_index as gen
import rule_metadata

RULE_TEMPLATE = """---
id: {rule_id}
title: {title}
enforcement: {enforcement}
binding: {binding}
last-change: {marker}
---

# {title}

Rationale sentence. More detail.
"""


def write_rule(directory: Path, rule_id: str, title: str, marker: str = "2.0.0-dev.0", enforcement: str = "pipeline", binding: str = "MUST") -> Path:
    """Write one rule file into directory and return its path.

    Args:
        directory (Path): Directory the rule file is written into.
        rule_id (str): Rule ID, also used as the file name.
        title (str): Rule title for the frontmatter and the heading.
        marker (str): last-change version marker for the frontmatter.
        enforcement (str): Enforcement value for the frontmatter.
        binding (str): Binding value for the frontmatter.

    Returns:
        Path: Path of the written rule file.
    """
    path = directory / f"{rule_id}.md"
    path.write_text(RULE_TEMPLATE.format(rule_id=rule_id, title=title, marker=marker, enforcement=enforcement, binding=binding), encoding="utf-8")
    return path


class ParseRuleTests(unittest.TestCase):
    """parse_rule validates fields, ID, subject derivation, and markers."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_valid_rule(self) -> None:
        path = write_rule(self.dir, "EG-COD-10", "Code is fully documented")
        rule = gen.parse_rule(path, "2.0.0-dev.0")
        self.assertEqual(rule, ("EG-COD-10", "Code is fully documented", "code", "pipeline", "MUST", "2.0.0-dev.0"))

    def test_subject_derived_from_prefix(self) -> None:
        for prefix, subject in (("DOC", "docs"), ("DEV", "dev"), ("SEC", "sec"), ("LAW", "law")):
            path = write_rule(self.dir, f"EG-{prefix}-10", "T")
            self.assertEqual(gen.parse_rule(path, "2.0.0-dev.0")[2], subject)

    def test_missing_frontmatter(self) -> None:
        path = self.dir / "EG-COD-10.md"
        path.write_text("# No frontmatter\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            gen.parse_rule(path, "2.0.0-dev.0")

    def test_wrong_field_set(self) -> None:
        path = self.dir / "EG-COD-10.md"
        path.write_text(RULE_TEMPLATE.format(rule_id="EG-COD-10", title="T", marker="2.0.0-dev.0", enforcement="pipeline", binding="MUST") + "subject: code\n", encoding="utf-8")
        # subject added AFTER frontmatter is body text; instead craft wrong frontmatter
        text = RULE_TEMPLATE.format(rule_id="EG-COD-10", title="T", marker="2.0.0-dev.0", enforcement="pipeline", binding="MUST")
        text = text.replace("last-change: 2.0.0-dev.0", "last-change: 2.0.0-dev.0\nsubject: code")
        path.write_text(text, encoding="utf-8")
        with self.assertRaises(ValueError):
            gen.parse_rule(path, "2.0.0-dev.0")

    def test_invalid_enforcement(self) -> None:
        path = write_rule(self.dir, "EG-COD-10", "T", enforcement="prevention")
        with self.assertRaises(ValueError):
            gen.parse_rule(path, "2.0.0-dev.0")

    def test_repo_config_enforcement_is_accepted(self) -> None:
        path = write_rule(self.dir, "EG-DEV-22", "T", enforcement="repo-config")
        self.assertEqual("repo-config", gen.parse_rule(path, "2.0.0-dev.0")[3])

    def test_invalid_binding(self) -> None:
        path = write_rule(self.dir, "EG-COD-10", "T", binding="SHALL")
        with self.assertRaises(ValueError):
            gen.parse_rule(path, "2.0.0-dev.0")

    def test_current_dev_marker_accepted(self) -> None:
        path = write_rule(self.dir, "EG-COD-10", "T", marker="2.0.0-dev.0")
        gen.parse_rule(path, "2.0.0-dev.0")  # no error

    def test_older_release_marker_accepted(self) -> None:
        path = write_rule(self.dir, "EG-COD-10", "T", marker="1.3.0")
        self.assertEqual(gen.parse_rule(path, "2.0.0-dev.0")[5], "1.3.0")

    def test_stale_dev_marker_rejected(self) -> None:
        path = write_rule(self.dir, "EG-COD-10", "T", marker="2.0.0-dev.1")
        with self.assertRaises(ValueError):
            gen.parse_rule(path, "2.0.0-dev.0")

    def test_future_release_marker_rejected(self) -> None:
        path = write_rule(self.dir, "EG-COD-10", "T", marker="2.0.0")
        with self.assertRaises(ValueError):
            gen.parse_rule(path, "2.0.0-dev.0")

    def test_date_string_rejected(self) -> None:
        path = write_rule(self.dir, "EG-COD-10", "T", marker="2026-12-23")
        with self.assertRaises(ValueError):
            gen.parse_rule(path, "2.0.0-dev.0")

    def test_bare_dev_rejected(self) -> None:
        path = write_rule(self.dir, "EG-COD-10", "T", marker="dev")
        with self.assertRaises(ValueError):
            gen.parse_rule(path, "2.0.0-dev.0")


class RenderTests(unittest.TestCase):
    """render produces subject, enforcement, and last-change views."""

    def rules(self) -> list[tuple[str, str, str, str, str, str]]:
        """Return sample parsed-rule tuples covering two subjects and two enforcements.

        Returns:
            list[tuple[str, str, str, str, str, str]]: Sample (id, title, subject, enforcement, binding, marker) tuples.
        """
        return [
            ("EG-COD-10", "Doc", "code", "pipeline", "MUST", "2.0.0-dev.0"),
            ("EG-COD-20", "Types", "code", "pipeline", "MUST", "1.3.0"),
            ("EG-DOC-10", "SSOT", "docs", "review", "SHOULD", "1.2.0"),
        ]

    def test_views_and_links(self) -> None:
        out = gen.render(self.rules())
        self.assertIn("## By subject", out)
        self.assertIn("### code (2)", out)
        self.assertIn("### docs (1)", out)
        self.assertIn("## By enforcement", out)
        self.assertIn("### pipeline (2)", out)
        self.assertIn("### review (1)", out)
        self.assertIn("## By last change", out)
        self.assertIn("[EG-COD-10 — Doc](EG-COD-10.md)", out)

    def test_enforcement_view_orders_by_value(self) -> None:
        """Enforcement groups are listed by value: repo-config, pipeline, review."""
        rules = self.rules() + [("EG-DEV-20", "Branches", "dev", "repo-config", "MUST", "2.0.0-dev.0")]
        view = gen.render(rules).split("## By enforcement")[1].split("## By last change")[0]
        self.assertLess(view.index("### repo-config"), view.index("### pipeline"))
        self.assertLess(view.index("### pipeline"), view.index("### review"))

    def test_last_change_ordering_newest_first(self) -> None:
        out = gen.render(self.rules())
        view = out.split("## By last change")[1]
        self.assertLess(view.index("2.0.0-dev.0"), view.index("1.3.0"))
        self.assertLess(view.index("1.3.0"), view.index("1.2.0"))

    def test_marker_shown_in_last_change_view(self) -> None:
        out = gen.render(self.rules())
        self.assertIn("- 2.0.0-dev.0 · [EG-COD-10 — Doc](EG-COD-10.md)", out)

    def test_release_outranks_prerelease_of_same_version(self) -> None:
        rules = [
            ("EG-COD-10", "A", "code", "pipeline", "MUST", "2.0.0-dev.0"),
            ("EG-COD-20", "B", "code", "pipeline", "MUST", "2.0.0"),
        ]
        view = gen.render(rules).split("## By last change")[1]
        self.assertLess(view.index("2.0.0 ·"), view.index("2.0.0-dev.0 ·"))

    def test_numeric_prerelease_identifiers_order_numerically(self) -> None:
        """The newest-first last-change view orders dev.10 before dev.2 (SemVer precedence)."""
        rules = [
            ("EG-COD-10", "A", "code", "pipeline", "MUST", "2.1.0-dev.2"),
            ("EG-COD-20", "B", "code", "pipeline", "MUST", "2.1.0-dev.10"),
        ]
        view = gen.render(rules).split("## By last change")[1]
        self.assertLess(view.index("2.1.0-dev.10 ·"), view.index("2.1.0-dev.2 ·"))

    def test_header_notes_generated_and_ssot(self) -> None:
        out = gen.render(self.rules())
        self.assertIn("do not edit by hand", out)
        self.assertIn("single source of truth", out)

    def test_header_links_glossary(self) -> None:
        out = gen.render(self.rules())
        self.assertIn("[glossary](../docs/glossary.md)", out)


class MainTests(unittest.TestCase):
    """main writes the index, --check verifies freshness."""

    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.rules_dir = self.root / "rules"
        self.rules_dir.mkdir()
        (self.root / ".eg.yaml").write_text("guidelines_version: 2.0.0-dev.0\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_main(self, argv: list[str]) -> tuple[int, str]:
        """Run gen.main() against the temporary repository root.

        Args:
            argv (list[str]): Command-line arguments after the script name.

        Returns:
            tuple[int, str]: Exit code and captured stdout of the run.
        """
        buffer = io.StringIO()
        with mock.patch.object(gen, "REPO_ROOT", self.root), mock.patch.object(gen, "RULES_DIR", self.rules_dir), mock.patch.object(gen, "INDEX", self.rules_dir / "index.md"), mock.patch.object(sys, "argv", ["generate_rule_index.py", *argv]), redirect_stdout(buffer):
            code = gen.main()
        return code, buffer.getvalue()

    def test_write_and_check(self) -> None:
        write_rule(self.rules_dir, "EG-COD-10", "Doc")
        code, out = self.run_main([])
        self.assertEqual(code, 0)
        self.assertIn("1 rules", out)
        code, out = self.run_main(["--check"])
        self.assertEqual(code, 0)
        self.assertIn("up to date", out)

    def test_check_detects_stale_index(self) -> None:
        write_rule(self.rules_dir, "EG-COD-10", "Doc")
        self.run_main([])
        write_rule(self.rules_dir, "EG-COD-20", "Types")
        code, out = self.run_main(["--check"])
        self.assertEqual(code, 1)
        self.assertIn("stale", out)

    def test_skip_when_no_rules(self) -> None:
        code, out = self.run_main([])
        self.assertEqual(code, 2)
        self.assertIn("SKIP", out)

    def test_invalid_marker_fails(self) -> None:
        write_rule(self.rules_dir, "EG-COD-10", "Doc", marker="2026-12-23")
        with self.assertRaises(ValueError):
            self.run_main([])


class RepositoryTests(unittest.TestCase):
    """The real repository index is current and valid (EG-DOC-10)."""

    def test_repository_index_is_current(self) -> None:
        current = rule_metadata.read_current_version(gen.REPO_ROOT)
        rules = [gen.parse_rule(path, current) for path in sorted(gen.RULES_DIR.glob("EG-*.md"))]
        self.assertGreaterEqual(len(rules), 40)
        self.assertEqual(gen.INDEX.read_text(encoding="utf-8"), gen.render(rules))


if __name__ == "__main__":
    unittest.main()
