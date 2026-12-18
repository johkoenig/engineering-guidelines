<!-- SPDX-License-Identifier: MIT -->

# Testing conventions

Every rule carries a stable ID (`EG-TST-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number.

## Functional tests

- **EG-TST-01.** Functional tests that exercise a real system binary (for example
  `soffice` for document conversion) skip cleanly where the binary is absent
  (`pytest.mark.skipif(shutil.which(...) is None, reason=...)`) and run in the
  image or stage that ships the binary. Faking stays at the I/O boundaries
  (connector calls, HTTP), never at the functionality under test: a skipped test is
  acceptable, a silently faked "functional" test is not. (enforced: review)
