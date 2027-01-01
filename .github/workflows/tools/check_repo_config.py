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


def dev20_findings(rulesets: list[dict[str, Any]]) -> list[str]:
    """Return the EG-DEV-20 findings for the branch-protection ruleset.

    Args:
        rulesets (list[dict[str, Any]]): Rulesets from the GitHub API.

    Returns:
        list[str]: Findings for a missing default-branch ruleset, missing pull-request
            requirement, or missing history-rewrite rejection.
    """
    ruleset = main_ruleset(rulesets)
    if ruleset is None:
        return ["no active branch-protection ruleset targets the default branch (EG-DEV-20)"]
    rule_types = {rule.get("type") for rule in ruleset.get("rules", [])}
    findings = []
    if "pull_request" not in rule_types:
        findings.append("pull requests are not required on the default branch (EG-DEV-20)")
    if "non_fast_forward" not in rule_types:
        findings.append("history rewrites are not rejected on the default branch (EG-DEV-20)")
    return findings


def dev22_findings(repo: dict[str, Any]) -> list[str]:
    """Return the EG-DEV-22 finding for the delete-on-merge setting.

    Args:
        repo (dict[str, Any]): Repository object from the GitHub API.

    Returns:
        list[str]: Finding when delete-on-merge is not enabled, otherwise empty.
    """
    if repo.get("delete_branch_on_merge") is not True:
        return ["delete-on-merge is not enabled for pull requests (EG-DEV-22)"]
    return []


def dev50_findings(rulesets: list[dict[str, Any]]) -> list[str]:
    """Return the EG-DEV-50 finding for required status checks.

    Args:
        rulesets (list[dict[str, Any]]): Rulesets from the GitHub API.

    Returns:
        list[str]: Finding when no active default-branch ruleset carries required
            status checks, otherwise empty.
    """
    ruleset = main_ruleset(rulesets)
    if ruleset is None:
        return ["required status checks are not configured on the default branch (EG-DEV-50)"]
    required = next((rule for rule in ruleset.get("rules", []) if rule.get("type") == "required_status_checks"), None)
    checks = (required or {}).get("parameters", {}).get("required_checks", [])
    if not checks:
        return ["required status checks are not configured on the default branch (EG-DEV-50)"]
    return []


RULES = ("EG-DEV-20", "EG-DEV-22", "EG-DEV-50")


def evaluate_rule(rule: str, repo: dict[str, Any], rulesets: list[dict[str, Any]]) -> list[str]:
    """Return the findings of exactly one repo-config rule.

    Args:
        rule (str): Rule ID to audit, one of EG-DEV-20, EG-DEV-22, EG-DEV-50.
        repo (dict[str, Any]): Repository object from the GitHub API.
        rulesets (list[dict[str, Any]]): Rulesets from the GitHub API.

    Returns:
        list[str]: Findings of that rule only; empty when the setting matches.

    Raises:
        RepoConfigError: When the rule ID is unknown.
    """
    if rule == "EG-DEV-20":
        return dev20_findings(rulesets)
    if rule == "EG-DEV-22":
        return dev22_findings(repo)
    if rule == "EG-DEV-50":
        return dev50_findings(rulesets)
    raise RepoConfigError(f"unknown rule {rule!r}; expected one of {RULES}")


def evaluate_settings(repo: dict[str, Any], rulesets: list[dict[str, Any]], rule: str | None = None) -> list[str]:
    """Return one finding per repository setting that violates a repo-config rule.

    Args:
        repo (dict[str, Any]): Repository object from the GitHub API.
        rulesets (list[dict[str, Any]]): Rulesets from the GitHub API.
        rule (str | None): Optional rule ID to audit alone; None audits all rules.

    Returns:
        list[str]: Findings naming the setting and rule; empty when all settings match.
    """
    if rule is not None:
        return evaluate_rule(rule, repo, rulesets)
    return dev20_findings(rulesets) + dev22_findings(repo) + dev50_findings(rulesets)


def main(rule: str | None = None) -> int:
    """Audit the repository settings through the GitHub API, optionally for one rule only.

    Args:
        rule (str | None): Optional rule ID to audit alone; None audits all rules.

    Returns:
        int: 0 when the settings match, 1 on findings, 2 on configuration, usage, or API errors.
    """
    if rule is not None and rule not in RULES:
        print(f"ERROR: unknown rule {rule!r}; expected one of {RULES}")
        return 2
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
    findings = evaluate_settings(repo, rulesets, rule)
    for finding in findings:
        print(f"ERROR: {finding}")
    if findings:
        return 1
    if rule is None:
        print("Repository settings match the repo-config rules (EG-DEV-20, EG-DEV-22, EG-DEV-50).")
    else:
        print(f"Repository setting matches {rule}.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 2:
        print(f"Usage: {sys.argv[0]} [{ '|'.join(RULES) }]")
        sys.exit(2)
    sys.exit(main(sys.argv[1] if len(sys.argv) == 2 else None))
