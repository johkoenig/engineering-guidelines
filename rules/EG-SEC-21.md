---
id: EG-SEC-21
title: Workflow actions are pinned to commit SHAs
enforcement: pipeline
binding: MUST
last-change: 3.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Workflow actions are pinned to commit SHAs

## Purpose

Pinned commits prevent compromised action repositories from silently changing pipeline code.

## Rule

Every `uses:` reference in workflow files is pinned to a **full commit SHA**:

- Mutable tags and branches are **forbidden**
- Local actions (`./…`) are **exempt**
- **Sub-path actions** (for example `github/codeql-action/init@<sha>`) are valid when pinned to a **full commit SHA** like any other action
- A release version in a trailing comment is allowed and encouraged

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_action_pins.py` checks action pinning
- Violations are blocking

## Examples

### ✅ Good

```yaml
- uses: actions/checkout@8e5e7e5ab8b370d6c329ec480221332ada57f0ab  # v4.1.1
- uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065  # v5
- uses: github/codeql-action/init@6530cf330144226370f985059ecc05a27c93ec2c  # v3 (sub-path action)
```

### ❌ Bad

```yaml
- uses: actions/checkout@v4  # mutable tag
- uses: actions/checkout@main  # mutable branch
```

## References

- Tool: `.github/workflows/tools/check_action_pins.py`
- Related: EG-COD-21 (Builds are deterministic)
- Related: EG-SEC-22 (Workflow permissions are least privilege)
