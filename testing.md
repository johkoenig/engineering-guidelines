<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Testing conventions

## Functional tests

- **EG-TST-01.** Functional tests that exercise a real system binary skip cleanly where the binary is absent
  (`pytest.mark.skipif(shutil.which(...) is None, reason=...)`) and run in the image or stage that ships the binary. Faking stays at the I/O boundaries
  (connector calls, HTTP), never at the functionality under test: a skipped test is acceptable, a silently faked "functional" test is not. (enforced: review)
- **EG-TST-02.** For data-path features (uploads, conversions, transfers), one live round trip runs against the deployed revision before the merge: write and
  read back with byte-identity checked via checksums on both sides, plus negative cases that refuse before dispatch. CI alone does not exercise the
  serialization and storage behavior of the real engine. (convention)

## Test architecture

- **EG-TST-03.** The test pyramid is implemented cleanly: unit tests, process tests, and integration tests all exist. (convention)
- **EG-TST-04.** Each test checks only what it is supposed to check: an integration test verifies that a system runs through completely; it does not re-check
  correctness that belongs to the unit tests. (convention)
- **EG-TST-05.** CI enforces a minimum code coverage of 80 percent; below that the pipeline fails. (enforced: pipeline)
- **EG-TST-06.** Test frameworks: `pytest` for Python, JUnit 5 for Java. (convention)
- **EG-TST-07.** Changes to routing, authentication, or data-path behavior require real protocol tests against every supported runtime major before merge. Tests
  must execute the exact proposed application revision with a pinned harness revision. Unit tests, static CI, or a run from another branch are insufficient.
  When local execution is unavailable, repository CI must provide equivalent evidence and the issue acceptance criteria must name that CI evidence explicitly.
  (enforced: review)
- **EG-TST-08.** Tests must assert exact expected statuses and content, reject server errors, compare complete resource sets, cover every documented variant,
  and use byte-level comparison for data transfers. Negative controls must demonstrate that wrong statuses, extra resources, and altered bytes fail. Shell
  command substitution must not be used to establish byte identity. (enforced: review)
- **EG-TST-09.** Before changing product code, tests, or the verification method, classify the failure and identify which layer is wrong. Never weaken a test
  merely to make a run green. A claimed pre-existing failure requires a comparable base-branch run with the same pinned tooling; environmental claims require
  equivalent environmental evidence, with unavailable dependencies handled under EG-TST-10. The resulting regression test addresses the classified cause.
  (enforced: review)

| Failure category                      | Required evidence                                                                                                | Corrective layer                                     |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------|----------------------------------------------------|
| Product defect                        | The proposed revision demonstrates behavior that violates the requirement                                        | Product code, with a regression test                 |
| Test defect                           | The test expectation or fixture contradicts the authoritative requirement                                        | Test or fixture                                      |
| Harness or methodology defect         | The pinned harness cannot execute or measure the claimed check                                                   | Harness or verification method                       |
| Pre-existing or environmental failure | A comparable base-branch run with the same pinned tooling reproduces the failure, or a dependency is unavailable | Evidence report and environment, not a weakened test |

- **EG-TST-10.** Unavailable dependencies and skipped or unexecuted checks are reported as not run, with the affected check and reason. Install the pinned
  dependency when permitted or obtain equivalent evidence from an environment that provides it. Unrelated successful checks never replace missing evidence.
  (enforced: review)

Example: when `python-docx` is unavailable, mark the affected document checks as not run, install the pinned `python-docx` version when permitted, or obtain
equivalent evidence from an environment that provides it. A passing Markdown lint run is not equivalent evidence for those document checks.
