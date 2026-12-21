---
name: orchestrate-dev-stream
description: >-
  Orchestrate an end-to-end development stream for a coding project: turn a rough idea into a
  specification, a GitHub issue, delegate implementation to a code session, run a cross-check
  with live tests, update issue/PR, merge, and run a security screening. Use when the user wants
  to drive a feature or bugfix from idea to released state.
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# DevStream

End-to-end orchestration of a development stream. The pipeline is deterministic: the steps and their order are fixed. The orchestrator's job is to keep the
stream moving through the states below without waiting for the user to push it forward. The user is only needed for decisions, not for sequencing.

## Principles

- **Single source of truth is GitHub.** Issues, PRs, milestones, and comments are the state carriers. Never track pipeline state in chat memory; read it from
  the repo before acting.
- **Spec before issue.** An issue is created only once every point is 100% clear. Until then, ask targeted questions.
- **Standard specification.** Every feature gets the 8-point spec: overview, constraints, functional requirements, non-functional requirements, architecture and
  data model, tests and QA, GitHub setup, planning.
- **Language and privacy.** Issues, PRs, and all repo content in English. No personal data, real hostnames, real paths, or anything that allows conclusions
  about real infrastructure. Always use dummy data.
- **No confirmation loops.** Once the user has approved the plan, execute the remaining steps without further asking. Report at the end.

## Pipeline

1. **Clarify.** Extract requirements from the user's request. Resolve ambiguities with targeted questions before anything else.
1. **Specify.** Write the 8-point standard specification.
1. **Issue.** Create the GitHub issue (English), attach the spec, set milestone and labels. Reference upstream issues when relevant.
1. **Implement.** Hand the issue to a code session (Vibe Code CLI or similar). The issue text is the complete work order; the code session works from the issue,
   not from chat context.
1. **Cross-check.** Independently verify the result:
   - Run the applicable repository-wide gates with pinned tooling before every push (EG-CI-07).
   - After every push, verify that required runs exist for the exact head SHA; missing or stale runs are not successful evidence.
   - Classify failures and their evidence under EG-TST-09 and EG-TST-10 before changing product code, tests, or the verification method. List every not-run check.
   - Read the PR/diff against every acceptance criterion. After iterative fixes, inspect the final diff again, including discarded approaches (EG-REV-14).
   - Run a live test in a real environment where possible (deploy the branch, exercise the feature, compare results, e.g. checksums for binary data).
   - Run negative tests (missing/invalid input must fail cleanly).
   - Record findings as PR comments; blockers go back to the code session with the exact reproduction.
1. **Update.** Document decisions and test results in the issue and PR with the exact head SHA, non-sensitive run links, and not-run or skipped checks. Diagnostics
   follow EG-COD-08.
1. **Merge.** Merge only once the cross-check is green for the exact head SHA and required reviews are in. Record the merge commit, verify the `main` pipeline on
   that exact commit, and record non-sensitive run links at the authoritative issue (EG-CI-08).
1. **Post-merge screening.** Follow [EG-SEC-13](../../../../security.md#post-merge-screening) for the changed surface; green CI is not a substitute.
1. **Close.** Confirm the issue is closed, report the final state to the user.

## Live-test procedure (when a deployment target exists)

- Pin the current production revision **before** deploying anything (get current deployment state and record the revision SHA).
- Deploy the feature branch/PR head.
- Wait until the deployment reports the expected revision.
- Run the test matrix: happy path (byte-exact comparison for binary data), negative tests, regression check of existing functionality.
- Roll back to the pinned revision, then verify the rollback.
- Report: what was tested, results, pass/fail per item.

## State handling

At the start of every session, reconstruct state from GitHub: open issues and PRs, their reviews and comments, milestones. Continue at the first incomplete
pipeline stage. Never assume state; read it.
