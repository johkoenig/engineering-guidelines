<!-- SPDX-License-Identifier: MIT -->

# Git conventions

Every rule carries a stable ID (`EG-GIT-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number. Deleted and migrated IDs are never reused.

## Commit messages

- **EG-GIT-01.** Use [Conventional Commits](https://www.conventionalcommits.org/):
  `<type>(<scope>): <subject>`. The scope is mandatory. (enforced: pipeline)
- **EG-GIT-02.** Allowed types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`,
  `test`, `build`, `ci`, `chore`, `revert`. (enforced: pipeline)
- **EG-GIT-03.** Write the subject in English, in imperative mood, without a trailing
  period, at most 72 characters long. (enforced: pipeline)
- **EG-GIT-04.** Separate the subject from the body with one blank line. Wrap the body
  at 160 characters. (enforced: pipeline)

## Semantic versioning

- **EG-GIT-05.** Version numbers follow [Semantic Versioning](https://semver.org/):
  `MAJOR.MINOR.PATCH`. (enforced: pipeline)
- **EG-GIT-06.** Release tags are prefixed with `v`, for example `v1.2.3`.
  (enforced: pipeline)
- **EG-GIT-07.** Pre-release versions are allowed (for example `v1.2.3-alpha.1`,
  `v1.2.3-rc.1`) and are marked as pre-releases on GitHub; only full releases carry
  release notes. (convention)
- **EG-GIT-08.** The version bump is derived from the commit types since the last
  release: (enforced: pipeline)

| Conventional commit      | Meaning                                | Version bump   |
|--------------------------|----------------------------------------|----------------|
| `feat`                   | New backwards-compatible functionality | MINOR          |
| `fix`                    | Backwards-compatible bug fix           | PATCH          |
| `BREAKING CHANGE` footer | Incompatible change                    | MAJOR          |
| any other type           | No release triggered by itself         | none           |

- **EG-GIT-09.** Determine the last release from the GitHub releases list or the
  project's version manifest, never from `git describe`: release tags can live on
  branches that are not reachable from the current branch's history.
  (convention)

## Branching

- **EG-GIT-10.** `main` is protected: no direct pushes, no force pushes; every change
  goes through a pull request with passing CI. (enforced: pipeline)
- **EG-GIT-11.** Public repositories use pull requests for every change, regardless of
  the project's version phase. (convention)
- **EG-GIT-12.** `main` must never be broken: every pull request must pass CI before it
  is merged. (enforced: pipeline)
- **EG-GIT-13.** Work branches are named `<initials>/<issue-number>-<short-description>`,
  for example `jk/42-fix-login-timeout`. Without an issue, use
  `<initials>/<short-description>`. Enforced by a branch-name ruleset.
  (enforced: pipeline)
- **EG-GIT-14.** Branch names use lowercase kebab-case, enforced by the same ruleset
  as EG-GIT-13. (enforced: pipeline)
- **EG-GIT-15.** Delete-on-merge is enabled: when a pull request is merged, its branch
  is deleted automatically. (convention)

## Issues and pull requests

- **EG-GIT-16.** No pull request without an issue: every pull request references the
  issue it resolves, for example `Closes #42`. Exceptions are only trivial fixes that
  cannot reasonably be discussed first (typos, link repairs); state the reason in the
  pull request. Enforced by a pull-request body check in CI. (enforced: pipeline)
- **EG-GIT-17.** Issues and pull requests use the standard label set; every issue and
  pull request carries at least one type label and, where applicable, one area label:
  (convention)
  - Type: `bug`, `enhancement`, `documentation`, `question`
  - Area: `dependencies`, `ci`, `ui`, `security`, `testing`, `performance`
  - Status: `duplicate`, `invalid`, `wontfix`

- **EG-GIT-19.** Update a pull request manually when its base branch advances: merge
  or rebase per the repository's convention and push. Never rely on automatic branch
  updates. CI must be green after the update. Enforced by the ruleset setting that
  requires branches to be up to date before merging. (enforced: pipeline)
- **EG-GIT-20.** Every pull request requires a human review; the author never
  approves their own change. If merges are automated, verify the tooling's permissions
  first. Enforced by the required-approvals ruleset. (enforced: pipeline)
- **EG-GIT-23.** Every repository has a `.github/CODEOWNERS` file that assigns review
  ownership for the repository's areas. Enforced by the repo-contract check.
  (enforced: pipeline)

## Contributing to foreign repositories

- **EG-GIT-21.** Base every contribution on the latest `main` of the target
  repository; synchronize before branching. (convention)
- **EG-GIT-22.** Validate locally before publishing anything: the branch is fully
  implemented and all checks pass green in the own environment before a pull request
  is opened. The target's pipeline is never the test run; after opening, commits only
  answer review comments. (enforced: review)
- **EG-GIT-24.** An upstream pull request from a fork branch is delivered as a
  one-click compare link:
  `https://github.com/<upstream-owner>/<repo>/compare/<base>...<fork-owner>:<branch>?expand=1`
  plus percent-encoded `title` and `body` (including the `Closes #<issue>` line).
  The pull request is never created in the upstream repository via the API on the
  user's behalf. (convention)
