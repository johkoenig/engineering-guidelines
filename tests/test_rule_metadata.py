# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Tests for the shared rule-metadata helpers (ADR-0002)."""

import subprocess
import unittest
from pathlib import Path
from unittest import mock

import support  # noqa: F401  # puts .github/workflows/tools on sys.path for tool imports
import rule_metadata


class NormalizeTests(unittest.TestCase):
    """Version normalization strips whitespace and one leading v."""

    def test_normalize(self) -> None:
        """v-prefixed and plain versions normalize to the same marker form."""
        self.assertEqual("2.0.0-dev.0", rule_metadata.normalize_version("v2.0.0-dev.0\n"))
        self.assertEqual("2.0.0", rule_metadata.normalize_version(" 2.0.0 "))


class ParseAndKeyTests(unittest.TestCase):
    """Marker parsing and semver precedence keys."""

    def test_parse_marker(self) -> None:
        """Release and dev markers parse into their components."""
        self.assertEqual((2, 1, 0, None), rule_metadata.parse_marker("2.1.0"))
        self.assertEqual((2, 1, 0, "dev.0"), rule_metadata.parse_marker("2.1.0-dev.0"))

    def test_parse_marker_rejects_garbage(self) -> None:
        """Dates and malformed strings are not version markers."""
        for bad in ("2026-12-23", "2.1", "v2.1.0", "2.1.0.0", ""):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    rule_metadata.parse_marker(bad)

    def test_version_key_semver_precedence(self) -> None:
        """Releases outrank their prereleases; numeric cores compare numerically."""
        self.assertLess(rule_metadata.version_key("2.1.0-dev.0"), rule_metadata.version_key("2.1.0"))
        self.assertLess(rule_metadata.version_key("2.9.0"), rule_metadata.version_key("2.10.0"))
        self.assertLess(rule_metadata.version_key("2.1.0-dev.0"), rule_metadata.version_key("2.1.0-dev.1"))
        self.assertLess(rule_metadata.version_key("1.3.0"), rule_metadata.version_key("2.0.0-dev.0"))


class CurrentVersionTests(unittest.TestCase):
    """Reading the current version from .eg.yaml."""

    def test_read_from_working_tree(self) -> None:
        """The working-tree YAML is read and normalized."""
        with mock.patch.object(Path, "read_text", return_value="guidelines_version: v2.0.0-dev.0\n"):
            self.assertEqual("2.0.0-dev.0", rule_metadata.read_current_version(Path("/repo")))

    def test_read_at_revision(self) -> None:
        """At a revision the .eg.yaml file is read via git show."""
        with mock.patch.object(subprocess, "run") as run:
            run.return_value = mock.Mock(returncode=0, stdout="guidelines_version: v2.0.0-dev.0\n", stderr="")
            self.assertEqual("2.0.0-dev.0", rule_metadata.read_current_version(Path("/repo"), rev="HEAD"))
            self.assertIn(":.eg.yaml", run.call_args.args[0][2])
            run.return_value = mock.Mock(returncode=128, stdout="", stderr="missing")
            with self.assertRaises(RuntimeError):
                rule_metadata.read_current_version(Path("/repo"), rev="HEAD")

    def test_missing_version_field_fails(self) -> None:
        """A configuration without a string version is rejected."""
        with mock.patch.object(Path, "read_text", return_value="deviations: []\n"):
            with self.assertRaises(RuntimeError):
                rule_metadata.read_current_version(Path("/repo"))


class MarkerErrorTests(unittest.TestCase):
    """Marker validation against the current version (ADR-0002)."""

    def test_current_marker_passes(self) -> None:
        """The current dev version is a valid marker during development."""
        self.assertEqual([], rule_metadata.marker_errors("2.0.0-dev.0", "2.0.0-dev.0"))
        self.assertEqual([], rule_metadata.marker_errors("2.0.0", "2.0.0"))

    def test_older_release_marker_passes(self) -> None:
        """An older plain release marker stays valid across dev cycles."""
        self.assertEqual([], rule_metadata.marker_errors("1.3.0", "2.0.0-dev.0"))
        self.assertEqual([], rule_metadata.marker_errors("2.0.0", "2.1.0-dev.0"))

    def test_stale_dev_marker_fails(self) -> None:
        """A dev marker that is not the current version must be stamped."""
        errors = rule_metadata.marker_errors("2.0.0-dev.0", "2.0.0")
        self.assertEqual(1, len(errors))
        self.assertIn("stamp", errors[0])
        errors = rule_metadata.marker_errors("2.0.0-dev.0", "2.1.0-dev.0")
        self.assertEqual(1, len(errors))

    def test_newer_or_equal_release_marker_fails(self) -> None:
        """A plain release marker must be older than the current version."""
        self.assertEqual(1, len(rule_metadata.marker_errors("2.0.0", "2.0.0-dev.0")))
        self.assertEqual(1, len(rule_metadata.marker_errors("2.1.0", "2.0.0")))

    def test_invalid_markers_fail(self) -> None:
        """Malformed markers and invalid current versions are errors."""
        self.assertEqual(1, len(rule_metadata.marker_errors("2026-12-23", "2.0.0-dev.0")))
        self.assertEqual(1, len(rule_metadata.marker_errors("2.0.0-dev.0", "kaputt")))


if __name__ == "__main__":
    unittest.main()
