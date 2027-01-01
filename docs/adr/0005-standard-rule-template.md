<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# ADR-0005: Standard rule file template with normative/informative section classification

- Status: accepted
- Deciders: Johannes König (project owner)
- Date: 2026-12-29
- Technical Story: [#216](https://github.com/johkoenig/engineering-guidelines/issues/216)

## Context and Problem Statement

The 43 existing rule files in `rules/` have inconsistent section structures. Some have extra sections (EG-COD-51: Definitions, EG-DOC-41: two additional
sections), some lack Examples, and the normative/informative classification is not explicitly defined. A standard template with a fixed section order and clear
classification is needed so that tooling can rely on structure and consumers can distinguish binding rules from explanatory context.

## Decision Drivers

- Fixed section order ensures consistency and predictability across all rule files
- Explicit normative/informative classification distinguishes binding requirements from explanatory context
- Review enforcement is normative because manual review is still a form of enforcement
- Optional sections (Definitions, Examples) allow flexibility where helpful

## Considered Options

- Keep inconsistent structures: rejected because it prevents tooling and consumer understanding
- Fixed order with all sections mandatory: rejected because some rules do not need Definitions or Examples
- Fixed order with optional sections and explicit classification: chosen

## Decision Outcome

Chosen option: "Fixed section order with optional sections and explicit normative/informative classification"

The standard rule file template is:

```markdown
---
id: EG-XXX-NN
title: ...
enforcement: repo-config|pipeline|review
binding: MUST|SHOULD
last-change: X.Y.Z
---

# Title

## Purpose          ← informative
## Rule             ← normative
## Definitions      ← normative, optional
## Enforcement      ← normative (repo-config + pipeline + review)
## Examples         ← informative, optional
## References       ← informative
```

### Section classification

| Section | Classification | Required | Purpose |
|---|---|---|---|
| Title (H1) | normative | yes | Rule name, matches frontmatter `title` |
| Purpose | informative | yes | Rationale and context |
| Rule | normative | yes | The binding rule statement |
| Definitions | normative | optional | Term definitions needed by the rule |
| Enforcement | normative | yes | How the rule is enforced (repo-config, pipeline, and/or review; listed by value, highest first) |
| Examples | informative | optional | Good/bad examples illustrating the rule |
| References | informative | yes | Related rules and further reading |

### Key decisions

- Section order is fixed: Title, Purpose, Rule, Definitions, Enforcement, Examples, References
- Rule, Definitions, Enforcement are **normative**
- Purpose, Examples, References are **informative**
- Review Enforcement is **normative** (manual review is still a form of enforcement)
- `repo-config` Enforcement covers GitHub repository settings that are verified once as one-time setup outside the CI pipeline (one-time checks, not per pull
  request)
- Examples are **optional** but should be present where helpful
- Definitions is an optional normative section for term definitions needed by the rule
- Cross-cutting term definitions live in the central [glossary](../glossary.md); rule-local Definitions sections remain for rule-specific terms

### Consequences

- Good, because all rule files follow a consistent structure that tooling can rely on
- Good, because normative and informative content is clearly distinguishable
- Good, because consumers know which sections are binding vs. explanatory
- Bad, because existing rule files need migration to the new template (tracked in #217)

## More Information

- Issue: [#216](https://github.com/johkoenig/engineering-guidelines/issues/216)
- Migration of existing rules: [#217](https://github.com/johkoenig/engineering-guidelines/issues/217)
- Rule catalog: [rules/index.md](../../rules/index.md)
- Glossary of cross-cutting terms: [docs/glossary.md](../glossary.md)
- ADR-0001: [Engineering Guidelines V2 rule catalog](0001-rule-catalog-v2.md)
- ADR-0002: [Rule metadata last-change](0002-rule-metadata-last-change.md)
