---
id: EG-DOC-41
title: Changelog entries are one line and end with a link
enforcement: pipeline
binding: MUST
last-change: 2.1.1-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Changelog entries are one line and end with a link

## Purpose

A standardized changelog raises readability; the changelog is user-facing, so only user-visible functional changes belong in it.

## Rule

The changelog is mandatory and follows [Keep a Changelog](https://keepachangelog.com/):

- Entries occupy **exactly one physical Markdown source line** in Unreleased and every release section, including the oldest release
- Entries are **short** — at most 140 visible-source Unicode code points
- The final visible element is a **Markdown link** to the ticket or pull request; earlier links are allowed
- No text or punctuation may follow the final link's outer closing bracket
- Internal changes without user-visible effect — for example refactorings or typo fixes — are **omitted**
- A release adds a new version heading rather than an entry
- Entry checks apply to Unreleased and every release section; no history is grandfathered

## Visible-source measurement

Visible-source length removes code-span backticks and paired emphasis markers outside code spans, removes every link destination URL while retaining link labels
and all square brackets and parentheses, normalizes whitespace, and counts Unicode code points. Literal or unpaired marker characters remain visible and count
as punctuation. The bullet marker, whitespace, punctuation, code-span content including underscores, link labels, and retained brackets and parentheses count.
Invisible URL targets, raw Markdown source length, and UTF-8 bytes do not determine the budget.

## Examples

### ✅ Good

```markdown
## [Unreleased]
### Added
- User registration endpoint ([#42](https://github.com/owner/repo/issues/42))
```

### ❌ Bad: continuation line

```markdown
## [Unreleased]
### Added
- User registration endpoint
  continued on another source line ([#42](https://github.com/owner/repo/issues/42))
```

### ❌ Bad: trailing text

```markdown
## [Unreleased]
### Added
- User registration endpoint ([#42](https://github.com/owner/repo/issues/42)) with trailing text
```

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_changelog.py` checks structure, one-line layout, visible-source length, and the final ticket or pull request link
  in every section
- **Formatting**: `CHANGELOG.md` is formatted with `mdformat --wrap keep`; other Markdown files retain their configured wrapping
- Violations are blocking

## References

- External: [Keep a Changelog](https://keepachangelog.com/)
- Tool: `.github/workflows/tools/check_changelog.py`
