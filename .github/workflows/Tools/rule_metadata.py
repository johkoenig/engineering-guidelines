# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Shared rule-metadata helpers (ADR-0002): last-change version markers.

A rule's `last-change` frontmatter field carries the version in which the rule
was last changed: the full current version from `.eg.yaml` during development
(for example `2.1.0-dev.0`) and the plain release version after stamping (for
example `2.1.0`). Markers are compared with semver precedence.
"""

import re
import subprocess
from pathlib import Path

import yaml

MARKER_PATTERN = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?$")
CONFIG_FILE = ".eg.yaml"


def normalize_version(text: str) -> str:
    """Normalize a version string: strip whitespace and one leading 'v'.

    Args:
        text (str): Raw version string, possibly with surrounding whitespace or a leading 'v'.

    Returns:
        str: Normalized version marker without whitespace or a leading 'v'.
    """
    stripped = text.strip()
    return stripped[1:] if stripped.startswith(("v", "V")) else stripped


def parse_marker(marker: str) -> tuple[int, int, int, str | None]:
    """Parse a version marker into (major, minor, patch, prerelease or None).

    Args:
        marker (str): Version marker of the form X.Y.Z with an optional -prerelease suffix.

    Returns:
        tuple[int, int, int, str | None]: (major, minor, patch, prerelease) components,
            where prerelease is None for a plain release version.

    Raises:
        ValueError: When the marker does not have the expected version form.
    """
    match = MARKER_PATTERN.match(marker)
    if not match:
        raise ValueError(f"invalid version marker {marker!r} (expected X.Y.Z with optional -prerelease)")
    major, minor, patch, prerelease = match.groups()
    return int(major), int(minor), int(patch), prerelease


def version_key(marker: str) -> tuple[int, int, int, int, str]:
    """Return a sort key with semver precedence (release outranks its prereleases).

    Args:
        marker (str): Version marker of the form X.Y.Z with an optional -prerelease suffix.

    Returns:
        tuple[int, int, int, int, str]: Sort key (major, minor, patch, release flag,
            prerelease) in which a plain release sorts after its own prereleases.
    """
    major, minor, patch, prerelease = parse_marker(marker)
    # Prerelease identifiers are compared as strings; sufficient for the
    # controlled marker forms used here (for example dev.0, dev.1, rc.1).
    return major, minor, patch, 0 if prerelease else 1, prerelease or ""


def _version_from_config(text: str) -> str:
    """Extract and normalize ``guidelines_version`` from .eg.yaml content.

    Args:
        text (str): Raw YAML content of .eg.yaml.

    Returns:
        str: The normalized current version string.

    Raises:
        RuntimeError: When the YAML or the required version field is invalid.
    """
    try:
        config = yaml.safe_load(text)
    except yaml.YAMLError as error:
        raise RuntimeError(f"cannot parse {CONFIG_FILE}: {error}") from error
    if not isinstance(config, dict):
        raise RuntimeError(f"{CONFIG_FILE} root must be a mapping")
    version = config.get("guidelines_version")
    if not isinstance(version, str):
        raise RuntimeError(f"{CONFIG_FILE} must contain a string guidelines_version")
    return normalize_version(version)


def read_current_version(root: Path, rev: str | None = None) -> str:
    """Read the normalized current version from .eg.yaml.

    With rev, the file is read at that git revision; without, from the working
    tree.

    Args:
        root (Path): Repository root directory containing the .eg.yaml file.
        rev (str | None): Git revision to read the file at, or None to read the working tree.

    Returns:
        str: The normalized current version string.

    Raises:
        RuntimeError: When the file cannot be read or parsed at the given revision.
    """
    if rev is None:
        text = (root / CONFIG_FILE).read_text(encoding="utf-8")
    else:
        result = subprocess.run(
            ["git", "show", f"{rev}:{CONFIG_FILE}"], capture_output=True, text=True, cwd=root
        )
        if result.returncode != 0:
            raise RuntimeError(f"cannot read {CONFIG_FILE} at {rev}: {result.stderr.strip()}")
        text = result.stdout
    return _version_from_config(text)


def marker_errors(marker: str, current: str) -> list[str]:
    """Return validation errors for a last-change marker against the current version.

    A marker is valid when it equals the current version, or when it is a plain
    release version (no prerelease) older than the current version. Dev markers
    are only valid as the current dev version, which forces release stamping:
    once the current version moves on, an old dev marker becomes invalid.

    Args:
        marker (str): Last-change marker found in the rule file.
        current (str): Current version read from .eg.yaml.

    Returns:
        list[str]: Validation error messages, empty when the marker is valid.
    """
    errors: list[str] = []
    try:
        parse_marker(marker)
    except ValueError as error:
        return [str(error)]
    try:
        parse_marker(current)
    except ValueError as error:
        return [f"current version is invalid: {error}"]
    if marker == current:
        return errors
    _, _, _, prerelease = parse_marker(marker)
    if prerelease is not None:
        errors.append(f"dev marker {marker!r} is only valid as the current version {current!r} (stamp it at release)")
    elif version_key(marker) >= version_key(current):
        errors.append(f"marker {marker!r} must be older than the current version {current!r}")
    return errors
