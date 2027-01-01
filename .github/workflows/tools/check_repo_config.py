# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors
"""Audit GitHub repository settings against the repo-config rules (EG-DEV-20, EG-DEV-22, EG-DEV-50).

Repository settings cannot be verified by the CI pipeline; repo-config rules are
audited via the GitHub API outside the pipeline. This check verifies that an
active branch-protection ruleset targets the default branch with pull requests,
history-rewrite rejection, and required status checks, and that delete-on-merge
is enabled. The audit reports settings only; it never changes them.

The tool reads GH_TOKEN and GITHUB_REPOSITORY from the environment and calls the
GitHub API through `gh api`, the same pattern as release_tag.py. Findings name
the setting and rule only; no tokens or credentials are printed.

Usage:
    python3 .github/workflows/tools/check_repo_config.py
"""

import json
import os
import subprocess
import sys
from typing import Any, cast

# Decoded GitHub API JSON body: objects, arrays, scalars, or None.
JsonBody = dict[str, Any] | list[Any] | str | int | float | bool | None

DEFAULT_BRANCH_PATTERNS = {"main", "~DEFAULT_BRANCH"}
API_TIMEOUT_SECONDS = 30


class RepoConfigError(Exception):
    """Report a fail-closed configuration or GitHub API error."""


def fetch_json(endpoint: str, token: str) -> JsonBody:
    """Fetch and decode one GitHub API GET endpoint through gh.

    Args:
        endpoint (str): API endpoint below the API root, for example repos/owner/repo/rulesets.
        token (str): GitHub token with administration read permission.

    Returns:
        JsonBody: Decoded JSON response body.

    Raises:
        RepoConfigError: When gh fails, times out, or returns invalid JSON.
    """
    try:
        result = subprocess.run(
            ["gh", "api", endpoint],
            capture_output=True,
            text=True,
            env={**os.environ, "GH_TOKEN": token},
            timeout=API_TIMEOUT_SECONDS,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        raise RepoConfigError(f"gh api failed for {endpoint}: {error}") from error
    if result.returncode != 0:
        raise RepoConfigError(f"gh api exited with status {result.returncode} for {endpoint}")
    try:
        return cast(JsonBody, json.loads(result.stdout))
    except json.JSONDecodeError as error:
        raise RepoConfigError(f"gh api returned invalid JSON for {endpoint}: {error}") from error


def main_ruleset(rulesets: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Return the active branch ruleset targeting the default branch, if any.

    Args:
        rulesets (list[dict[str, Any]]): Rulesets from the GitHub API.

    Returns:
        dict[str, Any] | None: The matching ruleset, or None when no active branch
            ruleset includes the default branch.
    """
    for ruleset in rulesets:
        if ruleset.get("target") != "branch" or ruleset.get("enforcement") != "active":
            continue
        ref_names = ruleset.get("conditions", {}).get("ref_name", {}).get("include", [])
        if DEFAULT_BRANCH_PATTERNS.intersection(ref_names):
            return ruleset
    return None


def evaluate_settings(repo: dict[str, Any], rulesets: list[dict[str, Any]]) -> list[str]:
    """Return one finding per repository setting that violates a repo-config rule.

    Args:
        repo (dict[str, Any]): Repository object from the GitHub API.
        rulesets (list[dict[str, Any]]): Rulesets from the GitHub API.

    Returns:
        list[str]: Findings naming the setting and rule; empty when all settings match.
    """
    findings = []
    if repo.get("delete_branch_on_merge") is not True:
        findings.append("delete-on-merge is not enabled for pull requests (EG-DEV-22)")
    ruleset = main_ruleset(rulesets)
    if ruleset is None:
        findings.append("no active branch-protection ruleset targets the default branch (EG-DEV-20)")
        return findings
    rules = ruleset.get("rules", [])
    rule_types = {rule.get("type") for rule in rules}
    if "pull_request" not in rule_types:
        findings.append("pull requests are not required on the default branch (EG-DEV-20)")
    if "non_fast_forward" not in rule_types:
        findings.append("history rewrites are not rejected on the default branch (EG-DEV-20)")
    required = next((rule for rule in rules if rule.get("type") == "required_status_checks"), None)
    checks = (required or {}).get("parameters", {}).get("required_checks", [])
    if not checks:
        findings.append("required status checks are not configured on the default branch (EG-DEV-50)")
    return findings


def main() -> int:
    """Audit the repository settings through the GitHub API.

    Returns:
        int: 0 when all repo-config settings match, 1 on findings, 2 on configuration or API errors.
    """
    token = os.environ.get("GH_TOKEN", "")
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    if not token or not repository:
        print("ERROR: GH_TOKEN and GITHUB_REPOSITORY are required for the repo-config audit")
        return 2
    try:
        repo = cast(dict[str, Any], fetch_json(f"repos/{repository}", token))
        rulesets = cast(list[dict[str, Any]], fetch_json(f"repos/{repository}/rulesets", token))
    except RepoConfigError as error:
        print(f"ERROR: {error}")
        return 2
    findings = evaluate_settings(repo, rulesets)
    for finding in findings:
        print(f"ERROR: {finding}")
    if findings:
        return 1
    print("Repository settings match the repo-config rules (EG-DEV-20, EG-DEV-22, EG-DEV-50).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
