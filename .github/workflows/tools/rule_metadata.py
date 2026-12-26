# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Shared rule-metadata helpers (ADR-0002): last-change version markers.

A rule's `last-change` frontmatter field carries the version in which the rule
was last changed: the full current version from `.eg.yaml` during development
(for example `2.1.0-dev.0`) and the plain release version after stamping (for
example `2.1.0`). Markers are validated and compared with semver precedence
through the pinned `semver` library (EG-COD-21).
"""

import subprocess
from pathlib import Path

import semver
import yaml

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


def _parse_marker_version(marker: str) -> semver.Version:
    """Parse a version marker strictly with the semver library.

    Markers carry no build metadata; invalid SemVer forms, including leading
    zeroes in numeric identifiers, are rejected.

    Args:
        marker (str): Version marker of the form X.Y.Z with an optional -prerelease suffix.

    Returns:
        semver.Version: The parsed version.

    Raises:
        ValueError: When the marker is not a valid SemVer version without build metadata.
    """
    try:
        parsed = semver.Version.parse(marker)
    except ValueError as error:
        raise ValueError(f"invalid version marker {marker!r} (expected X.Y.Z with optional -prerelease)") from error
    if parsed.build is not None:
        raise ValueError(f"invalid version marker {marker!r} (expected X.Y.Z with optional -prerelease, no build metadata)")
    return parsed


def parse_marker(marker: str) -> tuple[int, int, int, str | None]:
    """Parse a version marker into (major, minor, patch, prerelease or None).

    Invalid SemVer forms — including leading zeroes in numeric identifiers and
    build metadata — are rejected with ValueError.

    Args:
        marker (str): Version marker of the form X.Y.Z with an optional -prerelease suffix.

    Returns:
        tuple[int, int, int, str | None]: (major, minor, patch, prerelease) components,
            where prerelease is None for a plain release version.
    """
    parsed = _parse_marker_version(marker)
    return parsed.major, parsed.minor, parsed.patch, parsed.prerelease


def version_key(marker: str) -> semver.Version:
    """Return the parsed marker carrying semver precedence (release outranks its prereleases).

    Invalid SemVer forms — including leading zeroes in numeric identifiers and
    build metadata — are rejected with ValueError.

    Args:
        marker (str): Version marker of the form X.Y.Z with an optional -prerelease suffix.

    Returns:
        semver.Version: The parsed version; ordering follows SemVer 2.0.0 precedence,
            so numeric prerelease identifiers compare numerically (for example
            `2.1.0-dev.2` precedes `2.1.0-dev.10`) and a plain release sorts after
            its own prereleases.
    """
    return _parse_marker_version(marker)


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
