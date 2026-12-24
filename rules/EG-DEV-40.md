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
- The **human operator** should be identifiable (appears in the commit or pull request)
- The **speaking name and email** of the AI or human are **optional** — only the model name is required

### Acceptable attribution variants

| Scenario | Author | Co-Author | Model line | Severity |
|----------|--------|-----------|------------|----------|
| AI as author | AI tool | Human (name + email) | `AI: <model>` or `Assisted-by: <model>` | ✅ OK |
| AI as author, no human co-author | AI tool | — | `AI: <model>` | ⚠️ Warning (soft fail) |
| Human as author | Human | AI tool (name + email) | `AI: <model>` or `Assisted-by: <model>` | ✅ OK |
| Minimal | Human | — | `Assisted-by: <model>` or `Assisted-by: <name>` | ✅ OK |
| Human only | Human | — | (none) | ✅ OK |
| AI contribution without model | any | any | (none) | ❌ Error (blocking) |

## Examples

### ✅ Good

```
# Variant 1: AI is author, human is co-author
Author: Mistral Vibe <vibe@mistral.ai>
Co-Authored-By: John Doe <john@example.com>
AI: mistral-large-4-0
```

```
# Variant 2: Human is author, AI is co-author
Author: John Doe <john@example.com>
Co-Authored-By: Mistral Vibe <vibe@mistral.ai>
AI: mistral-large-4-0
```

```
# Variant 3: Minimal — only model named
Author: John Doe <john@example.com>
Assisted-by: mistral-large-4-0
```

```
# Variant 4: Assisted-by with name instead of model
Author: John Doe <john@example.com>
Assisted-by: Mistral Vibe
```

```
# Variant 5: Pure human contribution — no attribution needed
Author: John Doe <john@example.com>
```

### ⚠️ Warning (soft fail — pipeline continues)

```
# AI is author without human co-author
Author: Mistral Vibe <vibe@mistral.ai>
AI: mistral-large-4-0
# Warning: no human operator identified
```

### ❌ Bad (blocking error)

```
# AI contribution without model name
Author: John Doe <john@example.com>
Co-Authored-By: Mistral Vibe <vibe@mistral.ai>
# Missing: AI: <model> or Assisted-by: <model>
```

## Enforcement

- **Pipeline**: `.github/workflows/tools/check_ai_attribution.py` checks AI-attribution in commits
- **Errors** (missing model name): blocking — pipeline fails
- **Warnings** (AI as author without human co-author): soft fail — pipeline continues with warning
- Exit code 0 = success (warnings allowed), exit code 1 = errors (blocking)

## References

- Tool: `.github/workflows/tools/check_ai_attribution.py`
- Related: EG-SEC-12 (Authorship appears only in allowed places)
