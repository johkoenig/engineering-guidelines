---
id: EG-DOC-20
title: Each audience has its authoritative document
enforcement: review
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Each audience has its authoritative document

This ensures everyone knows where to jump to. Each audience has its authoritative document, and the documents reference each other in a reference chain:
AGENTS.md addresses AI agents only and points to CONTRIBUTING.md; CONTRIBUTING.md addresses AI agents and developers and points to the README and the ADRs; ADRs
address AI agents and developers.

Users read only the README; developers read everything except AGENTS.md. The README is user-facing in content, plus one small "how to contribute" paragraph that
links to CONTRIBUTING.md.

AGENTS.md contains above all how far the AI may act autonomously (for example pushing or creating pull requests) and further instructions that steer automation.
How to work is identical for humans and machines and therefore lives in CONTRIBUTING.md or the ADRs, not duplicated in AGENTS.md.

Required files are enforced by the repository-contract check (.github/workflows/tools/test_repository_contracts.py) in CI. AGENTS.md lies at the repository
root.
