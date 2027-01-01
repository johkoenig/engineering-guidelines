---
id: EG-DOC-30
title: Markdown documents are formatted and uniform
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Markdown documents are formatted and uniform

## Purpose

This keeps changes atomic because formatting is always enforced. Uniform formatting reduces diff noise.

## Rule

Markdown documents in the repository are formatted and uniform:

- Ordered lists are numbered **sequentially** (1, 2, 3, …), not with every item numbered 1
- It does not matter whether a deterministic formatter or the AI formats them — what matters is that formatted documents land in the repo
- The style is defined precisely enough that rendering a document repeatably produces the same document
- Code examples use **fenced code blocks** with backticks — never indented code blocks and never tilde fences
- The **opening fence carries a language identifier** (for example `python`, `java`, or `text`); the **closing fence is bare**
- **Each example occupies its own fence** — an outer fence with four or more backticks that wraps several examples is forbidden, because CommonMark swallows the
  inner separators and headings into one rendered code block
- **Fenced content is literal** — formatters and compactors never rewrite it; tables inside fences keep their authored form (EG-DOC-31)
- **Third-party code is exempt** — vendored code that is byte-identical to the external source and adopted third-party code are exempt from the markdown
  formatting requirements; the consumer repository defines the third-party code locations via configuration

## Enforcement

- **Pipeline**: Pinned formatter `mdformat` and linter `markdownlint-cli2` check the result in CI
- The CommonMark contract test `tests/test_rule_example_fences.py` parses every Markdown document outside `.github/` and fails on merged or nested fences,
  missing languages, tilde or indented code blocks, and swallowed example headings
- Configuration: `.mdformat.toml` and `.markdownlint.yaml`
- Violations are blocking

## Examples

### ✅ Good: uniform markdown

```text
1. First step
2. Second step
3. Third step
```

Ordered lists are numbered sequentially, and every code example sits in its own fenced block whose opening fence carries a language identifier and whose closing
fence is bare.

### ❌ Bad: non-uniform markdown

```text
1. First step
1. Second step
1. Third step
```

All-1 numbering, indented code blocks, tilde fences, an opening fence without a language identifier, or one outer fence wrapping several examples violate the
rule.

## References

- Related: EG-DOC-31 (Tables are compact)
- Config: `.mdformat.toml`, `.markdownlint.yaml`
- Glossary: [Third-party code (vendored and adopted)](../docs/glossary.md)
