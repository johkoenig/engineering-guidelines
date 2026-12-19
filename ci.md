<!-- SPDX-License-Identifier: MIT -->
<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# CI/CD conventions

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
