# Documentation conventions

## Language

- Everything developer-facing (code comments, commit messages, developer documentation, internal
  notes) is written in English.
- User-facing documents are all documents read by a user of the software: someone who applies the
  program, not someone who improves or changes it. The README is user-facing and is limited to
  user-specific content.
- Everything user-facing is written in English by default.
- In addition, every user-facing document ships a German translation in a sibling file with the
  `.de.md` suffix, for example `usage.md` and `usage.de.md`.
- A `CONTRIBUTING.md` is mandatory in every repository.
- Architecture decisions are recorded as ADRs in `docs/`.

## Changelog

- Keep the changelog short: one line per change, only changes relevant to users.
- Entries describe what changed in terms of content; they are not just commit messages. Entries
  are single-line, but the 72-character commit-message limit does not apply here.
- Group entries by release, newest release first, headed by the release's version tag.
- Use the categories Added, Changed, Deprecated, Removed, Fixed, and Security.
- Every entry ends with the issue or commit ID in parentheses plus a link to the corresponding
  GitHub page, for example `([#42](https://github.com/owner/repo/issues/42))`.
