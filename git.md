# Git conventions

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

- `main` is the current development version. It is never committed to directly; every change
  goes through a pull request.
- `main` must never be broken: every pull request must pass CI before it is merged.
- Work branches are named `<initials>/<issue-number>-<short-description>`, for example
  `jk/42-fix-login-timeout`. Without an issue, use `<initials>/<short-description>`.
- Branch names use lowercase kebab-case.
- Delete-on-merge is enabled: when a pull request is merged, its branch is deleted automatically.

## Protected branches

- `main` is protected: no direct pushes, no force pushes, pull requests with passing CI only.
- Rule violations are blocking: CI fails on violations, it never only warns.
- Auto-merge is enabled for pull requests to `main`; every pull request requires at least one
  human review. This also applies to dependency update pull requests.
- Release branches (see below) are reserved and protected once they exist: after a release is
  cut, the release branch is locked against direct pushes.

## Releases and tags

- Releases follow the GitHub standard: each release is a git tag `vX.Y.Z` plus a GitHub release
  created from that tag.
- `main` never carries a release version. It always holds the next development version (for
  example `1.3.0-SNAPSHOT` or `1.3.0.dev0`).
- A release is cut only by a repository administrator: branch `release/vX.Y.Z` off `main`, set the
  release version on that branch (SNAPSHOT suffix or `.dev0` removed), tag `vX.Y.Z` on that
  commit, create the GitHub release, then lock the branch permanently.
- Release branches remain forever and stay locked. Hotfixes are developed on work branches off the
  release branch and merged back into `main`.
- `release-please` drafts each release (version bump and changelog) as a pull request. The
  administrator applies it on the release branch instead of merging it into `main`, so a release
  is never cut automatically on a push to `main`.

## Issues and pull requests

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
- After a release, the bump to the next development version (for example `1.3.0` → `1.4.0-SNAPSHOT`)
  also goes through a pull request, never a direct push to `main`.
