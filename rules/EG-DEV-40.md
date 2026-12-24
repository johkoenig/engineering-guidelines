---
id: EG-DEV-40
title: AI involvement is disclosed and has a human operator
enforcement: pipeline
binding: MUST
last-change: 2.0.0-dev.0
---

<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# AI involvement is disclosed and has a human operator

## Purpose

Responsibility stays with the human; AI involvement is transparent.

## Rule

AI involvement in commits and pull requests is disclosed:

- An AI always has a **human operator** who appears in the commit and in the pull request
- The human operator carries responsibility for everything submitted
- The disclosure form is pinned in the commit conventions:
  - A `Co-Authored-By` trailer crediting the AI
  - Followed by a single `AI: <model>` line naming the model used
- "Assisted-by" lines are retired and never allowed

## Examples

### ✅ Good

```
commit message

Co-Authored-By: Mistral Vibe <vibe@mistral.ai>
AI: mistral-large-4-0
```

### ❌ Bad

```
commit message

Assisted-by: Claude  # retired form
```

```
commit message
AI: gpt-4  # missing Co-Authored-By trailer
```

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_ai_attribution.py` checks AI-attribution in commits
- Violations are blocking

## References

- Tool: `.github/workflows/tools/check_ai_attribution.py`
- Related: EG-SEC-12 (Authorship appears only in allowed places)
