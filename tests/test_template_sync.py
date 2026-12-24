# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Sync tests between the template and the root repository (EG-COD-11, ADR-0003).

The pipeline tools are duplicated: template/.github/workflows/tools distributes
the generic modules to consumer repositories, while .github/workflows/tools
holds the root repository's full set, including repo-specific modules. Modules
present in both trees must stay identical; the sync test enforces that. The
consumer configuration JSON Schema eg.schema.json is duplicated as well.
"""

import unittest
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_TOOLS = REPOSITORY_ROOT / "template" / ".github" / "workflows" / "tools"
ROOT_TOOLS = REPOSITORY_ROOT / ".github" / "workflows" / "tools"

# check_branch_name.py intentionally differs: a fresh template project has no
# commitlint.config.mjs, so the template derives its allowed prefixes from a
# static list, while the root repository reads the pinned commitlint config.
SYNC_EXCEPTIONS = {"check_branch_name.py"}


class TemplateSyncTests(unittest.TestCase):
    """Shared tool modules are identical in the template and root copies."""

    def test_shared_modules_are_identical(self) -> None:
        """Every template tool module matches its root counterpart."""
        for template_file in sorted(TEMPLATE_TOOLS.glob("*.py")):
            with self.subTest(module=template_file.name):
                root_file = ROOT_TOOLS / template_file.name
                self.assertTrue(root_file.is_file(), f"missing root copy: {template_file.name}")
                if template_file.name in SYNC_EXCEPTIONS:
                    continue
                self.assertEqual(
                    template_file.read_text(encoding="utf-8"),
                    root_file.read_text(encoding="utf-8"),
                    f"template and root copies differ: {template_file.name}",
                )


    def test_schema_is_identical(self) -> None:
        """The consumer configuration JSON Schema matches in template and root (ADR-0003)."""
        template_schema = REPOSITORY_ROOT / "template" / "eg.schema.json"
        root_schema = REPOSITORY_ROOT / "eg.schema.json"
        self.assertEqual(
            root_schema.read_text(encoding="utf-8"),
            template_schema.read_text(encoding="utf-8"),
            "template and root eg.schema.json differ",
        )


if __name__ == "__main__":
    unittest.main()
