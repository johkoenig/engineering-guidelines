# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Stamp prerelease last-change markers to the release version (ADR-0002).

When the release commit is prepared, .guidelines-version already carries the
suffix-less release version. Every rule whose last-change marker is a
prerelease (dev, alpha, rc) is stamped with that release version — without a
semver comparison, even when the release version sorts higher than the dev
marker. Plain release markers of older releases stay untouched. The generated
rule index is refreshed afterwards, which also verifies that no prerelease
marker remains.

Run this before committing the release commit:
    python3 .github/workflows/Tools/stamp_release_markers.py
"""

import re
import sys
from pathlib import Path

import generate_rule_index
import rule_metadata

REPO_ROOT = Path(__file__).resolve().parents[3]  # .github/workflows/Tools/<file>.py -> repository root
LAST_CHANGE = re.compile(r"^last-change: (\S+?)\r?$", re.M)


def stamp_text(text: str, release_version: str) -> tuple[str, bool]:
    """Return (new_text, stamped) with a prerelease marker replaced by the release version.

    Args:
        text (str): Content of one rule file.
        release_version (str): Release version stamped onto prerelease markers.

    Returns:
        tuple[str, bool]: (possibly rewritten text, whether a marker was stamped).

    Raises:
        ValueError: When the last-change marker is missing or not a valid version marker.
    """
    match = LAST_CHANGE.search(text)
    if not match:
        raise ValueError("missing last-change marker")
    marker = match.group(1)
    _, _, _, prerelease = rule_metadata.parse_marker(marker)
    if prerelease is None:
        return text, False
    return text[: match.start(1)] + release_version + text[match.end(1) :], True


def stamp_rules(root: Path, release_version: str) -> list[str]:
    """Stamp every prerelease marker under rules/ and refresh the index.

    The index refresh validates every marker against the release version, so a
    leftover prerelease marker fails the run.

    Args:
        root (Path): Repository root containing the rules/ directory.
        release_version (str): Release version stamped onto prerelease markers.

    Returns:
        list[str]: Names of the stamped rule files.
    """
    rules_dir = root / "rules"
    stamped = []
    for path in sorted(rules_dir.glob("EG-*.md")):
        with open(path, encoding="utf-8", newline="") as handle:
            text = handle.read()
        new_text, changed = stamp_text(text, release_version)
        if changed:
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(new_text)
            stamped.append(path.name)
    rules = [generate_rule_index.parse_rule(path, release_version) for path in sorted(rules_dir.glob("EG-*.md"))]
    with open(rules_dir / "index.md", "w", encoding="utf-8", newline="") as handle:
        handle.write(generate_rule_index.render(rules))
    return stamped


def main() -> int:
    """Stamp prerelease markers to the current release version and refresh the index.

    Returns:
        int: 0 on success, 1 when stamping fails, 2 when the current version is not a release version.
    """
    try:
        current = rule_metadata.read_current_version(REPO_ROOT)
        _, _, _, prerelease = rule_metadata.parse_marker(current)
    except (RuntimeError, ValueError, OSError) as error:
        print(f"ERROR: {error}")
        return 2
    if prerelease is not None:
        print(f"ERROR: current version {current!r} is not a release version; finalize .guidelines-version first (ADR-0002).")
        return 2
    try:
        stamped = stamp_rules(REPO_ROOT, current)
    except (RuntimeError, ValueError, OSError) as error:
        print(f"ERROR: {error}")
        return 1
    print(f"Stamped {len(stamped)} rule marker(s) to {current}; rule index refreshed (ADR-0002).")
    for name in stamped:
        print(f"  {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
