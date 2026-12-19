<!-- SPDX-License-Identifier: MIT -->
<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Testing conventions

## Functional tests

- **EG-TST-01.** Functional tests that exercise a real system binary skip cleanly where
  the binary is absent (`pytest.mark.skipif(shutil.which(...) is None, reason=...)`) and
  run in the image or stage that ships the binary. Faking stays at the I/O boundaries
  (connector calls, HTTP), never at the functionality under test: a skipped test is
  acceptable, a silently faked "functional" test is not. (enforced: review)
- **EG-TST-10.** For data-path features (uploads, conversions, transfers), one live
  round trip runs against the deployed revision before the merge: write and read
  back with byte-identity checked via checksums on both sides, plus negative cases
  that refuse before dispatch. CI alone does not exercise the serialization and
  storage behavior of the real engine. (convention)

## Test architecture

- **EG-TST-11.** The test pyramid is implemented cleanly: unit tests, process tests,
  and integration tests all exist. (convention)
- **EG-TST-12.** Each test checks only what it is supposed to check: an integration
  test verifies that a system runs through completely; it does not re-check
  correctness that belongs to the unit tests. (convention)
- **EG-TST-13.** CI enforces a minimum code coverage of 80 percent; below that the
  pipeline fails. (enforced: pipeline)
- **EG-TST-14.** Test frameworks: `pytest` for Python, JUnit 5 for Java.
  (convention)
