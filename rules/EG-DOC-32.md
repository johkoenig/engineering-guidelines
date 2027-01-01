---
id: EG-DOC-32
title: Links in documentation are valid
enforcement: pipeline
binding: MUST
last-change: 2.2.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Links in documentation are valid

## Purpose

This keeps dead links out of the documentation.

## Rule

Links in documentation are valid:

- Internal file links **resolve**
- Anchors **match a heading** in the target file
- External links are well-formed **HTTPS or mailto** URLs
- External targets are **not fetched live**, which keeps the check deterministic

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_doc_links.py` verifies links
- Violations are blocking

## Examples

### ✅ Good: resolvable links

```text
relative file link to an existing document → resolves
anchor that matches a heading in the target file → resolves
well-formed HTTPS external URL → accepted (target is not fetched live)
```

### ❌ Bad: dead or malformed links

```text
relative file link to a non-existent document → fails
anchor that matches no heading in the target file → fails
external URL with plain http instead of HTTPS → fails
```

## References

- Tool: `.github/workflows/tools/check_doc_links.py`
- Related: EG-DOC-30 (Markdown documents are formatted and uniform)
