# Markdown conventions

## General rules

- Every Markdown file starts at the very top with exactly one H1 heading (`# ...`). Exception:
  skill files (`SKILL.md`) start with YAML frontmatter, followed by the H1.
- Leave exactly one blank line before and after every heading. If two headings follow each other
  directly, a single blank line between them is sufficient.
- Lines must not exceed 160 characters.
- Exceptions to the line-length limit: tables, formula and code blocks, and unbreakable words or
  character strings such as long URLs.
- Headings use sentence case: capitalize the first word plus all proper nouns, product names,
  and acronyms (for example Java, Python, GitHub, CI/CD).
- Emphasis and strong text use asterisks (`*`, `**`), never underscores (MD049, MD050).

## Headings

- Heading levels increase by one level at a time, never skip a level (MD001).
- Use ATX-style headings (`# Heading`) consistently, never underlined headings (MD003).
- Do not end a heading with punctuation (MD026).
- Avoid duplicate headings on the same level; if a topic repeats, use distinct headings, for
  example `Installation on Linux` and `Installation on Windows`. This is a soft guideline, not a
  lint rule (MD024 stays disabled).

## Lists

- Use a dash (`-`) as the bullet marker (MD004).
- Indent nested list items by 2 spaces (MD007).
- Number every item of an ordered list with `1.` (MD029).
- Leave blank lines around lists (MD032).

## Code blocks

- Fenced code blocks always declare a language after the opening fence (MD040).
- Use fenced code blocks, never indented code blocks (MD046).
- Use backticks, not tildes, as the code fence (MD048).
- Leave blank lines around fenced code blocks (MD031).

## Tables

- All pipes (`|`) of a table must be vertically aligned.
- The separator row (the second line) must consist of dashes that reach up to the pipes without
  spaces, for example `|-------|-----------|`.
- Tables are never aligned manually by an AI. Use the deterministic formatter `tabulate` with
  `tablefmt="github"`. Note that the `mdformat-tables` plugin pads the separator row with spaces
  and therefore does not produce this style.

## Links and text

- Never write bare URLs; use a Markdown link with descriptive text, e.g. `[label](https://example.com)` (MD034).
- No empty links (MD042).
- Images must have alt text (MD045).
- Link fragments must point to an existing heading (MD051).
- Do not leave trailing spaces at the end of a line; two trailing spaces are allowed for a hard
  line break (MD009).
- Do not use hard tabs (MD010).
- Avoid inline HTML unless it is really necessary (MD033).
- Do not use bold or italic text as a replacement for a heading (MD036).

## Formatting and linting

- Markdown is never reformatted manually by an AI. Use a deterministic formatter instead, for
  example `mdformat` (Python) with the configuration in [`.mdformat.toml`](.mdformat.toml), run
  in CI.
- Lint Markdown files in CI with `markdownlint` (for example `markdownlint-cli2`) using the
  pinned rule configuration in [`.markdownlint.yaml`](.markdownlint.yaml).

## Pinned lint rules

| Rule   | Requirement                                    |
|--------|------------------------------------------------|
| MD001  | Heading levels increment by one                |
| MD003  | ATX-style headings only                        |
| MD004  | Dash as bullet marker                          |
| MD007  | Nested list items indented by 2 spaces         |
| MD009  | No trailing spaces (2 allowed for hard breaks) |
| MD010  | No hard tabs                                   |
| MD012  | No multiple consecutive blank lines            |
| MD013  | Line length 160, tables/code blocks excepted   |
| MD022  | Blank lines around headings                    |
| MD025  | Exactly one H1 per file                        |
| MD026  | No trailing punctuation in headings            |
| MD029  | Ordered lists numbered with 1.                 |
| MD031  | Blank lines around fenced code blocks          |
| MD032  | Blank lines around lists                       |
| MD033  | No inline HTML unless necessary                |
| MD034  | No bare URLs                                   |
| MD036  | No emphasis used as heading                    |
| MD040  | Fenced code blocks declare a language          |
| MD041  | First line of the file is an H1                |
| MD042  | No empty links                                 |
| MD045  | Images must have alt text                      |
| MD046  | Fenced code blocks only                        |
| MD047  | Single trailing newline at end of file         |
| MD048  | Backtick code fences                           |
| MD049  | Emphasis uses asterisks                        |
| MD050  | Strong text uses asterisks                     |
| MD051  | Link fragments reference existing headings     |
