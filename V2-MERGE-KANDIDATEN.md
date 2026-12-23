# V2 — Merge-Kandidaten zur Einzelprüfung

> STATUS: Discussion draft (German), untracked, NOT for commit.
> Zweck: Owner prüft jeden Block einzeln anhand der Original-Regeltexte.
> Merge-Kriterien: gleiches Subject, gleiches Enforcement, gleiches Binding,
> ein gemeinsames Konzept. Überlebende Regel behält ihre ID; aufgegangene
> IDs bleiben als Redirect-Stubs erhalten.

Pro Block unten eine Entscheidungszeile zum Ausfüllen (oder mir die
Entscheidung einfach im Chat sagen).

## MKD-Block: Markdown-Formatierung

*Kandidat: 01/02/03 zu einer Regel mergen. 04 (convention) und 05 (linter) erst nach Triage zuordenbar.*

### EG-MKD-01 — heute: enforced: pipeline

- **EG-MKD-01.** Markdown files are formatted by a deterministic formatter (for example `mdformat`) and linted with `markdownlint` (for example
  `markdownlint-cli2`), both with a pinned configuration, run in CI. Violations are blocking: they are fixed before the change is merged, never waived.
  (enforced: pipeline)

### EG-MKD-02 — heute: enforced: pipeline

- **EG-MKD-02.** The pinned lint configuration is the binding style catalog. It covers: (enforced: pipeline)
  - Structure: exactly one H1 at the top (skill files: YAML frontmatter, then the H1; an SPDX header comment may precede the H1, EG-LIC-04); heading levels
    increment one at a time; ATX-style headings, no trailing punctuation; blank lines around headings, lists, and fenced code blocks; a single trailing newline.
  - Lists: dash bullet markers, 2-space nesting, ordered lists either all numbered `1.` or numbered sequentially.
  - Code blocks: fenced blocks only, with a declared language, backtick fences.
  - Links and images: no bare URLs, no empty links, alt text on every image, fragments point to existing headings.
  - Whitespace: 160-character line limit (tables, code blocks, and long links excepted), no trailing spaces (two allowed for a hard line break), no hard tabs,
    no consecutive blank lines.
  - Emphasis: asterisks only (`*`, `**`), no emphasis used as a heading.

### EG-MKD-03 — heute: enforced: pipeline

- **EG-MKD-03.** Tables are produced by the deterministic formatter, never aligned manually. Equal column spacing is not required — compact tables are fine, so
  a new long entry only changes its own row. The separator row must contain no spaces (`|---|:---|`, never `| --- |`), because some renderers and formatters
  choke on padded separators. (enforced: pipeline)

### EG-MKD-04 — heute: convention

- **EG-MKD-04.** Headings use sentence case: capitalize the first word plus proper nouns, product names, and acronyms (for example Java, Python, GitHub, CI/CD).
  (convention)

### EG-MKD-05 — heute: enforced: linter

- **EG-MKD-05.** Avoid inline HTML unless it is really necessary (MD033 in the pinned configuration). (enforced: linter)

**Entscheidung (Owner):** ☐ mergen (überlebende ID: ______) ☐ einzeln lassen ☐ anderes: ______

## Changelog-Block

*Kandidat: alle vier zu einer Changelog-Regel. Enforcement der Teile muss nach Triage zusammenpassen.*

### EG-DOC-06 — heute: convention

- **EG-DOC-06.** Keep the changelog short: one line per change, only changes relevant to users. (convention)

### EG-DOC-07 — heute: convention

- **EG-DOC-07.** Entries describe what changed in terms of content; they are not just commit messages. Entries are single-line, but the 72-character
  commit-message limit does not apply here. (convention)

### EG-DOC-08 — heute: enforced: pipeline

- **EG-DOC-08.** The changelog follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/): releases newest first under the version-tag heading, using the
  categories defined there. (enforced: pipeline)

### EG-DOC-10 — heute: convention

- **EG-DOC-10.** Every entry ends with the issue or commit ID in parentheses plus a link to the corresponding GitHub page, for example
  `([#42](https://github.com/owner/repo/issues/42))`. (convention)

**Entscheidung (Owner):** ☐ mergen (überlebende ID: ______) ☐ einzeln lassen ☐ anderes: ______

## TST-Block: Testpyramide

*Kandidat: 03+04 mergen. Beide nach Triage vermutlich review.*

### EG-TST-03 — heute: convention

- **EG-TST-03.** The test pyramid is implemented cleanly: unit tests, process tests, and integration tests all exist. (convention)

### EG-TST-04 — heute: convention

- **EG-TST-04.** Each test checks only what it is supposed to check: an integration test verifies that a system runs through completely; it does not re-check
  correctness that belongs to the unit tests. (convention)

**Entscheidung (Owner):** ☐ mergen (überlebende ID: ______) ☐ einzeln lassen ☐ anderes: ______

## SEC-Block: Disclosure-Kanäle

*Kandidat: 02+03 mergen. Beide per SECURITY.md-Inhaltscheck prüfbar (pipeline).*

### EG-SEC-02 — heute: convention

- **EG-SEC-02.** On GitHub the private channel is private vulnerability reporting (security advisories); the `SECURITY.md` links to it. (convention)

### EG-SEC-03 — heute: convention

- **EG-SEC-03.** On other platforms the platform's own secure communication channel is used; at minimum the `SECURITY.md` names a security email mailbox that
  can be written to. (convention)

**Entscheidung (Owner):** ☐ mergen (überlebende ID: ______) ☐ einzeln lassen ☐ anderes: ______

## REV-Block: Review-Checkliste

*Kandidat: 04..09 zu wenigen Checklist-Regeln. Größter Granularitäts-Verlust aller Blöcke.*

### EG-REV-04 — heute: enforced: review

- **EG-REV-04.** Correctness: the reviewer checks the logic and its edge cases and the error handling (EG-COD-08, EG-COD-09), including dependency exception
  verification against the pinned implementation and a narrow catch boundary. A newly introduced validation gate (for example mandatory commit scopes) can
  invalidate assumptions in existing parsers that consume the same format — the review sweeps those consumers. (enforced: review)

### EG-REV-05 — heute: enforced: review

- **EG-REV-05.** Tests: the change ships the tests its behavior demands, at the pyramid level the behavior belongs to (EG-TST-03, EG-TST-04); the coverage floor
  holds (EG-TST-05). Before changing product code, tests, or the verification method, the reviewer requires the failure classification and evidence from
  EG-TST-09 and keeps unavailable or skipped checks visible under EG-TST-10. (enforced: review)

### EG-REV-06 — heute: enforced: review

- **EG-REV-06.** No secrets and no personal data anywhere in the change, including raw logs, request data, cookies, or unredacted stack traces (EG-COD-08,
  EG-PRV-01, EG-PRV-10, EG-SEC-07). (enforced: review)

### EG-REV-07 — heute: enforced: review

- **EG-REV-07.** No placeholder content (EG-COD-03). (enforced: review)

### EG-REV-08 — heute: enforced: review

- **EG-REV-08.** Documentation follows the change: where behavior changes, the developer-facing documentation and the changelog change with it (EG-COD-06,
  EG-DOC-06). (enforced: review)

### EG-REV-09 — heute: convention

- **EG-REV-09.** Consolidation: the reviewer challenges additions that existing code could cover (EG-COD-04). (convention)

**Entscheidung (Owner):** ☐ mergen (überlebende ID: ______) ☐ einzeln lassen ☐ anderes: ______
