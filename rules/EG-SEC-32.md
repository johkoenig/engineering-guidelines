---
id: EG-SEC-32
title: Known dependency vulnerabilities are handled by state
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Known dependency vulnerabilities are handled by state

Two states instead of a permanent blockade: fixable vulnerabilities go through the updater, unfixable ones are tracked as issues. Dependency audits run in the
pipeline. A known vulnerability with an available update is handled by the dependency updater. A known vulnerability without an available update — including
transitive vulnerabilities — gets an open security-labeled issue and is carried on the known-unfixed list at the repository root until upstream ships a fix; the
gate re-evaluates fix availability on every run. When a fix ships, the lock is bumped, the list entry is removed, and the issue is closed. The gate
(`.github/workflows/Tools/check_dependency_audit.py`, scanner pip-audit pinned in the requirements manifest) fails on unhandled vulnerabilities and on
allowlisted vulnerabilities that now have a fix available; the known-unfixed list lives in `known-unfixed.json` at the repository root, its entries reference
their security-labeled issue.
