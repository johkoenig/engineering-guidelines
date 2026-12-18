<!-- SPDX-License-Identifier: MIT -->

# Testing conventions

Every rule carries a stable ID (`EG-TST-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number. Deleted and migrated IDs are never reused. EG-TST-11..14
were migrated one-time from coding.md (EG-COD-13..16) before the first public
release.

## Functional tests

- **EG-TST-01.** Functional tests that exercise a real system binary (for example
  `soffice` for document conversion) skip cleanly where the binary is absent
  (`pytest.mark.skipif(shutil.which(...) is None, reason=...)`) and run in the
  image or stage that ships the binary. Faking stays at the I/O boundaries
  (connector calls, HTTP), never at the functionality under test: a skipped test is
  acceptable, a silently faked "functional" test is not. (enforced: review)
- **EG-TST-02.** Functional tests of external converters (OCR and similar) derive
  their input deterministically from a licensed text fixture: render a page to an
  image with an existing renderer dependency, wrap it as an image-only document,
  assert the input has no text layer, then run the real binary with the force flag
  and assert the output gains one. Vendored corpus files whose pages can be skipped
  silently (unsupported codecs) are never test inputs. (convention)
- **EG-TST-03.** Edits to a generated fixture stay inside the generated structure,
  never after its closing bracket. After editing, run the owning syntax check (for
  example `php -l`); without a local runtime, declare the change locally unverifiable
  and let CI verify it. Many unrelated-looking failures usually have one root cause
  in a shared fixture, that is the first hypothesis, not a regression storm.
  (convention)
- **EG-TST-04.** Generated files come in serialization families: before editing one
  by script, detect the family with a round-trip test on the untouched file. Files
  that do not round-trip with the standard serializer (for example Nextcloud-style
  l10n files) are edited textually in their exact byte format, never re-serialized
  with a generic pretty-printer. (convention)
- **EG-TST-05.** A change to a published definition (name, description, schema,
  annotations, metadata) updates every artifact that embeds it in the same commit:
  grep the whole test tree for the identifier and for distinctive fragments, and
  update goldens and characterization fixtures alike. Prefer name-keyed replacement
  from the regenerated golden over hand-editing. (enforced: review)
- **EG-TST-06.** Serialization order of a central catalog is part of the contract:
  before changing the order, search for the old sequence as a literal across tests,
  fixtures, and committed build artifacts, and update every pin (goldens, bundles,
  compatibility contracts, exact-array tests) in the same change, or the order
  change is not display-only. (enforced: pipeline)
- **EG-TST-07.** Compatibility contracts that deliberately reject reorderings stay
  strict: a new order is approved on the expectation side only, with positive
  fixtures derived through the same projection. Normalizing both sides is forbidden
  because it silently accepts every permutation and turns the reversed-order negative
  control into a false pass. (enforced: pipeline)
- **EG-TST-08.** Golden transcripts are byte-exact artifacts: hand-authored values
  derive from execution semantics (sizes in UTF-8 bytes, not characters; volatile
  values outside normalized argument fields stay literal; state carried across
  steps). Regeneration goes through the project's explicit golden-update mechanism,
  and the diff is reviewed deliberately: it must show only the intended entry. In
  CI line diffs, the committed golden is the minus side, the actual output the plus
  side. (convention)
- **EG-TST-09.** Rebase conflicts in generated goldens and fixtures take the new
  upstream version as the base and re-apply only the branch's own additions
  (identified by diffing the branch against its old base), never a union merge of
  both sides: an item reworded or moved upstream keeps the upstream version. After
  the merge, a set-difference check per list field drops stale items carried over
  from the old base. (convention)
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
