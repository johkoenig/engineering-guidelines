# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors

"""Check for drift between ruleset required status checks and workflow job names (EG-CI-09).

The branch protection ruleset pins required status checks by exact context string.
When a workflow job is renamed, the ruleset must be updated in the same change —
otherwise the old context never reports and blocks merging forever ("Expected" state).

This script compares:
  - Required status check contexts from all active rulesets (via GitHub API)
  - Against job `name:` values found in .github/workflows/*.yml

Exit codes:
  0 — no drift, or skip (no token / no permission)
  1 — drift detected: a required context matches no workflow job name
  2 — usage error

Usage:
    GITHUB_TOKEN=... python3 tools/check_ruleset_drift.py
    python3 tools/check_ruleset_drift.py  # skips gracefully without token
"""

import json
import os
import re
import sys
import urllib.request
import urllib.error

WORKFLOWS_DIR = ".github/workflows"


def get_workflow_job_names() -> set[str]:
    """Extract all job `name:` values from workflow files."""
    names: set[str] = set()
    if not os.path.isdir(WORKFLOWS_DIR):
        return names
    for fname in os.listdir(WORKFLOWS_DIR):
        if not fname.endswith((".yml", ".yaml")):
            continue
        path = os.path.join(WORKFLOWS_DIR, fname)
        with open(path, encoding="utf-8") as f:
            content = f.read()
        # Match `name:` under a job (indented with at least 4 spaces, inside jobs:)
        # Job-level name: appears as `    name: <value>` (4-space indent under jobs.<job_id>)
        for m in re.finditer(r"^    name:\s*(.+)$", content, re.MULTILINE):
            val = m.group(1).strip().strip("'\"")
            if val:
                names.add(val)
    return names


def get_ruleset_required_contexts(token: str, owner: str, repo: str) -> set[str]:
    """Fetch required status check contexts from all active rulesets via GitHub API."""
    contexts: set[str] = set()
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    url = f"https://api.github.com/repos/{owner}/{repo}/rulesets"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req) as resp:
            rulesets = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 404):
            print(f"SKIP: cannot read rulesets (HTTP {e.code}). Need administration:read.")
            return set()
        raise

    for rs in rulesets:
        if rs.get("enforcement") != "active":
            continue
        rs_id = rs["id"]
        url = f"https://api.github.com/repos/{owner}/{repo}/rulesets/{rs_id}"
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req) as resp:
                detail = json.loads(resp.read().decode())
        except urllib.error.HTTPError as e:
            print(f"WARN: cannot read ruleset {rs_id} (HTTP {e.code}), skipping.")
            continue
        for rule in detail.get("rules", []):
            if rule.get("type") == "required_status_checks":
                for check in rule.get("parameters", {}).get("required_status_checks", []):
                    ctx = check.get("context", "")
                    if ctx:
                        contexts.add(ctx)
    return contexts


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    repo_full = os.environ.get("GITHUB_REPOSITORY", "").strip()

    if not token or not repo_full:
        print("SKIP: GITHUB_TOKEN or GITHUB_REPOSITORY not set.")
        print("Run locally with: GITHUB_TOKEN=... GITHUB_REPOSITORY=owner/repo python3 tools/check_ruleset_drift.py")
        return 0

    owner, _, repo = repo_full.partition("/")
    job_names = get_workflow_job_names()
    if not job_names:
        print("SKIP: no workflow job names found.")
        return 0

    print(f"Workflow job names found: {sorted(job_names)}")

    required = get_ruleset_required_contexts(token, owner, repo)
    if not required:
        print("No active required status check contexts found (or skip). Done.")
        return 0

    print(f"Ruleset required contexts: {sorted(required)}")

    drift = required - job_names
    if drift:
        print("\nDRIFT DETECTED (EG-CI-09):")
        for ctx in sorted(drift):
            print(f"  - Ruleset requires '{ctx}' but no workflow job reports this name.")
        print("\nFix: either rename the workflow job back, or update the ruleset")
        print("required status check context to match the current job name.")
        print("Prefer pinning a stable aggregate job (e.g. `ci-gate`) so inner")
        print("job renames never break the ruleset.")
        return 1

    print("\nOK: all required contexts match workflow job names.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
