<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Engineering Guidelines V2 — Rules: dev (discussion draft)

> STATUS: Discussion draft (German), committed as working state. Stand: 14 Regeln in 5 Gruppen (EG-DEV-10…51, Schema wie bei code/docs: 01–09 bleibt leer,
> Gruppen starten bei 10, 20, 30, 40, 50). Frisch nummeriert. Bodies auf Englisch. Strenge-Prinzip gilt: Binding-Default MUST, pipeline vor review.
> Katalog-Disziplin gilt: knapp, wenige Regeln (Owner).

## Struktur

| ID | Titel (DoD) | Enforcement | Binding |
|---|---|---|---|
| EG-DEV-10 | Commit messages follow Conventional Commits | pipeline | MUST |
| EG-DEV-11 | Versions follow Semantic Versioning | pipeline | MUST |
| EG-DEV-12 | Each branch addresses one topic and each commit is one step | review | MUST |
| EG-DEV-20 | main is protected and changes go through pull requests | pipeline | MUST |
| EG-DEV-21 | Branch names are lowercase and carry a prefix | pipeline | MUST |
| EG-DEV-22 | History is rewritten only outside protected branches | pipeline | MUST |
| EG-DEV-23 | Pull request branches run on the latest main | pipeline | MUST |
| EG-DEV-30 | Every pull request references an issue | pipeline | SHOULD |
| EG-DEV-31 | Issues carry type and area metadata | pipeline | MUST |
| EG-DEV-32 | Pull requests are reviewed by humans | pipeline | MUST |
| EG-DEV-33 | Pull requests are merged with a merge commit | pipeline | MUST |
| EG-DEV-40 | AI involvement is disclosed and has a human operator | pipeline | MUST |
| EG-DEV-50 | Every pull request runs the pipeline gates | pipeline | MUST |
| EG-DEV-51 | Issue and pull request templates are provided | pipeline | MUST |

Gruppen: Commits & Versionen (10–12), Branching (20–23), Issues & PRs (30–33), AI (40), CI (50–51).

## Warum je Regel (Owner-bestätigt)

| Regel | Warum |
|---|---|
| EG-DEV-10 Conventional Commits | Einheitliches Commit-Format macht die Historie maschinenlesbar (Basis für Versions-Bumps und Changelog) |
| EG-DEV-11 SemVer | Deterministische Versionen; genau ein getaggter Release-Commit macht Releases eindeutig identifizierbar |
| EG-DEV-12 Thema/Schritt | Übersichtliche Historie: ein Thema pro Branch, ein Schritt pro Commit hält Changes reviewbar |
| EG-DEV-20 main protected | main ist das Gate — nichts Ungeprüftes kommt auf main |
| EG-DEV-21 Branch-Namen | Einheitliche Namen machen Branches auffindbar; Delete-on-Merge hält das Repo sauber |
| EG-DEV-22 Mutabilität | Freiheit in der Entstehung, Kontrolle am Gate — History-Kosmetik ist nicht das Ziel |
| EG-DEV-23 aktuellster Main | PRs laufen immer auf aktuellem Main — keine Überraschungen beim Merge |
| EG-DEV-30 PR referenziert Issue | Jedes Change ist an ein diskutiertes Issue gebunden (Nachvollziehbarkeit) |
| EG-DEV-31 Issue-Metadaten | Metadaten machen Issues triagierbar und auffindbar |
| EG-DEV-32 Human Review | Vier-Augen-Prinzip sichert die Qualität am Gate |
| EG-DEV-33 Merge-Commit | Merge-Commits erhalten die Branch-Historie und machen Releases nachvollziehbar |
| EG-DEV-40 AI-Offenlegung | Verantwortung bleibt beim Menschen; AI-Beteiligung ist transparent |
| EG-DEV-50 Pipeline-Gates | Jedes PR durchläuft alle Pipeline-Regeln — das Gate sichert main; nach dem Merge genügt der Build |
| EG-DEV-51 Templates | Einheitliche Issue-/PR-Templates machen Einreichungen vollständig und triagierbar |

*Die Warum-Sätze werden bei der Erstellung der Regel-Dateien als erster Satz in den Body integriert (auf Englisch).*

## EG-DEV-10 — Commit messages follow Conventional Commits

```yaml
---
id: EG-DEV-10
title: Commit messages follow Conventional Commits
subject: dev
enforcement: pipeline
binding: MUST
---
```

Commit messages follow Conventional Commits 1.0.0 ([conventionalcommits.org](https://www.conventionalcommits.org/)) with all elements specified there.
Repository-specific details — mandatory scope, allowed types, and subject and body form — are pinned in the commit-lint config.

## EG-DEV-11 — Versions follow Semantic Versioning

```yaml
---
id: EG-DEV-11
title: Versions follow Semantic Versioning
subject: dev
enforcement: pipeline
binding: MUST
---
```

Version numbers follow Semantic Versioning 2.0.0 ([semver.org](https://semver.org/)). Development proceeds through pre-release suffixes (dev, alpha, rc), which
are never tagged. Each release has exactly one commit that carries the release version without suffix, and that commit is tagged — release tags are the only
tags. After a release, work continues directly with the next dev version.

## EG-DEV-12 — Each branch addresses one topic and each commit is one step

```yaml
---
id: EG-DEV-12
title: Each branch addresses one topic and each commit is one step
subject: dev
enforcement: review
binding: MUST
---
```

Each branch addresses one topic; multiple related problems may be solved in one branch as long as they belong to the same topic. Each commit is one step — one
problem solution.

## EG-DEV-20 — main is protected and changes go through pull requests

```yaml
---
id: EG-DEV-20
title: main is protected and changes go through pull requests
subject: dev
enforcement: pipeline
binding: MUST
---
```

main is protected: no direct pushes, no force pushes. Every change goes through a pull request with passing CI; main is never broken.

## EG-DEV-21 — Branch names are lowercase and carry a prefix

```yaml
---
id: EG-DEV-21
title: Branch names are lowercase and carry a prefix
subject: dev
enforcement: pipeline
binding: MUST
---
```

Branch names are lowercase and carry a prefix: a type from the pinned commit-lint config (feature written out in full), or an additional allowed prefix —
developer initials, dependabot, or vibe. The type list lives in the commit-lint config and applies to both commit messages and branch names. Delete-on-merge is
enabled: when a pull request is merged, its branch is deleted automatically. The executable pattern lives in the pinned branch-name check
(tools/check_branch_name.py).

## EG-DEV-22 — History is rewritten only outside protected branches

```yaml
---
id: EG-DEV-22
title: History is rewritten only outside protected branches
subject: dev
enforcement: pipeline
binding: MUST
---
```

History rewrites (rebase, force push) are confined to branches that are not protected. What counts is the result at the gate: the pull request with passing CI.
Enforced by the branch-protection ruleset, verified by the repository-contract check (tools/test_repository_contracts.py) in CI.

*Owner: „innerhalb eines Branches, der nicht protected ist, beliebig wildern darf — Rebases, Force Pushes … am Schluss zählt das Ergebnis am Gate, und Gate ist
der Pull-Request“. Als Pflicht formuliert (Erlaubnisse gehören nicht in den Katalog); Enforcement pipeline (Owner, Qualitätsrunde D: prevention entfällt) —
Branch-Protection-Ruleset, per Repo-Contract-Check in CI verifiziert.*

## EG-DEV-23 — Pull request branches run on the latest main

```yaml
---
id: EG-DEV-23
title: Pull request branches run on the latest main
subject: dev
enforcement: pipeline
binding: MUST
---
```

Pull request branches always run on the latest main. When main advances, the branch is rebased or main is merged into the branch.

## EG-DEV-30 — Every pull request references an issue

```yaml
---
id: EG-DEV-30
title: Every pull request references an issue
subject: dev
enforcement: pipeline
binding: SHOULD
---
```

Every pull request references the issue or issues it resolves, for example `Closes #42`. A pull request may resolve more than one issue. Few exceptions exist
for trivial fixes that cannot reasonably be discussed first (for example typos); the reason is stated in the pull request. Enforced by a pull-request body check
in CI.

## EG-DEV-31 — Issues carry type and area metadata

```yaml
---
id: EG-DEV-31
title: Issues carry type and area metadata
subject: dev
enforcement: pipeline
binding: MUST
---
```

Every issue has exactly one native type (Bug, Feature, or Task) and carries at least one type label and, where applicable, area labels. Type and area are
independent metadata layers and are never inferred from each other. Details live in the pinned issue templates and the triage workflow.

## EG-DEV-32 — Pull requests are reviewed by humans

```yaml
---
id: EG-DEV-32
title: Pull requests are reviewed by humans
subject: dev
enforcement: pipeline
binding: MUST
---
```

Every pull request requires a human review; the author never approves their own change if somebody else is available to cross-check it. In single-maintainer
repositories, self-approval is permitted. Enforced by the required-approvals ruleset.

## EG-DEV-33 — Pull requests are merged with a merge commit

```yaml
---
id: EG-DEV-33
title: Pull requests are merged with a merge commit
subject: dev
enforcement: pipeline
binding: MUST
---
```

Pull requests are merged with a merge commit, never squashed or rebased.

*Owner: neu aus der Lücken-Prüfung — „Merge-Strategie auf jeden Fall immer Merge-Commit“. Enforcement pipeline über die Repo-Merge-Settings.*

## EG-DEV-40 — AI involvement is disclosed and has a human operator

```yaml
---
id: EG-DEV-40
title: AI involvement is disclosed and has a human operator
subject: dev
enforcement: pipeline
binding: MUST
---
```

AI involvement in commits and pull requests is disclosed. An AI always has a human operator, who appears in the commit and in the pull request and carries
responsibility for everything submitted. The disclosure form is pinned in the commit conventions: a Co-Authored-By trailer crediting the AI, followed by a
single `AI: <model>` line naming the model used. Enforced by the AI-attribution check (tools/check_ai_attribution.py) in CI.

## EG-DEV-50 — Every pull request runs the pipeline gates

```yaml
---
id: EG-DEV-50
title: Every pull request runs the pipeline gates
subject: dev
enforcement: pipeline
binding: MUST
---
```

Every rule with enforcement `pipeline` is checked by a pipeline that runs on every pull request; merging before a green run is forbidden. After merging to main,
only the build must pass — the full test suite does not re-run on main.

## EG-DEV-51 — Issue and pull request templates are provided

```yaml
---
id: EG-DEV-51
title: Issue and pull request templates are provided
subject: dev
enforcement: pipeline
binding: MUST
---
```

Issue and pull request templates are provided (`.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`). Existence is enforced by the repository-contract
check (tools/test_repository_contracts.py) in CI.

## Qualitätsprüfung — Lücken, Strenge, Überlappungen

### Lücken (entschieden, Owner)

- **Merge-Strategie:** aufgenommen als **EG-DEV-33** (immer Merge-Commit).
- **Commit-Signierung:** keine Regel (Owner: „ist mir egal, da treffen wir keine Regeln“).
- **Tag-Form:** keine Regel — es gibt nur Release-Tags (Owner), in EG-DEV-11 vermerkt.

### Strenge-Prüfung

Bindung: alle MUST außer EG-DEV-30 SHOULD (Regel mit definierten Ausnahmen, Owner Qualitätsrunde). Enforcement stärkste machbare Form: EG-DEV-22 pipeline
(Branch-Protection-Ruleset, per Repo-Contract in CI verifiziert), EG-DEV-12 review (nicht maschinenprüfbar), EG-DEV-40 pipeline (AI-Attribution-Check in CI),
alle übrigen pipeline.

### Überlappungen (geprüft)

- **EG-DEV-10 vs. EG-DEV-11:** Bump-Ableitung verknüpft beide — in DEV-11 nur referenzieren, nicht duplizieren.
- **EG-DEV-20 / 22 / 23:** komplementär (Gate, Freiheit davor, Aktualität) — gewollt, keine Doppelung.
- **EG-DEV-30 vs. EG-DOC-41:** PR-Issue-Pflicht (dev) vs. Changelog-Issue-Pflicht (docs) — verschiedene Artefakte, klare Grenze.
- **EG-DEV-12 vs. EG-DEV-21/22:** Thema/Schritt (Inhalt) vs. Naming/Mutabilität (Form) — verschiedene Ansprüche, kein Overlap.

### CI-Runde (Runde 2)

- **Überlappungen:** DEV-50 vs. DEV-20 (dass vs. welche Checks am Gate) — komplementär; DEV-50 vs. DEV-32 (CI-Gates vs. Ruleset-Review) — verschiedene
  Mechanismen am selben Gate; DEV-51 vs. DEV-31 (Templates existieren vs. Metadaten-Inhalt) — komplementär.
- **Strenge:** DEV-50/51 pipeline/MUST (stärkste machbare Form).
