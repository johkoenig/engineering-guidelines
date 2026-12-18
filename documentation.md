<!-- SPDX-License-Identifier: MIT -->

# Documentation conventions

Every rule carries a stable ID (`EG-DOC-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. IDs are never renumbered; new rules
take the next free number. Deleted and migrated IDs are never reused.

## Language

- **EG-DOC-01.** Everything developer-facing (code comments, commit messages, developer
  documentation, internal notes) is written in English. (enforced: review)
- **EG-DOC-02.** User-facing documents are all documents read by a user of the software:
  someone who applies the program, not someone who improves or changes it. The README is
  user-facing and is limited to user-specific content. (convention)
- **EG-DOC-03.** Everything user-facing is written in English by default. (convention)
- **EG-DOC-04.** In addition, every user-facing document ships a German translation in a
  sibling file with the `.de.md` suffix, for example `usage.md` and `usage.de.md`.
  (convention)
- **EG-DOC-05.** A `CONTRIBUTING.md` is mandatory in every repository. Enforced by
  the repo-contract check. (enforced: pipeline)
- **EG-DOC-06.** Architecture decisions are recorded as ADRs in `docs/`. (convention)

## Changelog

- **EG-DOC-07.** Keep the changelog short: one line per change, only changes relevant to
  users. (convention)
- **EG-DOC-08.** Entries describe what changed in terms of content; they are not just
  commit messages. Entries are single-line, but the 72-character commit-message limit
  does not apply here. (convention)
- **EG-DOC-09.** Group entries by release, newest release first, headed by the release's
  version tag. (convention)
- **EG-DOC-10.** Use the categories Added, Changed, Deprecated, Removed, Fixed, and
  Security. (convention)
- **EG-DOC-11.** Every entry ends with the issue or commit ID in parentheses plus a link
  to the corresponding GitHub page, for example
  `([#42](https://github.com/owner/repo/issues/42))`. (convention)

## Translatable strings

- **EG-DOC-12.** Translatable strings flow from the source to the built assets to the
  per-locale catalogues, and all of these are regenerated together: a string change
  updates the source, the built bundle (via the repository's asset builder) and the
  derived per-locale files. Key-parity tests between catalogues and used strings are
  the safety net; when they fail, regenerate the derived files instead of hand-patching
  one side. (enforced: pipeline)

## Single source of truth

- **EG-DOC-13.** Every fact has exactly one authoritative location per language;
  secondary documents link to it instead of restating it. Recurring references
  (paths, names, commands) use one canonical notation everywhere. New information is
  documented in exactly one authoritative place, and a change touching a duplicated
  fact resolves the duplication (move to the authoritative location, leave a link)
  instead of editing all copies in parallel. Intentional mirror pairs (for example
  the English/German translation pairs per EG-DOC-04) are the exception; the rule
  applies within each language. (enforced: review)
