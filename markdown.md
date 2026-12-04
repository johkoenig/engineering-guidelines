# Markdown Conventions

## General Rules

- Every Markdown file starts at the very top with exactly one H1 heading (`# ...`).
- Leave exactly one blank line before and after every heading. If two headings follow each other
  directly, a single blank line between them is sufficient.
- Lines must not exceed 160 characters.
- Exceptions to the line-length limit: tables, formula and code blocks, and unbreakable words or
  character strings such as long URLs.

## Formatting and Linting

- Markdown is never reformatted manually by an AI. Use a deterministic formatter instead, for
  example `mdformat` (Python) with the configuration in [`.mdformat.toml`](.mdformat.toml), run
  via pre-commit or CI.
- Lint Markdown files with `markdownlint` (for example `markdownlint-cli2`) using the pinned rule
  configuration in [`.markdownlint.json`](.markdownlint.json).

## Pinned Lint Rules

| Rule  | Requirement                                            |
| ----- | ------------------------------------------------------ |
| MD041 | The first line of a file is a top-level (H1) heading   |
| MD025 | A file contains only one top-level (H1) heading        |
| MD022 | Headings are surrounded by blank lines                 |
| MD013 | Line length of at most 160 characters, with exceptions |
| MD012 | No multiple consecutive blank lines                    |
| MD047 | Files end with a single trailing newline               |
