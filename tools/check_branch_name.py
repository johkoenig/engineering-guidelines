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
# Branches opened by dependabot keep their native generated names, which use
# underscores, dots, and slashes (for example dependabot/github_actions/actions/checkout-7.0.1).
NATIVE_PREFIXES = ("dependabot",)
INITIALS_PATTERN = r"(?!feat/)[a-z]{1,4}"  # "feat" is reserved for the written-out form "feature"
DESCRIPTION_PATTERN = r"[a-z0-9]+(?:-[a-z0-9]+)*"


def commitlint_types(path: str = CONFIG_PATH) -> list[str]:
    """Read the allowed commit types from the pinned commit-lint config.

    Args:
        path (str): Path of the commit-lint config file to read.

    Returns:
        list[str]: Allowed type prefixes, with "feat" written out as "feature".

    Raises:
        RuntimeError: When no type-enum list is found in the config.
    """
    with open(path, encoding="utf-8") as config_file:
        config = config_file.read()
    match = re.search(r"'type-enum':\s*\[\s*\d+,\s*'always',\s*\[([^\]]+)\]", config, re.DOTALL)
    if not match:
        raise RuntimeError("type-enum not found in %s" % path)
    types = re.findall(r"'([a-z]+)'", match.group(1))
    return ["feature" if commit_type == "feat" else commit_type for commit_type in types]


TECHNICAL_PREFIXES = tuple(commitlint_types()) + ADDITIONAL_PREFIXES
PREFIX_PATTERN = rf"(?:{INITIALS_PATTERN}|{'|'.join(TECHNICAL_PREFIXES)})"
NATIVE_DESCRIPTION_PATTERN = r"[a-z0-9]+(?:[-_./][a-z0-9]+)*"
BRANCH_NAME_PATTERN = re.compile(rf"^{PREFIX_PATTERN}/(?:[1-9][0-9]*-)?{DESCRIPTION_PATTERN}$")
NATIVE_BRANCH_NAME_PATTERN = re.compile(rf"^(?:{'|'.join(NATIVE_PREFIXES)})/{NATIVE_DESCRIPTION_PATTERN}$")


def is_valid_branch_name(name: str) -> bool:
    """Return whether a branch name follows the documented work-branch format.

    Branches opened by dependabot keep their native generated names.

    Args:
        name (str): Branch name to validate.

    Returns:
        bool: True when the name matches an allowed prefix and description form.
    """
    return BRANCH_NAME_PATTERN.fullmatch(name) is not None or NATIVE_BRANCH_NAME_PATTERN.fullmatch(name) is not None


def main() -> int:
    """Validate the single branch name passed on the command line.

    Returns:
        int: 0 when the name is valid, 1 when it is invalid, 2 on usage error.
    """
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
