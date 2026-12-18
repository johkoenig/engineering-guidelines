<!-- SPDX-License-Identifier: MIT -->

# Markdown conventions

Every rule carries a stable ID (`EG-MKD-<NN>`) and an enforcement annotation; see #2.
The binding style catalog is the pinned lint configuration itself, not this document:
the document states what is enforced, what it covers, and what is convention on top.
IDs are never renumbered; new rules take the next free number. Deleted and migrated
IDs are never reused.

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
- **EG-MKD-03.** Tables are never aligned manually; table style is produced by the
  deterministic formatter (GitHub table style, pipes aligned, separator row without
  spaces: `|----|:---|`, never `| ---- |`). Note: stock `mdformat-gfm` always pads the
  separator row, so enforcing this style requires running `mdformat` with a
  tight-separator table plugin (a postprocessor that strips the spaces from the rendered
  separator row) — then `mdformat --check` gates the space-free style directly. (enforced:
  pipeline)

## Conventions

- **EG-MKD-04.** Headings use sentence case: capitalize the first word plus proper nouns,
  product names, and acronyms (for example Java, Python, GitHub, CI/CD). (convention)
- **EG-MKD-05.** Avoid inline HTML unless it is really necessary (MD033 in the pinned
  configuration). (enforced: linter)
- **EG-MKD-06.** Markdown vendored from third parties and pinned byte-identical by a
  drift or provenance gate is excluded from the markdown lint/format gate via
  documented configuration (glob exclusion for markdownlint-cli2, git pathspec exclude
  for mdformat): never edited in place, never waived per line, pinned configuration
  untouched, and the gate stays strict on all first-party files. (convention)
