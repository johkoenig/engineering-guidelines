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

This ensures everyone knows where to jump to. Each audience has its authoritative document: AGENTS.md addresses AI agents, CONTRIBUTING.md addresses developers,
the ADRs address AI agents and developers alike, and the README addresses users. A developer should know the developer and user documents; an AI agent must know
the AI, developer, and user documents. The documents reference each other in a reference chain instead of replicating content.

AGENTS.md contains above all how far the AI may act autonomously (for example pushing or creating pull requests) and further instructions that steer automation.
How to work is identical for humans and machines and therefore lives in CONTRIBUTING.md or the ADRs, not duplicated in AGENTS.md.

Required files are enforced by the repository-contract check (tests/test_repository_contracts.py) in CI. AGENTS.md lies at the repository root.
