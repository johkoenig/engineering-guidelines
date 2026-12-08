# Git conventions

Every rule carries a stable ID (`EG-GIT-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number.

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
  `<initials>/<short-description>`. (convention)
- **EG-GIT-14.** Branch names use lowercase kebab-case. (convention)
- **EG-GIT-15.** Delete-on-merge is enabled: when a pull request is merged, its branch
  is deleted automatically. (convention)

## Issues and pull requests

- **EG-GIT-16.** No pull request without an issue: every pull request references the
  issue it resolves, for example `Closes #42`. Exceptions are only trivial fixes that
  cannot reasonably be discussed first (typos, link repairs); state the reason in the
  pull request. (enforced: review)
- **EG-GIT-17.** Issues and pull requests use the standard label set: (convention)

| Category   | Labels                                                           |
|------------|------------------------------------------------------------------|
| Type       | `bug`, `enhancement`, `documentation`, `question`                |
| Area       | `dependencies`, `ci`, `ui`, `security`, `testing`, `performance` |
| Status     | `duplicate`, `invalid`, `wontfix`                                |

- **EG-GIT-18.** Every issue and pull request carries at least one type label and, where
  applicable, one area label. (convention)
- **EG-GIT-19.** When a pull request is no longer based on the current head of its base
  branch, update it manually: merge the base branch into the feature branch or rebase
  the feature branch onto the base head, per the repository's convention, and push the
  update. Promptly after the base moves significantly (at the latest before review
  completion or merge); never rely on automatic branch updates. CI must be green again
  after the update before the pull request merges. (enforced: review)
- **EG-GIT-20.** The GitHub API cannot approve your own pull request: plan the required
  human review as a real human step. CLI-based merging may additionally be blocked by
  the token scope; verify the token scope before automating merges. (convention)

## Contributing to foreign repositories

- **EG-GIT-21.** Work branches for fork-based contributions branch from the current
  upstream `main`, never from a stale fork `main`; synchronize the fork before
  creating the branch. (convention)
- **EG-GIT-22.** A pull request against a foreign repository is only opened when the
  branch, based on the current upstream `main`, is fully implemented and all checks
  have passed green in the own environment. Preferred: validation directly on the fork
  branch (fork workflows run on every push). Fallback: a temporary internal pull request
  against the fork's own `main` triggers the checks and is discarded after validation.
  The upstream pipeline is never the test run. After the upstream pull request is
  opened, commits only answer review comments, never pipeline failures; a red upstream
  pipeline is reproduced and fixed in the own environment. (enforced: review)
- **EG-GIT-23.** Before rebasing a fork branch, check whether fork `main` and upstream
  `main` are content-identical (`git diff` empty) but hash-diverged. If so, rebase with
  `git rebase --onto <upstream-main> <old-fork-main> <branch>`, verify the resulting tree
  is unchanged (`git diff <old-tip> <branch>` empty), and force-push with
  `--force-with-lease`. (convention)
- **EG-GIT-24.** Before re-implementing a closed, unmerged pull request, fetch
  `refs/pull/<n>/head` from the repository the pull request targeted; GitHub keeps that
  ref even after the pull request is closed and the source branch is deleted. Verify the
  recovered base tree against the current `main`; when the trees are identical,
  cherry-pick the pull request's own commits. (convention)
