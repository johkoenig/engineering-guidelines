<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Documentation conventions

## Language

- **EG-DOC-01.** Everything developer-facing and AI-facing (code comments, commit messages, developer documentation, internal notes, `AGENTS.md` and other AI
  guidance files, issues, pull requests, and project-related communication such as comments and reviews) is written in English only. (enforced: review)
- **EG-DOC-02.** User-facing documents are all documents read by a user of the software: someone who applies the program, not someone who improves or changes
  it. The README is user-facing and is limited to user-specific content. (convention)
- **EG-DOC-03.** User-facing documents may be provided in multiple languages; English is the default and no specific second language is prescribed. (convention)
- **EG-DOC-04.** A `CONTRIBUTING.md` is mandatory in every repository. Enforced by the repo-contract check. (enforced: pipeline)
- **EG-DOC-05.** Architecture decisions are recorded as ADRs in `docs/`. (convention)

## Changelog

- **EG-DOC-06.** Keep the changelog short: one line per change, only changes relevant to users. (convention)
- **EG-DOC-07.** Entries describe what changed in terms of content; they are not just commit messages. Entries are single-line, but the 72-character
  commit-message limit does not apply here. (convention)
- **EG-DOC-08.** The changelog follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/): releases newest first under the version-tag heading, using the
  categories defined there. (enforced: pipeline)
- **EG-DOC-10.** Every entry ends with the issue or commit ID in parentheses plus a link to the corresponding GitHub page, for example
  `([#42](https://github.com/owner/repo/issues/42))`. (convention)

## Single source of truth

- **EG-DOC-11.** Every fact has exactly one authoritative location per language; secondary documents link to it instead of restating it. Recurring references
  (paths, names, commands) use one canonical notation everywhere. New information is documented in exactly one authoritative place, and a change touching a
  duplicated fact resolves the duplication (move to the authoritative location, leave a link) instead of editing all copies in parallel. Intentional mirror
  pairs (for example translations) are the exception; the rule applies within each language. Documentation is never the sole basis for judging an automation:
  verify documented behavior against the real artifacts (real commit titles, real history, real config), because documentation and implementation can drift
  together. (enforced: review)
