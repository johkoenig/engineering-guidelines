---
name: apply-guidelines
description: >-
  Checks a repository against the golden master johkoenig/engineering-guidelines and creates one GitHub
  issue per violation. Run read-only first, then create issues.
---

# Apply guidelines skill

## Procedure

1. Determine the pinned guidelines version of the target repository (`.guidelines-version`,
   fallback `main`) and read those rule documents from
   [johkoenig/engineering-guidelines](https://github.com/johkoenig/engineering-guidelines).
2. Run every check in the checklist below against the target repository. Each check is
   reproducible: it either passes or fails with evidence.
3. For each failed check, create a GitHub issue with label `guidelines`, the issue title from the
   checklist, and a body that links the rule document in the golden master. Blocking checks are
   marked as blocking in the issue body.
4. Never modify the target repository in this skill; it only reports.

## Checklist

| ID                  | Rule                   | Severity  | Verify                                                        | Issue title                                        |
|---------------------|------------------------|-----------|---------------------------------------------------------------|----------------------------------------------------|
| agents-md           | project-structure.md   | blocking  | `AGENTS.md` exists at the repository root                     | Add AGENTS.md repo contract                        |
| markdown-lint       | markdown.md            | blocking  | `.markdownlint.yaml` at root matches the pinned version       | Add pinned markdownlint config                     |
| mdformat            | markdown.md            | blocking  | `.mdformat.toml` at root with `wrap = 160`                    | Add mdformat config                                |
| ci-gate             | ci.md                  | blocking  | One quality-gate workflow on every PR and push to `main`      | Add CI quality-gate workflow                       |
| actions-pinned      | reproducibility.md     | blocking  | Every `uses:` in workflows is pinned to a full commit SHA     | Pin GitHub Actions to commit SHAs                  |
| lockfile            | reproducibility.md     | blocking  | Lockfile present and in sync with manifests                   | Add and sync lockfile                              |
| dependabot          | dependencies.md        | blocking  | `.github/dependabot.yml` with weekly schedule                 | Configure weekly Dependabot                        |
| security-md         | security.md            | blocking  | `SECURITY.md` with a private disclosure channel               | Add SECURITY.md with disclosure channel            |
| sast                | security.md            | blocking  | Semgrep and CodeQL run in CI as blocking checks               | Add blocking Semgrep and CodeQL gates              |
| templates           | ci.md                  | backlog   | `ISSUE_TEMPLATE/` and `PULL_REQUEST_TEMPLATE.md` exist        | Add issue and PR templates                         |
| codeowners          | git.md                 | backlog   | `.github/CODEOWNERS` exists                                   | Add CODEOWNERS                                     |
| python-tooling      | project-structure.md   | backlog   | src layout, `pyproject.toml`, `uv`, `ruff`, `mypy --strict`   | Adopt Python project standard                      |
| java-tooling        | project-structure.md   | backlog   | Maven wrapper, Checkstyle, SpotBugs, ArchUnit tests           | Adopt Java project standard                        |
| coverage-floor      | coding.md              | backlog   | CI enforces a minimum coverage of 80 percent, blocking        | Enforce 80 percent coverage floor                  |
| privacy-scan        | privacy.md             | blocking  | No secrets or personal data anywhere in the repository        | Remove secrets or personal data                    |
| conventional-commit | git.md                 | backlog   | Commit messages follow Conventional Commits; lint enforced    | Enforce Conventional Commits                       |
