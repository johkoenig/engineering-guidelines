<!-- SPDX-License-Identifier: MIT -->

# CI/CD conventions

Every rule carries a stable ID (`EG-CI-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number.

- **EG-CI-01.** There is a single quality-gate workflow that runs on every pull request
  and every push to `main`. Merging before a green run is forbidden.
  (enforced: pipeline)
- **EG-CI-02.** All quality gates run in the pipeline: tests, coverage floor, lint,
  type checks, Semgrep and CodeQL (see [Security conventions](security.md)).
  (enforced: pipeline)
- **EG-CI-03.** Workflow permissions are least-privilege, and
  `persist-credentials: false` is the default. (enforced: review)
- **EG-CI-04.** Issue and pull request templates are provided
  (`.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`).
  (convention)
- **EG-CI-05.** Pull requests have no size limit; large refactorings may change many
  lines. (convention)
- **EG-CI-06.** Every pull request to `main` requires at least one human review
  before merging; what the review checks is defined in
  [Code review conventions](code-review.md). (enforced: review)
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
