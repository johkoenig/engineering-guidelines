# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Verify that changed rule files bumped their last-change date (ADR-0002).

Every change to a rules/EG-*.md file must raise its last-change date. The
check compares base and head of a pull request: a changed rule file must carry
a last-change date in head that is not older than in base, and if the base
date is older than today, the date must actually have moved (a forgotten bump
on a later day fails). Same-day changes keep their date, which stays true.

Usage:
    python3 tools/check_rule_last_change.py <base-sha> <head-sha>
"""

import re
import subprocess
import sys
from datetime import date

RULE_FILE = re.compile(r"^rules/EG-[A-Z]+-\d+\.md$")
LAST_CHANGE = re.compile(r"^last-change: (\d{4}-\d{2}-\d{2})$", re.M)


def git(args: list[str]) -> str:
    """Run a read-only git command and return its stdout."""
    result = subprocess.run(["git", *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "git failed")
    return result.stdout


def changed_rule_files(base: str, head: str) -> list[str]:
    """Return added or modified rule file paths between base and head."""
    out = git(["diff", "--name-status", base, head, "--", "rules"])
    paths = []
    for line in out.splitlines():
        status, _, path = line.partition("\t")
        if path and RULE_FILE.match(path) and status[:1] in {"A", "M", "R"}:
            paths.append(path)
    return paths


def last_change_at(rev: str, path: str) -> str | None:
    """Return the last-change date of a rule file at a revision, or None if absent."""
    result = subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, text=True)
    if result.returncode != 0:
        return None
    match = LAST_CHANGE.search(result.stdout)
    return match.group(1) if match else None


def bump_errors(changes: list[tuple[str, str | None, str | None]], today: str) -> list[str]:
    """Return last-change errors for (path, base_date, head_date) triples."""
    errors = []
    for path, base_date, head_date in changes:
        if head_date is None:
            errors.append(f"{path}: missing last-change in head (ADR-0002)")
        elif base_date is not None:
            if head_date < base_date:
                errors.append(f"{path}: last-change moves backwards ({base_date} -> {head_date}) (ADR-0002)")
            elif head_date == base_date and base_date < today:
                errors.append(f"{path}: last-change not bumped on a later-day change ({base_date}) (ADR-0002)")
    return errors


def main() -> int:
    """Check that every rule file changed between base and head carries a fresh last-change."""
    if len(sys.argv) != 3:
        print("Usage: check_rule_last_change.py <base-sha> <head-sha>")
        return 2
    base, head = sys.argv[1], sys.argv[2]
    try:
        changes = [(path, last_change_at(base, path), last_change_at(head, path)) for path in changed_rule_files(base, head)]
    except RuntimeError as error:
        print(f"ERROR: git failed: {error}")
        return 2
    errors = bump_errors(changes, date.today().isoformat())
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        return 1
    print(f"Last-change check passed ({len(changes)} changed rule file(s), ADR-0002).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
