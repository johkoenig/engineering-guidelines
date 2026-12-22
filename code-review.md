<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Code review conventions

Every rule carries a stable ID (`EG-REV-<NN>`) and an enforcement annotation (`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules take the next free number. Deleted and migrated IDs are never reused.

## Scope

- **EG-REV-01.** Every pull request receives at least one human review before merge (EG-CI-05, EG-GIT-19). This document defines what that review checks. In a
  single-maintainer repository where no other contributor is available to cross-check the change, the owner's functional acceptance may be documented as a
  visible pull request comment if the platform prevents the author from submitting an approving review. The comment must record the owner's standing
  instruction, the checked issue acceptance criteria, and each review gate judged not applicable with its reason. Team repositories and changes with an
  available cross-checker still require a separate human approving review. (enforced: review)
- **EG-REV-02.** The review is anchored in the linked issue: the change must fulfill the issue's acceptance criteria, nothing more, nothing less (EG-GIT-16).
  (enforced: review)
- **EG-REV-03.** The review checks the change, not the person: comments are factual, actionable, and about the code. (convention)

## Checklist

- **EG-REV-04.** Correctness: the reviewer checks the logic and its edge cases and the error handling (EG-COD-08, EG-COD-09), including dependency exception
  verification against the pinned implementation and a narrow catch boundary. A newly introduced validation gate (for example mandatory commit scopes) can
  invalidate assumptions in existing parsers that consume the same format — the review sweeps those consumers. (enforced: review)
- **EG-REV-05.** Tests: the change ships the tests its behavior demands, at the pyramid level the behavior belongs to (EG-TST-03, EG-TST-04); the coverage floor
  holds (EG-TST-05). Before changing product code, tests, or the verification method, the reviewer requires the failure classification and evidence from
  EG-TST-09 and keeps unavailable or skipped checks visible under EG-TST-10. (enforced: review)
- **EG-REV-06.** No secrets and no personal data anywhere in the change, including raw logs, request data, cookies, or unredacted stack traces (EG-COD-08,
  EG-PRV-01, EG-PRV-10, EG-SEC-07). (enforced: review)
- **EG-REV-07.** No placeholder content (EG-COD-03). (enforced: review)
- **EG-REV-08.** Documentation follows the change: where behavior changes, the developer-facing documentation and the changelog change with it (EG-COD-06,
  EG-DOC-06). (enforced: review)
- **EG-REV-09.** Consolidation: the reviewer challenges additions that existing code could cover (EG-COD-04). (convention)

## Findings

- **EG-REV-10.** Every finding states what is wrong, why, and a concrete suggested fix. (convention)
- **EG-REV-11.** Findings are classified as blocking or non-blocking. Blocking findings are resolved before merge; non-blocking findings become issues on the
  backlog. (convention)
- **EG-REV-12.** The author responds to every review comment before merge: implements it or resolves it with a stated reason. (enforced: review)
- **EG-REV-13.** Every confirmed review finding must produce a durable preventive artifact before the review closes: a new or updated authoritative rule and an
  enforcement mechanism such as CI, a linter, a test, a template, or a named human-review gate. An AI review comment alone is not preventive infrastructure. If
  automation is not feasible, the human checklist and responsible reviewer must be named explicitly. (enforced: review)

## Final revision review

- **EG-REV-14.** After iterative fixes, the reviewer inspects the final diff again, including discarded or replaced approaches. Evidence from an earlier
  revision is not evidence for the final state. (enforced: review)

## Communication

- **EG-REV-15.** Pull request descriptions and issue texts drafted with AI assistance must be written for human readers: they state the problem solved, what
  changed at a high level, and how to verify the change. Raw tool output, file-by-file diff restatements, and agent-only details (prompts, plans, logs) are
  forbidden in the visible text; agent-only details belong in a collapsed `<details>` block. (enforced: review)
