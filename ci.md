<!-- SPDX-License-Identifier: MIT -->

# CI/CD conventions

Every rule carries a stable ID (`EG-CI-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number. Deleted and migrated IDs are never reused.

- **EG-CI-01.** There is a single quality-gate workflow that runs on every pull request
  and every push to `main`. Merging before a green run is forbidden.
  (enforced: pipeline)
- **EG-CI-02.** All quality gates run in the pipeline: tests, coverage floor, lint,
  type checks, Semgrep and CodeQL (see [Security conventions](security.md)).
  (enforced: pipeline)
- **EG-CI-03.** Workflow permissions are least-privilege, and
  `persist-credentials: false` is the default. (enforced: review)
- **EG-CI-04.** Issue and pull request templates are provided
  (`.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`). Enforced by the
  repo-contract check. (enforced: pipeline)
- **EG-CI-06.** Every pull request to `main` requires at least one human review
  before merging; what the review checks is defined in
  [Code review conventions](code-review.md). Enforced by the required-approvals
  ruleset. (enforced: pipeline)
- **EG-CI-07.** Deployment pipelines trigger only on release tags (`vX.Y.Z`), never
  on pushes to `main`. (enforced: pipeline)
- **EG-CI-08.** A CI job split out of a monolithic job must rebuild the full
  environment: sync the whole workspace (`uv sync --all-packages --frozen`) as
  setup or run commands with workspace-wide scope (`uv run --all-packages`).
  A member-scoped invocation (`uv run --directory <member>`) misses
  workspace-root dependencies. (enforced: pipeline)
- **EG-CI-09.** A push to an open pull request branch does not guarantee that a workflow
  run was created. After every push, verify that check-runs exist for the new head SHA
  (commits check-runs API, or actions runs filtered by `head_sha`); if none appear
  within a short window, retrigger explicitly (local rebase plus `--force-with-lease`
  push, or an empty commit). CI is never reported green based on runs of a previous
  head SHA. (convention)
- **EG-CI-10.** Before choosing a validation path, read the workflow's `on:` block:
  when `push` is restricted to `main`, pushing a feature branch triggers zero runs
  and the temporary internal pull request against the fork's `main` is the primary
  validation path, not a fallback. (convention)
- **EG-CI-11.** A red CI cell is never ignored by assumption. A failure that looks
  unrelated is confirmed against a completed run of the base branch (same workflow,
  identical cell) before it is excluded from the green criterion, and the confirming
  run is cited. Confirmed pre-existing failures are kept in a written per-project
  list. (convention)
- **EG-CI-12.** A local composite action (`uses: ./...`) must not contain the checkout:
  GitHub resolves it from the workspace before any of its steps run, so every job
  using it runs the pinned `actions/checkout` as its own first step. When actionlint
  and zizmor conflict on the self-repository syntax, the actionlint pin wins: keep
  `./...` and suppress the zizmor hint inline (`# zizmor: ignore[self-repository]`)
  with a comment naming the reason. (enforced: pipeline)
- **EG-CI-13.** A change that renames or splits CI checks updates the branch rulesets
  requiring them in the same change window; the pull request body carries the exact new
  check-name list as a manual owner step (rulesets are repository settings and are
  typically not mutable by agent sessions). The canonical list of required check names
  lives in the repository documentation. (convention)
- **EG-CI-14.** File lists in workflow `run:` steps avoid unquoted `$(...)` command
  substitutions (actionlint shellcheck SC2046 fails the workflow-lints gate); pipe
  through `xargs` with git pathspec excludes instead. (enforced: pipeline)
