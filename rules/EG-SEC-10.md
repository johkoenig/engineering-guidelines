---
id: EG-SEC-10
title: Secrets are provided only via secured channels
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Secrets are provided only via secured channels

## Purpose

Secrets stay outside the repository, so a leak into the repo is excluded.

## Rule

Secrets are stored as secrets on the code development platform and are only provided to the pipeline at runtime:

- Secrets are **never stored in the repository**
- A pipeline check scans every tracked text file for common secret material:
  - Private key blocks
  - Platform token forms
  - Credential assignments
- A documented pragma exempts synthetic test fixtures
- **Vendored third-party code is exempt** from the secrets-scan pragma requirements, because vendored code cannot carry allow pragmas and must remain
  byte-identical to the external source
- Matches are reported **without echoing the matched text**

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_secrets.py` scans every tracked text file
- Violations are blocking

## Examples

### ✅ Good: secret stays outside the repository

```text
workflow injects the secret from the platform secret store at runtime only
test fixture uses a synthetic placeholder value, exempted via the documented pragma
```

### ❌ Bad: secret material in the repository

```text
credential assignment committed in a source file → secrets scan fails, match reported without echoing the text
private key block committed in a configuration file → secrets scan fails
```

## References

- Tool: `.github/workflows/tools/check_secrets.py`
- Related: EG-SEC-11 (Only synthetic data is used)
- Glossary: [Third-party code (vendored and adopted)](../docs/glossary.md)
