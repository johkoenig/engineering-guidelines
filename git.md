# Git conventions

## Project status: playground (pre-1.0)

- A repository that has no release version yet, or is at MAJOR version 0, is a playground
  per Semantic Versioning: everything may still change without a major bump.
- In the playground state, direct pushes to `main` by the repository owner are permitted.
  All other rules of this document (Conventional Commits, branch naming, issue-first
  changes) apply without exception.
- With the first release, at the latest with `v1.0.0`, the playground ends: branch
  protection is activated and every change goes through a pull request as described below.

## Self-application

- This rule set applies to the repository that hosts it in the same way as to every
  consuming project. The guidelines repository follows its own rules; there is no
  divergence between the rules and the repository they live in.

## Commit messages

- Use [Conventional Commits](https://www.conventionalcommits.org/): `<type>(<scope>): <subject>`.
  The scope is mandatory.
- Allowed types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`,
  `chore`, `revert`.
- Write the subject in English, in imperative mood, without a trailing period, at most 72
  characters long.
- Separate the subject from the body with one blank line. Wrap the body at 160 characters.

## Semantic versioning

- Version numbers follow [Semantic Versioning](https://semver.org/): `MAJOR.MINOR.PATCH`.
- Release tags are prefixed with `v`, for example `v1.2.3`.
- Pre-release versions are allowed (for example `v1.2.3-alpha.1`, `v1.2.3-rc.1`) and are marked as
  pre-releases on GitHub; only full releases carry release notes.
- The version bump is derived from the commit types since the last release:

| Conventional commit      | Meaning                                | Version bump   |
|--------------------------|----------------------------------------|----------------|
| `feat`                   | New backwards-compatible functionality | MINOR          |
| `fix`                    | Backwards-compatible bug fix           | PATCH          |
| `BREAKING CHANGE` footer | Incompatible change                    | MAJOR          |
| any other type           | No release triggered by itself         | none           |

## Branching

- `main` is the current development version. From the first release onwards it is never
  committed to directly; every change goes through a pull request (see
  [Project status: playground](#project-status-playground-pre-10)).
- `main` must never be broken: every pull request must pass CI before it is merged.
- Work branches are named `<initials>/<issue-number>-<short-description>`, for example
  `jk/42-fix-login-timeout`. Without an issue, use `<initials>/<short-description>`.
- Branch names use lowercase kebab-case.
- Release branches are named `release/vX.Y.Z` (for example `release/v1.3.0`) and are locked and
  tagged when the release is finalized.
- Other branches created automatically by pipelines use the prefix `maint/`, for example
  `maint/finalize-release/v1.3.0` and `maint/bump-version/v1.4.0` (the version in the name is the
  next development version). Human work branches never use the `maint/` prefix.
- Delete-on-merge is enabled: when a pull request is merged, its branch is deleted automatically.

## Protected branches

- `main` is protected: no direct pushes, no force pushes, pull requests with passing CI only.
  This applies from the first release onwards (see [Project status: playground](#project-status-playground-pre-10)).
- Rule violations are blocking: CI fails on violations, it never only warns.
- Auto-merge is enabled for pull requests to `main`; every pull request requires at least one
  human review. This also applies to dependency update pull requests.
- Release branches (`release/*`, see below) are reserved and protected once they exist: after a
  release is finalized, the release branch is locked against direct pushes.

## Releases and tags

- Releases follow the GitHub standard: each release is a git tag `vX.Y.Z` plus a GitHub release
  created from that tag. Tags are set automatically by the release pipeline; signing is not
  required, the pipeline identity is the trust anchor.
- `main` never carries a release version. It always holds the next development version (for
  example `1.3.0-SNAPSHOT` or `1.3.0.dev0`).
- Starting a release is a pipeline run triggered only by a repository administrator. The pipeline
  automatically creates the release branch `release/vX.Y.Z` from `main` with the version
  set to the release candidate `X.Y.Z-rc.1`, tags `vX.Y.Z-rc.1` as a pre-release, and bumps `main` to
  the next development version via an automated pull request from `maint/bump-version/vX.Y.Z` that
  auto-merges after green CI. No manual steps.
- Release candidates are tested on the maintenance branch. Fixes during the RC phase are merged
  into `release/vX.Y.Z` via pull requests and cherry-picked to `main`.
- Finalizing a release is a pull request, not a manual commit: branch `maint/finalize-release/vX.Y.Z`
  off `release/vX.Y.Z`, change the version from `X.Y.Z-rc.1` to `X.Y.Z`, and open a pull request
  that requires approval from all responsible reviewers (enforced via CODEOWNERS and required
  reviews). Once approved with green CI, it auto-merges; the merge triggers the tag `vX.Y.Z`, the
  GitHub release, the automatic lock of the release branch, and the deployment chain.
- Release branches remain forever and stay locked. Hotfixes are developed on work branches off the
  release branch and merged back into `main`.
- The release pipeline is implemented as a custom, admin-triggered workflow (as in the reference
  projects). Release frameworks such as `release-please` or `semantic-release` are not used: their
  model (release PR into `main`, or automatic release on push) conflicts with this flow. The
  pipeline generates the changelog from the Conventional Commits since the last tag.

## Issues and pull requests

- No pull request without an issue: every pull request references the issue it resolves, for
  example `Closes #42`. Exceptions are only trivial fixes that cannot reasonably be discussed
  first (typos, link repairs); state the reason in the pull request.
- Issues and pull requests use the standard label set:

| Category   | Labels                                                           |
|------------|------------------------------------------------------------------|
| Type       | `bug`, `enhancement`, `documentation`, `question`                |
| Area       | `dependencies`, `ci`, `ui`, `security`, `testing`, `performance` |
| Status     | `duplicate`, `invalid`, `wontfix`                                |

- Every issue and pull request carries at least one type label and, where applicable, one area
  label.

## Development versions by language
The version on `main` is always the next development version, following the standard of the
programming language:

- Java (Maven/Gradle): `main` carries the next release as a SNAPSHOT version, for example
  `1.3.0-SNAPSHOT`. The release itself is `1.3.0`, tagged `v1.3.0`.
- Python (PEP 440): `main` carries the next release as a development release, for example
  `1.3.0.dev0`. The release itself is `1.3.0`, tagged `v1.3.0`.
- The bump to the next development version happens automatically as part of the release start (see
  Releases and tags), never by a manual direct push to `main`.
