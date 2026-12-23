# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Validate work-branch names against EG-DEV-21."""

import re
import sys

# Statische Liste im Template (dort existiert keine commitlint.config.mjs);
# im Root-Repo wird die Liste aus der Commitlint-Config abgeleitet (B4).
TECHNICAL_PREFIXES = ("feature", "fix", "docs", "style", "refactor", "perf", "test", "build", "ci", "chore", "revert", "dependabot", "vibe")
PREFIX_PATTERN = rf"(?:[a-z]{{1,4}}|{'|'.join(TECHNICAL_PREFIXES)})"
DESCRIPTION_PATTERN = r"[a-z0-9]+(?:-[a-z0-9]+)*"
# Branches opened by dependabot keep their native generated names, which use
# underscores, dots, and slashes (for example dependabot/github_actions/actions/checkout-7.0.1).
NATIVE_PREFIXES = ("dependabot",)
NATIVE_DESCRIPTION_PATTERN = r"[a-z0-9]+(?:[-_./][a-z0-9]+)*"
BRANCH_NAME_PATTERN = re.compile(rf"^{PREFIX_PATTERN}/(?:[1-9][0-9]*-)?{DESCRIPTION_PATTERN}$")
NATIVE_BRANCH_NAME_PATTERN = re.compile(rf"^(?:{'|'.join(NATIVE_PREFIXES)})/{NATIVE_DESCRIPTION_PATTERN}$")


def is_valid_branch_name(name: str) -> bool:
    """Return whether a branch name follows the documented work-branch format.

    Branches opened by dependabot keep their native generated names.
    """
    return BRANCH_NAME_PATTERN.fullmatch(name) is not None or NATIVE_BRANCH_NAME_PATTERN.fullmatch(name) is not None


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
