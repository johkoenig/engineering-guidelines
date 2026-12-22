<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Git conventions

## Commit messages

- **EG-GIT-01.** Use [Conventional Commits](https://www.conventionalcommits.org/): `<type>(<scope>): <subject>`. The scope is mandatory. (enforced: pipeline)
- **EG-GIT-02.** Allowed types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`. (enforced: pipeline)
- **EG-GIT-03.** The subject is written in English, imperative mood, without a trailing period, at most 72 characters; the body is separated by one blank line
  and wrapped at 160 characters. (enforced: pipeline)

## Semantic versioning

- **EG-GIT-04.** Version numbers follow [Semantic Versioning](https://semver.org/): `MAJOR.MINOR.PATCH`. (enforced: pipeline)
- **EG-GIT-05.** Release tags are prefixed with `v`, for example `v1.2.3`. (enforced: pipeline)
- **EG-GIT-06.** Pre-release versions are allowed (for example `v1.2.3-alpha.1`, `v1.2.3-rc.1`) and are marked as pre-releases on GitHub; only full releases
  carry release notes. The suffix `-dev.N` marks the development state on `main` between releases and is never tagged. (convention)
- **EG-GIT-07.** The version bump is derived from the commit types since the last release: (enforced: pipeline)

| Conventional commit      | Meaning                                | Version bump |
|------------------------|--------------------------------------|------------|
| `feat`                   | New backwards-compatible functionality | MINOR        |
| `fix`                    | Backwards-compatible bug fix           | PATCH        |
| `BREAKING CHANGE` footer | Incompatible change                    | MAJOR        |
| any other type           | No release triggered by itself         | none         |

- **EG-GIT-08.** Determine the last release from the GitHub releases list or the project's version manifest, never from `git describe`: release tags can live on
  branches that are not reachable from the current branch's history. (convention)

## Branching

- **EG-GIT-09.** `main` is protected: no direct pushes, no force pushes; every change goes through a pull request with passing CI. (enforced: pipeline)
- **EG-GIT-10.** Public repositories use pull requests for every change, regardless of the project's version phase. (convention)
- **EG-GIT-11.** `main` must never be broken: every pull request must pass CI before it is merged. (enforced: pipeline)
- **EG-GIT-12.** Work branches are named `<prefix>/<issue-number>-<short-description>` or, without an issue, `<prefix>/<short-description>`. The prefix is
  either the author's initials (one to four lowercase letters, for example `ab/42-fix-login-timeout`) or a technical prefix: `fix`, `feat`, `feature`,
  `release`, `maint`, `dependabot`, `chore`, `vibe`. The executable pattern lives in [`tools/check_branch_name.py`](tools/check_branch_name.py); a branch-name
  ruleset mirroring this rule must use the same prefix set and lowercase kebab-case pattern. (enforced: pipeline)
- **EG-GIT-13.** Branch names use lowercase kebab-case, enforced by the same executable check as EG-GIT-12 and any mirroring branch-name ruleset. (enforced:
  pipeline)
- **EG-GIT-14.** Delete-on-merge is enabled: when a pull request is merged, its branch is deleted automatically. (convention)
- **EG-GIT-15.** In public repositories, `main` is protected without exception — no direct pushes and no force pushes, regardless of the project's version
  phase. (enforced: pipeline)

## Issues and pull requests

- **EG-GIT-16.** No pull request without an issue: every pull request references the issue it resolves, for example `Closes #42`. Exceptions are only trivial
  fixes that cannot reasonably be discussed first (typos, link repairs); state the reason in the pull request. Enforced by a pull-request body check in CI.
  (enforced: pipeline)

- **EG-GIT-17.** Native GitHub issue types and labels are independent metadata layers. Every issue has exactly one native type: `Bug` for unexpected or
  incorrect behavior, `Feature` for new functionality, or `Task` for a bounded work package such as tests, documentation, an audit, a release, or coordination.
  Every issue and pull request carries at least one type label and, where applicable, one or more area labels: (enforced: pipeline)

  - Type: `bug`, `enhancement`, `documentation`, `question`
  - Area: `dependencies`, `ci`, `ui`, `security`, `testing`, `performance`
  - Status: `duplicate`, `invalid`, `wontfix`

  The two layers have no rigid one-to-one mapping. In particular, `Task` does not imply `documentation`; type and area labels retain their own meaning. Issue
  templates set the native type and an initial type label only where that choice is unambiguous. Pull-request type labels are validated by the CI workflow after
  pull-request changes. Issues cannot be gated at creation, so the [issue triage workflow](.github/workflows/issue.yaml) labels untriaged issues with
  `needs-triage` and posts guidance instead of failing, and removes the label once the metadata is complete — both layers are still never inferred from each
  other. Examples:

  - `Bug` + `bug` + `ci`: a reproducible failure in a CI workflow.
  - `Feature` + `enhancement` + `dependencies`: a new dependency-update capability.
  - `Task` + `enhancement` + `testing`: contract tests for an existing export feature, which is explicitly not a documentation-only task.

  For an existing issue that has labels but no native type, a maintainer selects the type from the actual work, for example with
  `gh issue edit 123 --type Task`, and reviews the labels separately. Automation must not guess a native type from labels; this is the backfill path for
  existing issues.

- **EG-GIT-18.** Update a pull request manually when its base branch advances: merge or rebase per the repository's convention and push. Never rely on automatic
  branch updates. CI must be green after the update. Enforced by the ruleset setting that requires branches to be up to date before merging. (enforced:
  pipeline)

- **EG-GIT-19.** Every pull request requires a human review; the author never approves their own change **if somebody else is available to cross-check it**. In
  single-maintainer repositories, self-approval is permitted. If merges are automated, verify the tooling's permissions first. Enforced by the
  required-approvals ruleset. (enforced: pipeline)

- **EG-GIT-20.** Every repository has a `.github/CODEOWNERS` file that assigns review ownership for the repository's areas. Enforced by the repo-contract check.
  (enforced: pipeline)

- **EG-GIT-21.** The commit message follows the standard structure: headline (`<type>(<scope>): <subject>`), one blank line, body, one blank line, then trailers
  at the very bottom in standard git trailer format (`Token: Value`, one per line, parsed by `git interpret-trailers`). The commit **Author** is git metadata
  only and never a line in the message text. **Without AI assistance**, the human developer is the Author (metadata) and no authorship trailers are added; the
  message ends after the body. **With AI assistance**, two authorship variants are allowed:

  - **Variant A — human developer is the Author** (metadata): a single `Assisted-by: <model>` line at the bottom, after headline and body. The tool name and
    email are omitted (Nextcloud AI Policy compatible).
  - **Variant B — AI tool is the Author** (metadata): the human developer is credited via `Co-Authored-By: <Name> <Email>`, followed directly by the specific
    **model** on its own line: `AI: <model>`. Both lines sit at the bottom, after headline and body.

  (convention)

Example without AI assistance (Author metadata: `Example Developer <dev@example.com>`, no trailers):

```text
feat(scope): add login endpoint

Body text explaining the change.
```

Example with AI assistance, Variant A — human developer as Author (Author metadata: `Example Developer <dev@example.com>`):

```text
feat(scope): add login endpoint

Body text explaining the change.

Assisted-by: example-model-1-0
```

Example with AI assistance, Variant B — AI tool as Author (Author metadata: `Example Tool <tool@example.com>`):

```text
feat(scope): add login endpoint

Body text explaining the change.

Co-Authored-By: Example Developer <dev@example.com>
AI: example-model-1-0
```

- **EG-GIT-22.** `Signed-off-by` tags (DCO sign-offs) must come from a human, never from an AI agent. Only humans can legally certify the Developer Certificate
  of Origin. (enforced: review)

- **EG-GIT-23.** Fully AI-authored commits are permitted, but a human must always appear in the commit (as Author or Co-Author) and in the pull request, and
  carries responsibility for everything submitted. AI agents must not act on their own. (enforced: review)
