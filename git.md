# Git conventions

Every rule carries a stable ID (`EG-GIT-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number.

## Project status: playground (pre-1.0)

- **EG-GIT-01.** A repository that has no release version yet, or is at MAJOR version 0,
  is a playground per Semantic Versioning: everything may still change without a major
  bump. (convention)
- **EG-GIT-02.** In the playground state, direct pushes to `main` by the repository
  owner are permitted. All other rules of this document (Conventional Commits, branch
  naming, issue-first changes) apply without exception. (convention)
- **EG-GIT-03.** Direct pushes to `main` in the playground state apply to private
  repositories only. Public repositories use pull requests for every change,
  regardless of the version phase. (convention) #7
- **EG-GIT-04.** With the first release, at the latest with `v1.0.0`, the playground
  ends: branch protection is activated and every change goes through a pull request as
  described below. (enforced: pipeline)

## Self-application

- **EG-GIT-05.** This rule set applies to the repository that hosts it in the same way
  as to every consuming project. The guidelines repository follows its own rules; there
  is no divergence between the rules and the repository they live in. (convention)

## Commit messages

- **EG-GIT-06.** Use [Conventional Commits](https://www.conventionalcommits.org/):
  `<type>(<scope>): <subject>`. The scope is mandatory. (enforced: pipeline)
- **EG-GIT-07.** Allowed types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`,
  `test`, `build`, `ci`, `chore`, `revert`. (enforced: pipeline)
- **EG-GIT-08.** Write the subject in English, in imperative mood, without a trailing
  period, at most 72 characters long. (enforced: pipeline)
- **EG-GIT-09.** Separate the subject from the body with one blank line. Wrap the body
  at 160 characters. (enforced: pipeline)

## Semantic versioning

- **EG-GIT-10.** Version numbers follow [Semantic Versioning](https://semver.org/):
  `MAJOR.MINOR.PATCH`. (enforced: pipeline)
- **EG-GIT-11.** Release tags are prefixed with `v`, for example `v1.2.3`.
  (enforced: pipeline)
- **EG-GIT-12.** Pre-release versions are allowed (for example `v1.2.3-alpha.1`,
  `v1.2.3-rc.1`) and are marked as pre-releases on GitHub; only full releases carry
  release notes. (convention)
- **EG-GIT-13.** The version bump is derived from the commit types since the last
  release: (enforced: pipeline)

| Conventional commit      | Meaning                                | Version bump   |
|--------------------------|----------------------------------------|----------------|
| `feat`                   | New backwards-compatible functionality | MINOR          |
| `fix`                    | Backwards-compatible bug fix           | PATCH          |
| `BREAKING CHANGE` footer | Incompatible change                    | MAJOR          |
| any other type           | No release triggered by itself         | none           |

## Branching

- **EG-GIT-14.** `main` is the current development version. From the first release
  onwards it is never committed to directly; every change goes through a pull request
  (see [Project status: playground](#project-status-playground-pre-10)).
  (enforced: pipeline)
- **EG-GIT-15.** `main` must never be broken: every pull request must pass CI before it
  is merged. (enforced: pipeline)
- **EG-GIT-16.** Work branches are named `<initials>/<issue-number>-<short-description>`,
  for example `jk/42-fix-login-timeout`. Without an issue, use
  `<initials>/<short-description>`. (convention)
- **EG-GIT-17.** Branch names use lowercase kebab-case. (convention)
- **EG-GIT-18.** Release branches are named `release/vX.Y.Z` (for example
  `release/v1.3.0`) and are locked and tagged when the release is finalized.
  (enforced: pipeline)
- **EG-GIT-19.** Other branches created automatically by pipelines use the prefix
  `maint/`, for example `maint/finalize-release/v1.3.0` and `maint/bump-version/v1.4.0`
  (the version in the name is the next development version). Human work branches never
  use the `maint/` prefix. (convention)
- **EG-GIT-20.** Delete-on-merge is enabled: when a pull request is merged, its branch
  is deleted automatically. (convention)

## Protected branches

- **EG-GIT-21.** `main` is protected: no direct pushes, no force pushes, pull requests
  with passing CI only. This applies from the first release onwards (see
  [Project status: playground](#project-status-playground-pre-10)).
  (enforced: pipeline)
- **EG-GIT-22.** Rule violations are blocking: CI fails on violations, it never only
  warns. (enforced: pipeline)
- **EG-GIT-23.** Auto-merge is enabled for pull requests to `main`; every pull request
  requires at least one human review. This also applies to dependency update pull
  requests. (enforced: pipeline)
- **EG-GIT-24.** Release branches (`release/*`) are reserved and protected once they
  exist: after a release is finalized, the release branch is locked against direct
  pushes. (enforced: pipeline)

## Releases and tags

- **EG-GIT-25.** Releases follow the GitHub standard: each release is a git tag
  `vX.Y.Z` plus a GitHub release created from that tag. Tags are set automatically by
  the release pipeline; signing is not required, the pipeline identity is the trust
  anchor. (enforced: pipeline)
- **EG-GIT-26.** `main` never carries a release version. It always holds the next
  development version (for example `1.3.0-SNAPSHOT` or `1.3.0.dev0`). (convention)
- **EG-GIT-27.** Starting a release is a pipeline run triggered only by a repository
  administrator. The pipeline automatically creates the release branch `release/vX.Y.Z`
  from `main` with the version set to the release candidate `X.Y.Z-rc.1`, tags
  `vX.Y.Z-rc.1` as a pre-release, and bumps `main` to the next development version via
  an automated pull request from `maint/bump-version/vX.Y.Z` that auto-merges after
  green CI. No manual steps. (enforced: pipeline)
- **EG-GIT-28.** Release candidates are tested on the maintenance branch. Fixes during
  the RC phase are merged into `release/vX.Y.Z` via pull requests and cherry-picked to
  `main`. (convention)
- **EG-GIT-29.** Finalizing a release is a pull request, not a manual commit: branch
  `maint/finalize-release/vX.Y.Z` off `release/vX.Y.Z`, change the version from
  `X.Y.Z-rc.1` to `X.Y.Z`, and open a pull request that requires approval from all
  responsible reviewers (enforced via CODEOWNERS and required reviews). Once approved
  with green CI, it auto-merges; the merge triggers the tag `vX.Y.Z`, the GitHub
  release, the automatic lock of the release branch, and the deployment chain.
  (enforced: pipeline)
- **EG-GIT-30.** Release branches remain forever and stay locked. Hotfixes are developed
  on work branches off the release branch and merged back into `main`. (convention)
- **EG-GIT-31.** The release pipeline is implemented as a custom, admin-triggered
  workflow (as in the reference projects). Release frameworks such as `release-please`
  or `semantic-release` are not used: their model (release PR into `main`, or automatic
  release on push) conflicts with this flow. The pipeline generates the changelog from
  the Conventional Commits since the last tag. (convention)
- **EG-GIT-32.** Never use `git describe` to determine the last release when release
  tags live on unmerged release branches: it walks the history of the current branch and
  misses tags that only exist on release branches. Read the version from the release
  branch manifest or the GitHub release list instead. (convention) #18

## Issues and pull requests

- **EG-GIT-33.** No pull request without an issue: every pull request references the
  issue it resolves, for example `Closes #42`. Exceptions are only trivial fixes that
  cannot reasonably be discussed first (typos, link repairs); state the reason in the
  pull request. (enforced: review)
- **EG-GIT-34.** Issues and pull requests use the standard label set: (convention)

| Category   | Labels                                                           |
|------------|------------------------------------------------------------------|
| Type       | `bug`, `enhancement`, `documentation`, `question`                |
| Area       | `dependencies`, `ci`, `ui`, `security`, `testing`, `performance` |
| Status     | `duplicate`, `invalid`, `wontfix`                                |

- **EG-GIT-35.** Every issue and pull request carries at least one type label and, where
  applicable, one area label. (convention)
- **EG-GIT-36.** When a pull request is no longer based on the current head of its base
  branch, update it manually: merge the base branch into the feature branch or rebase
  the feature branch onto the base head, per the repository's convention, and push the
  update. Promptly after the base moves significantly (at the latest before review
  completion or merge); never rely on automatic branch updates. CI must be green again
  after the update before the pull request merges. (enforced: review) #8
- **EG-GIT-37.** The GitHub API cannot approve your own pull request: plan the required
  human review as a real human step. CLI-based merging may additionally be blocked by
  the token scope; verify the token scope before automating merges. (convention) #13

## Contributing to foreign repositories

- **EG-GIT-38.** Work branches for fork-based contributions branch from the current
  upstream `main`, never from a stale fork `main`; synchronize the fork before
  creating the branch. (convention)
- **EG-GIT-39.** A pull request against a foreign repository is only opened when the
  branch, based on the current upstream `main`, is fully implemented and all checks
  have passed green in the own environment. Preferred: validation directly on the fork
  branch (fork workflows run on every push). Fallback: a temporary internal pull request
  against the fork's own `main` triggers the checks and is discarded after validation.
  The upstream pipeline is never the test run. After the upstream pull request is
  opened, commits only answer review comments, never pipeline failures; a red upstream
  pipeline is reproduced and fixed in the own environment. (enforced: review) #19
- **EG-GIT-40.** Before rebasing a fork branch, check whether fork `main` and upstream
  `main` are content-identical (`git diff` empty) but hash-diverged. If so, rebase with
  `git rebase --onto <upstream-main> <old-fork-main> <branch>`, verify the resulting tree
  is unchanged (`git diff <old-tip> <branch>` empty), and force-push with
  `--force-with-lease`. (convention) #23
- **EG-GIT-41.** Before re-implementing a closed, unmerged pull request, fetch
  `refs/pull/<n>/head` from the repository the pull request targeted; GitHub keeps that
  ref even after the pull request is closed and the source branch is deleted. Verify the
  recovered base tree against the current `main`; when the trees are identical,
  cherry-pick the pull request's own commits. (convention) #25

## Development versions by language

The version on `main` is always the next development version, following the standard of
the programming language:

- **EG-GIT-42.** Java (Maven/Gradle): `main` carries the next release as a SNAPSHOT
  version, for example `1.3.0-SNAPSHOT`. The release itself is `1.3.0`, tagged
  `v1.3.0`. (convention)
- **EG-GIT-43.** Python (PEP 440): `main` carries the next release as a development
  release, for example `1.3.0.dev0`. The release itself is `1.3.0`, tagged `v1.3.0`.
  (convention)
- **EG-GIT-44.** The bump to the next development version happens automatically as part
  of the release start (see Releases and tags), never by a manual direct push to
  `main`. (enforced: pipeline)
