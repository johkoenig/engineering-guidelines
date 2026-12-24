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

Responsibility stays with the human; AI involvement is transparent. The exact attribution format is flexible — what matters is that AI involvement is disclosed and the model is named.

## Rule

AI involvement in commits and pull requests is disclosed. The attribution format is flexible, but the following principles apply:

- **No attribution at all** = human contribution (acceptable)
- **AI contribution** must name the **exact LLM model used** — this is mandatory (blocking)
- When **AI is the author**, a **human co-author** must be present:
  - With human co-author → **Warning** (soft fail, pipeline continues)
  - Without human co-author → **Error** (blocking)
- The **speaking name and email** of the AI or human are **optional** — only the model name is required

### Severity overview

| Scenario | Author | Co-Author | Model line | Severity |
|----------|--------|-----------|------------|----------|
| AI as author + human co-author | AI tool | Human | `AI: <model>` | ⚠️ Warning (soft fail) |
| AI as author, no human co-author | AI tool | — | `AI: <model>` | ❌ Error (blocking) |
| Human as author + AI co-author | Human | AI tool | `AI: <model>` | ✅ OK |
| Minimal attribution | Human | — | `Assisted-by: <model>` | ✅ OK |
| Human only | Human | — | (none) | ✅ OK |
| AI contribution without model | any | any | (none) | ❌ Error (blocking) |

## Examples

### ✅ Good

```
# Human is author, AI is co-author
Author: John Doe <john@example.com>
Co-Authored-By: Mistral Vibe <vibe@mistral.ai>
AI: mistral-large-4-0
```

```
# Minimal — only model named
Author: John Doe <john@example.com>
Assisted-by: mistral-large-4-0
```

```
# Pure human contribution — no attribution needed
Author: John Doe <john@example.com>
```

### ⚠️ Warning (soft fail — pipeline continues)

```
# AI is author WITH human co-author
Author: Mistral Vibe <vibe@mistral.ai>
Co-Authored-By: John Doe <john@example.com>
AI: mistral-large-4-0
# Warning: AI as primary author (soft fail)
```

### ❌ Bad (blocking error)

```
# AI is author WITHOUT human co-author
Author: Mistral Vibe <vibe@mistral.ai>
AI: mistral-large-4-0
# Error: no human operator identified
```

```
# AI contribution without model name
Author: John Doe <john@example.com>
Co-Authored-By: Mistral Vibe <vibe@mistral.ai>
# Error: missing model name
```

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_ai_attribution.py` checks AI-attribution in commits
- **Errors** (blocking):
  - AI contribution without model name
  - AI as author without human co-author
- **Warnings** (soft fail, pipeline continues):
  - AI as author with human co-author
- Exit code 0 = success (warnings allowed), exit code 1 = errors (blocking)

## References

- Tool: `.github/workflows/tools/check_ai_attribution.py`
- Related: EG-SEC-12 (Authorship appears only in allowed places)
