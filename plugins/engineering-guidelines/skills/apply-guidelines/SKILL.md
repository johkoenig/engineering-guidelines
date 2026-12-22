---
name: apply-guidelines
description: >-
  Checks a repository against the golden master johkoenig/engineering-guidelines and creates
  one GitHub issue per violation. Run read-only first, then create issues.
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Apply guidelines skill

## Procedure

1. Determine the pinned guidelines version of the target repository (`.guidelines-version`, fallback `main`) and read those rule documents from
   [johkoenig/engineering-guidelines](https://github.com/johkoenig/engineering-guidelines). A pinned version carrying a `-dev.N` development marker is read
   from `main`, because development versions are never tagged (EG-GIT-06). This skill never embeds rule text; it always works against the
   pinned repository version, which is the single source of truth.
1. Run every check in the checklist below against the target repository. Each check is reproducible: it either passes or fails with evidence.
1. For each failed check, create a GitHub issue with label `guidelines`, the issue title from the checklist, and a body that links the violated rule (rule ID
   and document) in the golden master. Blocking checks are marked as blocking in the issue body.
1. Never modify the target repository in this skill; it only reports.

## Checklist

| ID                  | Rule                                                               | Severity | Verify                                                               | Issue title                             |
|-------------------|------------------------------------------------------------------|--------|--------------------------------------------------------------------|---------------------------------------|
| agents-md           | EG-STR-06 (project-structure.md)                                   | blocking | `AGENTS.md` exists at the repository root                            | Add AGENTS.md repo contract             |
| markdown-lint       | EG-MKD-02 (markdown.md)                                            | blocking | `.markdownlint.yaml` at root matches the pinned version              | Add pinned markdownlint config          |
| mdformat            | EG-MKD-01 (markdown.md)                                            | blocking | `.mdformat.toml` at root with `wrap = 160`                           | Add mdformat config                     |
| ci-gate             | EG-CI-01 (ci.md)                                                   | blocking | Blocking quality gates on every PR and push to `main` (one or more workflows)             | Add CI quality-gate workflow            |
| actions-pinned      | EG-RPD-03 (reproducibility.md)                                     | blocking | Every `uses:` in workflows is pinned to a full commit SHA            | Pin GitHub Actions to commit SHAs       |
| lockfile            | EG-RPD-01 (reproducibility.md)                                     | blocking | Lockfile present and in sync with manifests                          | Add and sync lockfile                   |
| dependabot          | EG-DEP-01, EG-DEP-02 (dependencies.md)                             | blocking | `.github/dependabot.yml` with weekly schedule                        | Configure weekly Dependabot             |
| security-md         | EG-SEC-01 (security.md)                                            | blocking | `SECURITY.md` with a private disclosure channel                      | Add SECURITY.md with disclosure channel |
| sast                | EG-SEC-04, EG-SEC-05 (security.md)                                 | blocking | Semgrep and CodeQL run in CI as blocking checks                      | Add blocking Semgrep and CodeQL gates   |
| templates           | EG-CI-04 (ci.md)                                                   | backlog  | `ISSUE_TEMPLATE/` and `PULL_REQUEST_TEMPLATE.md` exist               | Add issue and PR templates              |
| codeowners          | EG-GIT-20 (git.md)                                                 | backlog  | `.github/CODEOWNERS` exists                                          | Add CODEOWNERS                          |
| spdx-headers        | EG-LIC-04 (license.md)                                             | backlog  | Every comment-capable file carries an SPDX-License-Identifier header | Add SPDX license identifiers            |
| python-tooling      | EG-STR-01, EG-STR-02 (project-structure.md), EG-COD-07 (coding.md) | backlog  | src layout, `pyproject.toml`, `uv`, `ruff`, `mypy --strict`          | Adopt Python project standard           |
| java-tooling        | EG-STR-04, EG-STR-05 (project-structure.md)                        | backlog  | Maven wrapper, Checkstyle, SpotBugs, ArchUnit tests                  | Adopt Java project standard             |
| coverage-floor      | EG-TST-04 (testing.md)                                              | backlog  | CI enforces a minimum coverage of 80 percent, blocking               | Enforce 80 percent coverage floor       |
| privacy-scan        | EG-PRV-01 (privacy.md), EG-SEC-07 (security.md)                    | blocking | No secrets or personal data anywhere in the repository               | Remove secrets or personal data         |
| conventional-commit | EG-GIT-01 (git.md)                                                 | backlog  | Commit messages follow Conventional Commits; lint enforced           | Enforce Conventional Commits            |
