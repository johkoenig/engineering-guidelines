---
id: EG-DEV-51
title: Issue and pull request templates are provided
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Issue and pull request templates are provided

## Purpose

Uniform issue and pull request templates make submissions complete and triageable.

## Rule

Issue and pull request templates are provided:

- Issue templates in `.github/ISSUE_TEMPLATE/`
- Pull request template at `.github/PULL_REQUEST_TEMPLATE.md`
- Templates guide contributors to provide necessary information
- The PR template includes a **AI-based review rule pre-check** section where AI agents list affected review rules and their compliance status

## Examples

### ✅ Good

The PR template at `.github/PULL_REQUEST_TEMPLATE.md` contains:

- Summary with issue reference
- Verification evidence
- AI disclosure
- **AI-based review rule pre-check table** (Rule | Compliant? | Rationale)
- Checklist

## Enforcement

- **Pipeline**: Repository-contract check (`tests/test_repository_contracts.py`) verifies existence
- Violations are blocking

## References

- Related: EG-DEV-30 (Every pull request references an issue)
- Related: EG-DEV-31 (Issues carry type and area metadata)
- Related: EG-DEV-40 (AI involvement is disclosed and has a human operator)
