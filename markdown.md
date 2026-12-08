# Markdown conventions

Every rule carries a stable ID (`EG-MKD-<NN>`) and an enforcement annotation
(`enforced: pipeline` | `enforced: linter` | `enforced: pre-commit` |
`enforced: review` | `convention`); see #2. Rules backed by a markdownlint rule
reference the MD rule; the enforced rule set is pinned in the repository's
`.markdownlint.yaml`.

## General rules

- **EG-MKD-01.** Every Markdown file starts at the very top with exactly one H1 heading
  (`# ...`). Exception: skill files (`SKILL.md`) start with YAML frontmatter, followed
  by the H1. (enforced: linter, MD041/MD025)
- **EG-MKD-02.** Leave exactly one blank line before and after every heading. If two
  headings follow each other directly, a single blank line between them is sufficient.
  (enforced: linter, MD022)
- **EG-MKD-03.** Lines must not exceed 160 characters. (enforced: linter, MD013)
- **EG-MKD-04.** Exceptions to the line-length limit: tables, formula and code blocks,
  and unbreakable words or character strings such as long URLs. (enforced: linter,
  MD013 configuration)
- **EG-MKD-05.** Headings use sentence case: capitalize the first word plus all proper
  nouns, product names, and acronyms (for example Java, Python, GitHub, CI/CD).
  (convention)
- **EG-MKD-06.** Emphasis and strong text use asterisks (`*`, `**`), never underscores.
  (enforced: linter, MD049/MD050)

## Headings

- **EG-MKD-07.** Heading levels increase by one level at a time, never skip a level.
  (enforced: linter, MD001)
- **EG-MKD-08.** Use ATX-style headings (`# Heading`) consistently, never underlined
  headings. (enforced: linter, MD003)
- **EG-MKD-09.** Do not end a heading with punctuation. (enforced: linter, MD026)
- **EG-MKD-10.** Avoid duplicate headings on the same level; if a topic repeats, use
  distinct headings, for example `Installation on Linux` and `Installation on
  Windows`. (convention)

## Lists

- **EG-MKD-11.** Use a dash (`-`) as the bullet marker. (enforced: linter, MD004)
- **EG-MKD-12.** Indent nested list items by 2 spaces. (enforced: linter, MD007)
- **EG-MKD-13.** Number every item of an ordered list with `1.`. (enforced: linter,
  MD029)
- **EG-MKD-14.** Leave blank lines around lists. (enforced: linter, MD032)

## Code blocks

- **EG-MKD-15.** Fenced code blocks always declare a language after the opening fence.
  (enforced: linter, MD040)
- **EG-MKD-16.** Use fenced code blocks, never indented code blocks. (enforced: linter,
  MD046)
- **EG-MKD-17.** Use backticks, not tildes, as the code fence. (enforced: linter, MD048)
- **EG-MKD-18.** Leave blank lines around fenced code blocks. (enforced: linter, MD031)

## Tables

- **EG-MKD-19.** All pipes (`|`) of a table must be vertically aligned; the separator
  row consists of dashes that reach up to the pipes without spaces, for example
  `|-------|-----------|`. (enforced: pipeline)
- **EG-MKD-20.** Tables are never aligned manually; use a deterministic formatter with
  GitHub table style. (enforced: pipeline)

## Links and text

- **EG-MKD-21.** Never write bare URLs; use a Markdown link with descriptive text, for
  example `[label](https://example.com)`. (enforced: linter, MD034)
- **EG-MKD-22.** No empty links. (enforced: linter, MD042)
- **EG-MKD-23.** Images must have alt text. (enforced: linter, MD045)
- **EG-MKD-24.** Link fragments must point to an existing heading. (enforced: linter,
  MD051)
- **EG-MKD-25.** Do not leave trailing spaces at the end of a line; two trailing spaces
  are allowed for a hard line break. (enforced: linter, MD009)
- **EG-MKD-26.** Do not use hard tabs. (enforced: linter, MD010)
- **EG-MKD-27.** Avoid inline HTML unless it is really necessary. (enforced: linter,
  MD033)
- **EG-MKD-28.** Do not use bold or italic text as a replacement for a heading.
  (enforced: linter, MD036)

## Formatting and linting

- **EG-MKD-29.** Markdown is never reformatted manually; use a deterministic formatter
  (for example `mdformat`) with a pinned configuration, run in CI. (enforced:
  pipeline)
- **EG-MKD-30.** Lint Markdown files in CI with `markdownlint` (for example
  `markdownlint-cli2`) using a pinned rule configuration. (enforced: pipeline)
