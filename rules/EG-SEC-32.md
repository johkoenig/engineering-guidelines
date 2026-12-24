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
pipeline with the dependency-management system of the language in use — for Java for example Maven or Gradle, for Python for example pip, for PHP for example
Composer; the most common ecosystems are covered first, and the concrete gate implementation happens consumer-side. A known vulnerability with an available
update is handled by the dependency updater. A known vulnerability without an available update — including transitive vulnerabilities — gets an open
security-labeled issue and is carried on the known-unfixed list at the repository root until upstream ships a fix; the gate re-evaluates fix availability on
every run. When a fix ships, the lock is bumped, the list entry is removed, and the issue is closed. The gate fails on unhandled vulnerabilities and on
allowlisted vulnerabilities that now have a fix available; the known-unfixed list lives in `known-unfixed.json` at the repository root, its entries reference
their security-labeled issue.
