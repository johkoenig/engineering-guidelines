<!-- SPDX-License-Identifier: MIT -->

# Markdown conventions

The binding style catalog is the pinned lint configuration itself, not this document: the
document states what is enforced, what it covers, and what is convention on top.

## Binding style

- **EG-MKD-01.** Markdown files are formatted by a deterministic formatter (for example
  `mdformat`) and linted with `markdownlint` (for example `markdownlint-cli2`), both
  with a pinned configuration, run in CI. Violations are blocking: they are fixed before
  the change is merged, never waived. (enforced: pipeline)
- **EG-MKD-02.** The pinned lint configuration is the binding style catalog. It covers:
  (enforced: pipeline)
  - Structure: exactly one H1 at the top (skill files: YAML frontmatter, then the H1; an
    SPDX header comment may precede the H1, EG-LIC-05); heading levels increment one
    at a time; ATX-style headings, no trailing punctuation; blank lines around
    headings, lists, and fenced code blocks; a single trailing newline.
  - Lists: dash bullet markers, 2-space nesting, ordered lists either all numbered
    `1.` or numbered sequentially.
  - Code blocks: fenced blocks only, with a declared language, backtick fences.
  - Links and images: no bare URLs, no empty links, alt text on every image, fragments
    point to existing headings.
  - Whitespace: 160-character line limit (tables, code blocks, and long links excepted),
    no trailing spaces (two allowed for a hard line break), no hard tabs, no consecutive
    blank lines.
  - Emphasis: asterisks only (`*`, `**`), no emphasis used as a heading.
- **EG-MKD-03.** Tables are produced by the deterministic formatter, never aligned manually.
  Equal column spacing is not required — compact tables are fine, so a new long entry only
  changes its own row. The separator row must contain no spaces (`|---|:---|`, never
  `| --- |`), because some renderers and formatters choke on padded separators.
  (enforced: pipeline)

## Conventions

- **EG-MKD-04.** Headings use sentence case: capitalize the first word plus proper nouns,
  product names, and acronyms (for example Java, Python, GitHub, CI/CD). (convention)
- **EG-MKD-05.** Avoid inline HTML unless it is really necessary (MD033 in the pinned
  configuration). (enforced: linter)
- **EG-MKD-07.** Lists are tight: no blank lines between list items. Blank lines appear
  only around the list (MD032). markdownlint does not cover blank lines inside a list, so
  this is enforced by a small CI script that flags a blank line between two list items.
  (enforced: pipeline)
