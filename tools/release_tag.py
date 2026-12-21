# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Validate release metadata and create or verify an exact-commit Git tag."""

import argparse
import base64
import binascii
from datetime import date
import json
import re
import subprocess
import sys
from urllib.parse import quote

COMMIT_PATTERN = re.compile(r"[0-9a-f]{40}")
REPOSITORY_PATTERN = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
NUMERIC_IDENTIFIER = r"(?:0|[1-9][0-9]*)"
PRERELEASE_IDENTIFIER = r"(?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*)"
BUILD_IDENTIFIER = r"[0-9A-Za-z-]+"
SEMVER_PATTERN = (
    rf"{NUMERIC_IDENTIFIER}\.{NUMERIC_IDENTIFIER}\.{NUMERIC_IDENTIFIER}"
    rf"(?:-{PRERELEASE_IDENTIFIER}(?:\.{PRERELEASE_IDENTIFIER})*)?"
    rf"(?:\+{BUILD_IDENTIFIER}(?:\.{BUILD_IDENTIFIER})*)?"
)
TAG_PATTERN = re.compile(rf"v({SEMVER_PATTERN})")


class ReleaseError(Exception):
    """Report a fail-closed release validation or GitHub API error."""


def parse_tag(tag: str) -> str:
    """Return the SemVer version from a valid v-prefixed release tag."""
    match = TAG_PATTERN.fullmatch(tag)
    if not match:
        raise ReleaseError("Tag must be a full SemVer version prefixed with v")
    return match.group(1)


def parse_http_response(output: str) -> tuple[int, str]:
    """Extract the HTTP status and body from gh api --include output."""
    first_line, _, remainder = output.partition("\n")
    match = re.match(r"HTTP/\S+\s+(\d{3})", first_line.strip())
    if not match:
        raise ReleaseError("GitHub API returned no valid HTTP status")
    body = remainder
    for separator in ("\r\n\r\n", "\n\n"):
        if separator in remainder:
            body = remainder.split(separator, 1)[1]
            break
    return int(match.group(1)), body


def api_json(
    endpoint: str,
    method: str = "GET",
    fields: dict[str, str] | None = None,
    allow_not_found: bool = False,
) -> object:
    """Call the GitHub API without exposing tokens, headers, or raw error logs."""
    command = ["gh", "api", "--include", "--method", method, endpoint]
    for key, value in (fields or {}).items():
        command.extend(["--field", f"{key}={value}"])
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=False)
    except OSError as error:
        raise ReleaseError(f"Unable to execute gh: {type(error).__name__}") from error
    status, body = parse_http_response(result.stdout)
    if allow_not_found and status == 404:
        return None
    if status < 200 or status >= 300:
        raise ReleaseError(f"GitHub API {method} returned HTTP {status} for {endpoint}")
    if result.returncode != 0:
        raise ReleaseError(f"gh api exited with status {result.returncode} for {endpoint}")
    if not body.strip():
        return {}
    try:
        return json.loads(body)
    except json.JSONDecodeError as error:
        raise ReleaseError(f"GitHub API returned invalid JSON for {endpoint}") from error


def read_repository_file(repository: str, path: str, commit: str) -> str:
    """Read a UTF-8 repository file at the exact release commit."""
    endpoint = f"repos/{repository}/contents/{quote(path, safe='/')}?ref={commit}"
    response = api_json(endpoint)
    if not isinstance(response, dict) or response.get("encoding") != "base64" or not isinstance(response.get("content"), str):
        raise ReleaseError(f"Repository file is unavailable at the release commit: {path}")
    try:
        return base64.b64decode(response["content"]).decode("utf-8")
    except (binascii.Error, UnicodeDecodeError, ValueError) as error:
        raise ReleaseError(f"Repository file is not valid base64-encoded UTF-8: {path}") from error


def validate_metadata(tag: str, version: str, guidelines_version: str, plugin_metadata: str, changelog: str) -> None:
    """Require the tag, version files, plugin, and changelog to agree."""
    if guidelines_version.strip() != tag:
        raise ReleaseError(".guidelines-version does not match the requested tag")
    try:
        plugin = json.loads(plugin_metadata)
    except json.JSONDecodeError as error:
        raise ReleaseError("Plugin metadata is not valid JSON") from error
    if not isinstance(plugin, dict) or not isinstance(plugin.get("version"), str) or f"v{plugin['version']}" != tag:
        raise ReleaseError("Plugin version does not match the requested tag")
    headings = re.findall(rf"^## \[{re.escape(version)}\] - (\d{{4}}-\d{{2}}-\d{{2}})$", changelog, re.MULTILINE)
    if len(headings) != 1:
        raise ReleaseError("Changelog must contain exactly one heading for the requested version")
    try:
        date.fromisoformat(headings[0])
    except ValueError as error:
        raise ReleaseError("Changelog release heading has an invalid date") from error


def resolve_tag_commit(repository: str, tag: str) -> str | None:
    """Resolve a lightweight or annotated tag to its commit, if it exists."""
    endpoint = f"repos/{repository}/git/ref/tags/{quote(tag, safe='')}"
    response = api_json(endpoint, allow_not_found=True)
    if response is None:
        return None
    if not isinstance(response, dict) or not isinstance(response.get("object"), dict):
        raise ReleaseError("Tag reference has an invalid response")
    tag_object = response["object"]
    object_type = tag_object.get("type")
    object_sha = tag_object.get("sha")
    if object_type == "commit" and isinstance(object_sha, str) and COMMIT_PATTERN.fullmatch(object_sha):
        return object_sha
    if object_type != "tag" or not isinstance(object_sha, str) or not COMMIT_PATTERN.fullmatch(object_sha):
        raise ReleaseError("Tag reference does not resolve to a commit")
    tag_response = api_json(f"repos/{repository}/git/tags/{object_sha}")
    if not isinstance(tag_response, dict) or not isinstance(tag_response.get("object"), dict):
        raise ReleaseError("Annotated tag has an invalid response")
    commit_object = tag_response["object"]
    commit_sha = commit_object.get("sha")
    if commit_object.get("type") != "commit" or not isinstance(commit_sha, str) or not COMMIT_PATTERN.fullmatch(commit_sha):
        raise ReleaseError("Annotated tag does not resolve directly to a commit")
    return commit_sha


def get_release(repository: str, tag: str) -> object:
    """Find a published or draft release through the authorized release list."""
    page = 1
    while True:
        response = api_json(f"repos/{repository}/releases?per_page=100&page={page}")
        if not isinstance(response, list):
            raise ReleaseError("GitHub release list has an invalid response")
        for release in response:
            if isinstance(release, dict) and release.get("tag_name") == tag:
                return release
        if len(response) < 100:
            return None
        page += 1


def verify_release(release: object, tag: str, commit: str, require_target: bool) -> None:
    """Verify release identity and, when required, its exact target commit."""
    if not isinstance(release, dict):
        raise ReleaseError("GitHub release is missing; create a draft release before tagging")
    if release.get("tag_name") != tag:
        raise ReleaseError("GitHub release tag does not match the requested tag")
    if require_target and release.get("target_commitish") != commit:
        raise ReleaseError("GitHub release must target the full exact release commit SHA")


def create_tag(repository: str, tag: str, commit: str) -> None:
    """Create a lightweight tag directly on the validated release commit."""
    api_json(
        f"repos/{repository}/git/refs",
        method="POST",
        fields={"ref": f"refs/tags/{tag}", "sha": commit},
    )


def run_release(repository: str, tag: str, commit: str) -> None:
    """Validate all release inputs before creating or verifying the tag."""
    if not REPOSITORY_PATTERN.fullmatch(repository):
        raise ReleaseError("Repository must use the owner/name form")
    if not COMMIT_PATTERN.fullmatch(commit):
        raise ReleaseError("Commit must be a full 40-character lowercase SHA")
    version = parse_tag(tag)
    commit_response = api_json(f"repos/{repository}/commits/{commit}")
    if not isinstance(commit_response, dict) or commit_response.get("sha") != commit:
        raise ReleaseError("Requested release commit could not be verified")

    guidelines_version = read_repository_file(repository, ".guidelines-version", commit)
    plugin_metadata = read_repository_file(repository, "plugins/engineering-guidelines/plugin.json", commit)
    changelog = read_repository_file(repository, "CHANGELOG.md", commit)
    validate_metadata(tag, version, guidelines_version, plugin_metadata, changelog)

    existing_commit = resolve_tag_commit(repository, tag)
    release = get_release(repository, tag)
    if existing_commit is not None:
        if existing_commit != commit:
            raise ReleaseError("Existing tag points to a different commit")
        require_target = isinstance(release, dict) and bool(release.get("draft"))
        verify_release(release, tag, commit, require_target)
        return

    verify_release(release, tag, commit, require_target=True)
    create_tag(repository, tag, commit)
    if resolve_tag_commit(repository, tag) != commit:
        raise ReleaseError("Created tag could not be verified at the exact release commit")
    verify_release(get_release(repository, tag), tag, commit, require_target=True)


def main() -> int:
    """Run the release-tag command and report structured, sanitized errors."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--commit", required=True)
    arguments = parser.parse_args()
    try:
        run_release(arguments.repository, arguments.tag, arguments.commit)
    except ReleaseError as error:
        print(f"Release error: {error}")
        return 1
    print(f"Release tag verified: {arguments.tag} at {arguments.commit}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
