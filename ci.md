<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# CI/CD conventions

- **EG-CI-01.** Every pull request and every push to `main` is covered by blocking quality gates; merging before a green run is forbidden. Multiple workflows
  are allowed and encouraged: split large verification processes into parallel jobs or workflows so that fast gates (lint, type checks) stay fast and slow
  integration tests are isolated, and use matrix jobs over environment dimensions (for example supported platform versions) to parallelize checks. (enforced:
  pipeline)
- **EG-CI-02.** All quality gates run in the pipeline: tests, coverage floor, lint, type checks, Semgrep and CodeQL (see [Security conventions](security.md)).
  (enforced: pipeline)
- **EG-CI-03.** Workflow permissions are least-privilege, and `persist-credentials: false` is the default. (enforced: review)
- **EG-CI-04.** Issue and pull request templates are provided (`.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`). Enforced by the repo-contract
  check. (enforced: pipeline)
- **EG-CI-05.** Every pull request to `main` requires at least one human review before merging; what the review checks is defined in
  [Code review conventions](code-review.md). Enforced by the required-approvals ruleset. (enforced: pipeline)
- **EG-CI-06.** Deployment pipelines trigger only on release tags (`vX.Y.Z`), never on pushes to `main`. (enforced: pipeline)
- **EG-CI-07.** Before every push, run the applicable repository-wide CI gates with their pinned tooling; a subset of checks is not evidence of equivalence.
  After every push, verify that all required runs exist for the exact head SHA. Missing or stale runs are reported as missing evidence, never as successful
  verification. (enforced: pipeline)
- **EG-CI-08.** After merging, verify the `main` pipeline on the exact merge commit and record the merge commit and non-sensitive run links at the authoritative
  issue. Post-merge security screening follows [EG-SEC-13](security.md#post-merge-screening). (enforced: review)

Example revision evidence: required run links name head SHA `0123456789abcdef0123456789abcdef01234567`, and every skipped or unavailable check is listed as not
run. A green run for `89abcdef0123456789abcdef0123456789abcdef` does not verify that head SHA.
