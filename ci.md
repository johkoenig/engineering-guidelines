<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# CI/CD conventions

- **EG-CI-01.** Every pull request and every push to `main` is covered by blocking quality gates; merging before a green run is forbidden. Multiple workflows
  are allowed and encouraged: split large verification processes into parallel jobs or workflows so that fast gates (lint, type checks) stay fast and slow
  integration tests are isolated, and use matrix jobs over environment dimensions (for example supported platform versions) to parallelize checks. (enforced:
  pipeline)
- **EG-CI-02.** All quality gates run in the pipeline: tests, coverage floor, lint, type checks, Semgrep and CodeQL (see [Security conventions](security.md)).
  (enforced: pipeline)
- **EG-CI-03.** Workflow permissions are least-privilege, and `persist-credentials: false` is the default. (enforced: pipeline)
- **EG-CI-04.** Issue and pull request templates are provided (`.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`). Enforced by the repo-contract
  check. (enforced: pipeline)
- **EG-CI-05.** Every pull request to `main` requires at least one human review before merging; what the review checks is defined in
  [Code review conventions](code-review.md). Enforced by the required-approvals ruleset. (enforced: pipeline)
- **EG-CI-06.** Deployment pipelines trigger only on release tags (`vX.Y.Z`), never on pushes to `main`. (enforced: pipeline)
- **EG-CI-07.** Before every push, run the applicable repository-wide CI gates with their pinned tooling; a subset of checks is not evidence of equivalence.
  After every push, verify that all required runs exist and are green. Missing or stale runs are reported as missing evidence, never as successful verification.
  (enforced: pipeline)
- **EG-CI-08.** After merging, verify the `main` pipeline on the merge commit and record the merge commit and non-sensitive run links at the authoritative
  issue. Post-merge security screening follows [EG-SEC-13](security.md#post-merge-screening). (enforced: review)
- **EG-CI-09.** Every workflow job sets an explicit `name:` attribute that states what the job ensures (definition of done), prefixed with the enforced rule ID
  where a guideline rule is checked, followed by a colon (for example `EG-GIT-21: AI contributions are attributed`); a job without one shows its cryptic
  technical ID instead. The workflow name already forms the top level in the pull request checks list, so job names do not repeat it. Inner job names are
  display labels, not API contracts, and are never pinned as required status checks, so renaming them is a pure display change. Where a mechanical merge gate is
  wanted, the ruleset pins exactly one stable aggregate job per workflow (for example `EG-CI-01: all checks are green before merge`) that `needs:` all other
  jobs and fails when any of them is not green — inner renames then only touch its `needs:` list in the same change, and an aggregate rename updates the ruleset
  in the same change. The explicit-name convention is enforced by a pipeline check (for example `tools/check_workflow_job_names.py`). (enforced: pipeline)
