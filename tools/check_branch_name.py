# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Validate work-branch names against EG-DEV-21.

The allowed type prefixes are derived from the pinned commit-lint config
(commitlint.config.mjs, type-enum) — single source for commit messages and
branch names (Owner, Qualitätsrunde B4). "feat" is written out as "feature"
for branches. Additional allowed prefixes: developer initials (1-4 lowercase
letters), dependabot, vibe.
"""

import re
import sys

CONFIG_PATH = "commitlint.config.mjs"
ADDITIONAL_PREFIXES = ("dependabot", "vibe")
INITIALS_PATTERN = r"(?!feat/)[a-z]{1,4}"  # "feat" bleibt der ausgeschriebenen Form "feature" vorbehalten
DESCRIPTION_PATTERN = r"[a-z0-9]+(?:-[a-z0-9]+)*"


def commitlint_types(path: str = CONFIG_PATH) -> list[str]:
    """Read the allowed commit types from the pinned commit-lint config."""
    with open(path, encoding="utf-8") as config_file:
        config = config_file.read()
    match = re.search(r"'type-enum':\s*\[\s*\d+,\s*'always',\s*\[([^\]]+)\]", config, re.DOTALL)
    if not match:
        raise RuntimeError("type-enum not found in %s" % path)
    types = re.findall(r"'([a-z]+)'", match.group(1))
    return ["feature" if commit_type == "feat" else commit_type for commit_type in types]


TECHNICAL_PREFIXES = tuple(commitlint_types()) + ADDITIONAL_PREFIXES
PREFIX_PATTERN = rf"(?:{INITIALS_PATTERN}|{'|'.join(TECHNICAL_PREFIXES)})"
BRANCH_NAME_PATTERN = re.compile(rf"^{PREFIX_PATTERN}/(?:[1-9][0-9]*-)?{DESCRIPTION_PATTERN}$")


def is_valid_branch_name(name: str) -> bool:
    """Return whether a branch name follows the documented work-branch format."""
    return BRANCH_NAME_PATTERN.fullmatch(name) is not None


def main() -> int:
    """Validate the single branch name passed on the command line."""
    if len(sys.argv) != 2:
        print("Usage: check_branch_name.py <branch-name>")
        return 2
    if not is_valid_branch_name(sys.argv[1]):
        print("Invalid branch name; expected an allowed prefix and lowercase kebab-case description.")
        return 1
    print("Branch name check passed (EG-DEV-21).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
