# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Verify that changed rule files carry the current version marker (ADR-0002).

Every change to a rules/EG-*.md file must set its last-change marker to the
current version from .eg.yaml (the full dev version during
development, the release version at release). The check compares base and head
of a pull request and fails when a changed rule file carries any other marker.

The same pull request path also enforces the post-release version rollover
(EG-DEV-11): when the base carries a stable version, the head must carry a
semver-newer prerelease version, so work continues directly with the next dev
version instead of merging an unchanged or another stable version. A dev base
keeps the established dev-to-dev and dev-to-stable release paths.

Usage:
    python3 .github/workflows/tools/check_rule_last_change.py <base-sha> <head-sha>
"""

import re
import subprocess
import sys
from pathlib import Path

import rule_metadata

REPO_ROOT = Path(__file__).resolve().parents[3]  # .github/workflows/tools/<file>.py -> repository root
RULE_FILE = re.compile(r"^rules/EG-[A-Z]+-\d+\.md$")
LAST_CHANGE = re.compile(r"^last-change: (\S+)$", re.M)


def git(args: list[str]) -> str:
    """Run a read-only git command and return its stdout.

    Args:
        args (list[str]): Git subcommand and arguments, without the leading "git".

    Returns:
        str: Standard output of the git command.

    Raises:
        RuntimeError: When the git command exits with a non-zero status.
    """
    result = subprocess.run(["git", *args], capture_output=True, text=True, cwd=REPO_ROOT)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "git failed")
    return result.stdout


def changed_rule_files(base: str, head: str) -> list[str]:
    """Return added or modified rule file paths between base and head.

    Args:
        base (str): Git revision marking the start of the comparison.
        head (str): Git revision marking the end of the comparison.

    Returns:
        list[str]: Repository-relative paths of added, modified, or renamed rule files.
    """
    out = git(["diff", "--name-status", base, head, "--", "rules"])
    paths = []
    for line in out.splitlines():
        status, _, path = line.partition("\t")
        if path and RULE_FILE.match(path) and status[:1] in {"A", "M", "R"}:
            paths.append(path)
    return paths


def last_change_at(rev: str, path: str) -> str | None:
    """Return the last-change marker of a rule file at a revision, or None if absent.

    Args:
        rev (str): Git revision to read the file at.
        path (str): Repository-relative path of the rule file.

    Returns:
        str | None: The last-change marker, or None when the file or the marker is absent.
    """
    result = subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, text=True, cwd=REPO_ROOT)
    if result.returncode != 0:
        return None
    match = LAST_CHANGE.search(result.stdout)
    return match.group(1) if match else None


def marker_errors(changes: list[tuple[str, str | None]], current: str) -> list[str]:
    """Return errors for (path, head_marker) pairs against the current version.

    Args:
        changes (list[tuple[str, str | None]]): (path, head_marker) pairs of changed
            rule files, where head_marker is None when the file has no marker.
        current (str): Current version the markers are checked against.

    Returns:
        list[str]: One error message per marker violation.
    """
    errors = []
    for path, head_marker in changes:
        if head_marker is None:
            errors.append(f"{path}: missing last-change in head (ADR-0002)")
            continue
        errors.extend(f"{path}: {error}" for error in rule_metadata.marker_errors(head_marker, current))
        if head_marker != current:
            errors.append(f"{path}: last-change must be the current version {current!r}, found {head_marker!r} (ADR-0002)")
    return errors


def rollover_errors(base_version: str, head_version: str) -> list[str]:
    """Return errors when the head version does not roll the base version forward (EG-DEV-11).

    When the pull request base carries a stable version, the head must carry a
    semver-newer prerelease version: after a release, work continues directly
    with the next dev version. An unchanged stable head, another stable head,
    or a dev head that is not semver-newer fails. A dev base keeps the
    established dev-to-dev and dev-to-stable release paths unchanged.

    Args:
        base_version (str): Current version from .eg.yaml at the pull request base.
        head_version (str): Current version from .eg.yaml at the pull request head.

    Returns:
        list[str]: One error message per rollover violation, empty when the
            rollover is valid or the base is a dev version.
    """
    try:
        base_key = rule_metadata.version_key(base_version)
        head_key = rule_metadata.version_key(head_version)
        _, _, _, base_prerelease = rule_metadata.parse_marker(base_version)
        _, _, _, head_prerelease = rule_metadata.parse_marker(head_version)
    except ValueError as error:
        return [f"invalid version for the rollover check: {error}"]
    if base_prerelease is not None:
        return []
    if head_prerelease is None or head_key <= base_key:
        return [
            f".eg.yaml: base version {base_version!r} is stable, but head version {head_version!r} is not a "
            f"semver-newer prerelease. After a release, work continues directly with the next dev version "
            f"(EG-DEV-11): set guidelines_version to the next dev version (for example a patch dev bump)."
        ]
    return []


def main() -> int:
    """Check marker and version rollover between base and head of a pull request.

    Returns:
        int: 0 when all changed rule files carry the current marker and the
            version rollover is valid, 1 on marker or rollover errors, 2 on
            usage or git errors.
    """
    if len(sys.argv) != 3:
        print("Usage: check_rule_last_change.py <base-sha> <head-sha>")
        return 2
    base, head = sys.argv[1], sys.argv[2]
    try:
        current = rule_metadata.read_current_version(REPO_ROOT, rev=head)
        base_version = rule_metadata.read_current_version(REPO_ROOT, rev=base)
        changes = [(path, last_change_at(head, path)) for path in changed_rule_files(base, head)]
    except RuntimeError as git_error:
        print(f"ERROR: git failed: {git_error}")
        return 2
    errors = rollover_errors(base_version, current) + marker_errors(changes, current)
    for error in errors:
        print(f"ERROR: {error}")
    if errors:
        return 1
    print(f"Last-change check passed ({len(changes)} changed rule file(s), current version {current}, ADR-0002).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
