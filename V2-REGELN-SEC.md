<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Engineering Guidelines V2 — Rules: sec (discussion draft)

> STATUS: Discussion draft (German), committed as working state. Stand: 9 Regeln in 3 Gruppen (EG-SEC-10…32: Daten im Repo 10–12, Pipeline & Workflow 20–22,
> Externe Abläufe 30–32). Frisch nummeriert. Bodies auf Englisch. Strenge-Prinzip gilt: Binding-Default MUST, pipeline vor review. Katalog-Disziplin gilt:
> knapp, wenige Regeln (Owner).

## Struktur

| ID | Titel (DoD) | Enforcement | Binding |
|---|---|---|---|
| EG-SEC-10 | Secrets are provided only via secured channels | pipeline | MUST |
| EG-SEC-11 | Only synthetic data is used | review | SHOULD |
| EG-SEC-12 | Authorship appears only in SPDX headers and AUTHORS.md | pipeline | MUST |
| EG-SEC-20 | State-of-the-art security scanning runs in the pipeline | pipeline | MUST |
| EG-SEC-21 | Workflow actions are pinned to commit SHAs | pipeline | MUST |
| EG-SEC-22 | Workflow permissions are least privilege | pipeline | MUST |
| EG-SEC-30 | Vulnerabilities have a confidential reporting channel | pipeline | MUST |
| EG-SEC-31 | Dependency updates are automated | pipeline | MUST |
| EG-SEC-32 | Known dependency vulnerabilities are handled by state | pipeline | MUST |

Gruppen: Daten im Repo (10–12), Pipeline & Workflow (20–22), Externe Abläufe (30–32).

## Warum je Regel (Owner-bestätigt)

| Regel | Warum |
|---|---|
| EG-SEC-10 Secrets | Secrets bleiben außerhalb des Repos — ein Leak ins Repo ist ausgeschlossen |
| EG-SEC-11 Synthetisch | Keine echten Daten im Projekt — Privatsphäre by Design, auch bei AI-Content |
| EG-SEC-12 Autorenschaft | Autorenschaft ist an genau zwei Stellen sichtbar und maschinenprüfbar — kein verstreuter Personenbezug |
| EG-SEC-20 SAST | Bekannte Schwachstellen werden automatisch und blockierend gefunden, bevor Code gemergt wird |
| EG-SEC-21 Pinning | Gepinnte Commits verhindern, dass kompromittierte Action-Repos still Pipeline-Code ändern |
| EG-SEC-22 Least Privilege | Minimale Workflow-Rechte begrenzen den Schaden kompromittierter Pipelines |
| EG-SEC-30 Kanal | Melder finden einen vertraulichen Weg, Schwachstellen zu melden — ohne öffentlichen Druck |
| EG-SEC-31 Dep-Updates | Automatisierte, gruppierte Updates halten Abhängigkeiten aktuell, ohne PR-Flut |
| EG-SEC-32 Dep-Vulns | Zwei Zustände statt Dauerblockade: fixbare Vulnerabilities gehen über den Updater, unfixbare werden als Issue geführt |

*Die Warum-Sätze werden bei der Erstellung der Regel-Dateien als erster Satz in den Body integriert (auf Englisch).*

## EG-SEC-10 — Secrets are provided only via secured channels

```yaml
---
id: EG-SEC-10
title: Secrets are provided only via secured channels
subject: sec
enforcement: pipeline
binding: MUST
---
```

Secrets are stored as secrets on the code development platform and are only provided to the pipeline at runtime; secrets are never stored in the repository.

## EG-SEC-11 — Only synthetic data is used

```yaml
---
id: EG-SEC-11
title: Only synthetic data is used
subject: sec
enforcement: review
binding: SHOULD
---
```

Only synthetic data is used: no real personal data, real names, real email addresses, or real file names enter the project at any level — code, tests, logs,
configuration, documentation, commit messages, or issue and pull request texts. This applies in particular to AI-generated content. Authorship information and
AI-attribution trailers (EG-SEC-12, EG-DEV-40) are exempt.

## EG-SEC-12 — Authorship appears only in SPDX headers and AUTHORS.md

```yaml
---
id: EG-SEC-12
title: Authorship appears only in SPDX headers and AUTHORS.md
subject: sec
enforcement: pipeline
binding: MUST
---
```

In project files, authorship information (names and email addresses of contributors) appears only in SPDX headers and in AUTHORS.md; commit metadata and
trailers are exempt. A pipeline check verifies that no authorship information appears elsewhere in project files.

## EG-SEC-20 — State-of-the-art security scanning runs in the pipeline

```yaml
---
id: EG-SEC-20
title: State-of-the-art security scanning runs in the pipeline
subject: sec
enforcement: pipeline
binding: MUST
---
```

State-of-the-art static security scanning (for example Semgrep and CodeQL) runs in the pipeline on every pull request and is blocking: any finding fails the
pipeline.

## EG-SEC-21 — Workflow actions are pinned to commit SHAs

```yaml
---
id: EG-SEC-21
title: Workflow actions are pinned to commit SHAs
subject: sec
enforcement: pipeline
binding: MUST
---
```

Every `uses:` reference in workflow files is pinned to a full commit SHA; mutable tags and branches are forbidden. Local actions (`./…`) are exempt. Enforced by
a pipeline check.

## EG-SEC-22 — Workflow permissions are least privilege

```yaml
---
id: EG-SEC-22
title: Workflow permissions are least privilege
subject: sec
enforcement: pipeline
binding: MUST
---
```

Workflow permissions are least privilege, and `persist-credentials: false` is the default. Enforced by a pipeline check.

## EG-SEC-30 — Vulnerabilities have a confidential reporting channel

```yaml
---
id: EG-SEC-30
title: Vulnerabilities have a confidential reporting channel
subject: sec
enforcement: pipeline
binding: MUST
---
```

Every repository has a SECURITY.md that describes a confidential channel for vulnerability reports. The channel form (platform-private reporting, security
mailbox, or equivalent) is pinned per platform by the project owner. Existence is enforced by the repository-contract check (tools/test_repository_contracts.py)
in CI.

## EG-SEC-31 — Dependency updates are automated

```yaml
---
id: EG-SEC-31
title: Dependency updates are automated
subject: sec
enforcement: pipeline
binding: MUST
---
```

An automatic dependency updater (for example Dependabot) is mandatory and runs at least weekly, creating pull requests. Updates are grouped per ecosystem: minor
and patch updates of one ecosystem go into a single pull request, major updates stay separate. Schedule and grouping are pinned in the updater configuration
(for example `.github/dependabot.yml`) and checked in CI.

## EG-SEC-32 — Known dependency vulnerabilities are handled by state

```yaml
---
id: EG-SEC-32
title: Known dependency vulnerabilities are handled by state
subject: sec
enforcement: pipeline
binding: MUST
---
```

Dependency audits run in the pipeline. A known vulnerability with an available update is handled by the dependency updater. A known vulnerability without an
available update — including transitive vulnerabilities — gets an open security-labeled issue and is carried on the known-unfixed list at the repository root
until upstream ships a fix; the gate re-evaluates fix availability on every run. When a fix ships, the lock is bumped, the list entry is removed, and the issue
is closed.

## Qualitätsprüfung

### Überlappungen (geprüft)

- **EG-SEC-10 vs. EG-SEC-11:** Secrets (Credentials) vs. personenbezogene Daten — verschiedene Kategorien, klare Grenze.
- **EG-SEC-12 vs. EG-DEV-40:** Konflikt gelöst — Commit-Metadaten und Trailer sind ausgenommen (Owner: „Im Commit wird natürlich auch der Autor angegeben“).
- **EG-SEC-20 vs. EG-DEV-50:** DEV-50 ist die Meta-Regel (jede Pipeline-Regel läuft auf jedem PR), SEC-20 eine konkrete Instanz (SAST) — komplementär.
- **EG-SEC-22 vs. EG-SEC-21:** beide Workflow-Härtung, verschiedene Aspekte (Rechte vs. Pinning) — komplementär.

### Strenge-Prüfung

Bindung: alle MUST außer EG-SEC-11 SHOULD (Regel mit definierten Ausnahmen — Autorenschaft/AI-Trailer, Owner Qualitätsrunde). EG-SEC-11 review (nicht
maschinenprüfbar), alle übrigen pipeline (stärkste machbare Form).

### Offene Fragen (Owner-Entscheidung ausstehend)

- **Gruppierung:** umgesetzt (Owner: 3 Gruppen à 3 Regeln — Daten im Repo 10–12, Pipeline & Workflow 20–22, Externe Abläufe 30–32).
- **Qualitäts-Pass V2 Security:** Owner kündigt an, die Qualität noch zu steigern.
- **law-Block (license.md, 6 Regeln):** danach.
