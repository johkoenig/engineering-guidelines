# V2 — Regelentwürfe: Subject sec

> STATUS: Discussion draft (German), committed as working state.
> Stand: Owner-Diktat Runden 1–2 (security.md, privacy.md, dependencies.md),
> 9 Regeln in 3 Gruppen (EG-SEC-10…32, Schema wie bei code/docs/dev: 01–09
> bleibt leer, Gruppen starten bei 10, 20, …; Clean Break ohne Rücksicht auf
> V1-Historie). Bodies auf Englisch.
> Quelldateien: V1 security.md (14 Regeln) und V1 privacy.md (10 Regeln) —
> verarbeitet und gelöscht (Owner). dependencies.md (5 Regeln) —
> verarbeitet (Runde 2) und gelöscht (Owner).
> Strenge-Prinzip gilt: Binding-Default MUST, pipeline vor review.
> Katalog-Disziplin gilt: knapp, wenige Regeln (Owner).

## Struktur

| ID | Titel (DoD) | Absorbiert | Enforcement | Binding |
|---|---|---|---|---|
| EG-SEC-10 | Secrets are provided only via secured channels | V1 EG-SEC-06 + 07 | pipeline | MUST |
| EG-SEC-11 | Only synthetic data is used | V1 EG-PRV-01…05 + 07…10 | review | MUST |
| EG-SEC-12 | Authorship appears only in SPDX headers and AUTHORS.md | V1 EG-PRV-06 (präzisiert, Owner) | pipeline | MUST |
| EG-SEC-20 | State-of-the-art security scanning runs in the pipeline | V1 EG-SEC-04 + 05 | pipeline | MUST |
| EG-SEC-21 | Workflow actions are pinned to commit SHAs | V1 EG-SEC-14 | pipeline | MUST |
| EG-SEC-22 | Workflow permissions are least privilege | V1 EG-CI-03 (aus dev, Owner) | pipeline | MUST |
| EG-SEC-30 | Vulnerabilities have a confidential reporting channel | V1 EG-SEC-01 + 02 + 03 | pipeline | MUST |
| EG-SEC-31 | Dependency updates are automated | V1 EG-DEP-01…03 (Owner-bestätigt) | pipeline | MUST |
| EG-SEC-32 | Known dependency vulnerabilities are handled by state | V1 EG-DEP-05 (eigener Punkt, Owner) | pipeline | MUST |

Gruppen: Daten im Repo (10–12), Pipeline & Workflow (20–22), Externe
Abläufe (30–32).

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

*Die Warum-Sätze werden bei der Erstellung der Regel-Dateien als erster Satz in
den Body integriert (auf Englisch).*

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

Secrets are stored as secrets on the code development platform and are only
provided to the pipeline at runtime; secrets are never stored in the
repository.

*Owner: EG-SEC-06/07 — „geheime Daten nur über gesicherte Kanäle, wie zum
  Beispiel Secrets oder ähnliches“.*

## EG-SEC-11 — Only synthetic data is used

```yaml
---
id: EG-SEC-11
title: Only synthetic data is used
subject: sec
enforcement: review
binding: MUST
---
```

Only synthetic data is used: no real personal data, real names, real email
addresses, or real file names enter the project at any level — code, tests,
logs, configuration, documentation, commit messages, or issue and pull request
texts. This applies in particular to AI-generated content. Authorship
information and AI-attribution trailers (EG-SEC-12, EG-DEV-40) are exempt.

*Owner: PRV-01…05 + 07…10 konsolidiert — „keine echten Daten, nur
  synthetische Daten. Auch keine Dateinamen, keine echten Namen, keine echten
  E-Mails.“ Nicht maschinenprüfbar → review.*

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

In project files, authorship information (names and email addresses of
contributors) appears only in SPDX headers and in AUTHORS.md; commit metadata
and trailers are exempt. A pipeline check verifies that no authorship
information appears elsewhere in project files.

*Owner: PRV-06 präzisiert — „Autoren stehen nur in ganz bestimmten Stellen,
  nämlich im SPDX-Header und in der Authors-MD. Das kann man Pipeline prüfen.“
  Konflikt mit EG-DEV-40 gelöst (Owner): „Im Commit wird natürlich auch der
  Autor angegeben“ — Commit-Metadaten und Trailer sind ausgenommen.*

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

State-of-the-art static security scanning (for example Semgrep and CodeQL)
runs in the pipeline on every pull request and is blocking: any finding fails
the pipeline.

*Owner: EG-SEC-04/05 zusammengefasst, „ausformuliert“.*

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

Every `uses:` reference in workflow files is pinned to a full commit SHA;
mutable tags and branches are forbidden. Local actions (`./…`) are exempt.
Enforced by a pipeline check.

*Owner: EG-SEC-14 behalten — „pipeline prüfbar, dass man echte Commits pinnt
  und keine Versionen“.*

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

Workflow permissions are least privilege, and `persist-credentials: false` is
the default. Enforced by a pipeline check.

*Owner: V1 EG-CI-03 als Regel aufgenommen („Least Privilege als Regel
  aufnehmen“).*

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

Every repository has a SECURITY.md that describes a confidential channel for
vulnerability reports. The channel form (platform-private reporting, security
mailbox, or equivalent) is pinned per platform by the project owner. Existence
is enforced by the repository-contract check (tools/test_repository_contracts.py) in CI.

*Owner: EG-SEC-01/02/03 zusammengefasst — „wir wollen einen vertraulichen
  Kanal, wie auch immer der aussieht“. Enforcement pipeline statt V1-review
  (Strenge-Prinzip: Existenz ist per Repo-Contract prüfbar).*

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

An automatic dependency updater (for example Dependabot) is mandatory and runs
at least weekly, creating pull requests. Updates are grouped per ecosystem:
minor and patch updates of one ecosystem go into a single pull request, major
updates stay separate. Schedule and grouping are pinned in the updater
configuration (for example `.github/dependabot.yml`) and checked in CI.

*Owner: DEP-01…03 zu einer Regel konsolidiert (bestätigt: „inhaltlich passt
  das so“); Schedule und Grouping in der Updater-Config gepinnt
  (Regelsatz-Prinzip).*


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

Dependency audits run in the pipeline. A known vulnerability with an available
update is handled by the dependency updater. A known vulnerability without an
available update — including transitive vulnerabilities — gets an open
security-labeled issue and is carried on the known-unfixed list at the repository root
until upstream ships a fix; the gate re-evaluates fix availability on every
run. When a fix ships, the lock is bumped, the list entry is removed, and the
issue is closed.

*Owner: DEP-05 als eigener Punkt — Zwei Zustände: (1) Vulnerability + Update →
  der Updater handhabt es; (2) Vulnerability ohne Update (ggf. transitiv) →
  Issue aufmachen und als Non-Vulnerability mitschleifen. „Das haben wir
  aktuell im Mistral AI Workflows Repo laufen, da funktioniert das sehr gut.“*
## Migrationsstand V1 security.md (14 Regeln)

| V1-ID | Schicksal |
|---|---|
| EG-SEC-01 | → EG-SEC-30 (SECURITY.md + vertraulicher Kanal) |
| EG-SEC-02 | → EG-SEC-30 (Kanalform pro Platform gepinnt) |
| EG-SEC-03 | → EG-SEC-30 (dto.) |
| EG-SEC-04 | → EG-SEC-20 (SAST in der Pipeline) |
| EG-SEC-05 | → EG-SEC-20 (blocking) |
| EG-SEC-06 | → EG-SEC-10 (Secrets als Platform-Secrets) |
| EG-SEC-07 | → EG-SEC-10 (nie im Repo) |
| EG-SEC-08 | **gestrichen** (Owner: SEC-08…12 komplett raus) |
| EG-SEC-09 | **gestrichen** (dto.) |
| EG-SEC-10 | **gestrichen** (dto.) |
| EG-SEC-11 | **gestrichen** (dto.) |
| EG-SEC-12 | **gestrichen** (dto.) |
| EG-SEC-13 | **gestrichen** (Owner; CI-Runde: Post-Merge-Runs unwichtig) |
| EG-SEC-14 | → EG-SEC-21 (Actions auf Commit-SHAs gepinnt) |

## Migrationsstand V1 privacy.md (10 Regeln)

| V1-ID | Schicksal |
|---|---|
| EG-PRV-01 | → EG-SEC-11 (keine personenbezogenen Daten) |
| EG-PRV-02 | → EG-SEC-11 (öffentliche Flächen eingeschlossen) |
| EG-PRV-03 | → EG-SEC-11 (Prävention statt Löschung) |
| EG-PRV-04 | → EG-SEC-11 (teilweise Identifier = echte Daten) |
| EG-PRV-05 | → EG-SEC-11 (Incident-Records synthetisch) |
| EG-PRV-06 | → EG-SEC-12 (Autorenschaft nur SPDX/AUTHORS; Commits ausgenommen) |
| EG-PRV-07 | → EG-SEC-11 (keine operativen Daten) |
| EG-PRV-08 | → EG-SEC-11 (synthetische Daten) |
| EG-PRV-09 | → EG-SEC-11 (AI-Content synthetisch) |
| EG-PRV-10 | → EG-SEC-11 (Diagnostics synthetisch/sanitized); Verweis auf gelöschtes coding.md entfällt |

## Migrationsstand V1 dependencies.md (5 Regeln)

| V1-ID | Schicksal |
|---|---|
| EG-DEP-01 | → EG-SEC-31 (Updater Pflicht) |
| EG-DEP-02 | → EG-SEC-31 (weekly + Config-Check) |
| EG-DEP-03 | → EG-SEC-31 (Grouping) |
| EG-DEP-04 | **gestrichen** (Owner: Replikation — PR-Regeln gelten für alle PRs; „Prozesse so weit automatisieren wie möglich ist klar“) |
| EG-DEP-05 | → EG-SEC-32 (eigener Punkt, Zwei-Zustände-Logik, Owner) |

## Geparkte Punkte — erledigt

| Punkt | Schicksal |
|---|---|
| V1 EG-RPD-08 (Env-/Secret-Bindings fail-closed) | **gestrichen** (Owner folgt Empfehlung; Kern in EG-SEC-10) |
| V1 EG-CI-03 (Least Privilege) | → EG-SEC-22 |
| Actions-Pinning (Lücken-Kandidat) | durch EG-SEC-21 (= V1 EG-SEC-14) erledigt — kein Gap |
| V1 EG-CI-08-Verweis auf EG-SEC-13 | mit EG-SEC-13 gestrichen |

## Qualitätsprüfung

### Überlappungen (geprüft)

- **EG-SEC-10 vs. EG-SEC-11:** Secrets (Credentials) vs. personenbezogene
  Daten — verschiedene Kategorien, klare Grenze.
- **EG-SEC-12 vs. EG-DEV-40:** Konflikt gelöst — Commit-Metadaten und Trailer
  sind ausgenommen (Owner: „Im Commit wird natürlich auch der Autor
  angegeben“).
- **EG-SEC-20 vs. EG-DEV-50:** DEV-50 ist die Meta-Regel (jede Pipeline-Regel
  läuft auf jedem PR), SEC-20 eine konkrete Instanz (SAST) — komplementär.
- **EG-SEC-22 vs. EG-SEC-21:** beide Workflow-Härtung, verschiedene Aspekte
  (Rechte vs. Pinning) — komplementär.
- **EG-SEC-32 vs. EG-SEC-20:** Dependency-Audit (Lock-Datei) vs. SAST
  (Quellcode) — verschiedene Tool-Klassen, komplementär; Owner wollte DEP-05
  bewusst als eigenen Punkt.
- **EG-SEC-31 vs. dev-PR-Regeln:** Update-PRs folgen den normalen PR-Regeln
  (DEV-20/30/32/33) — DEP-04 daher als Replikation gestrichen.

### Strenge-Prüfung

Alle 9 Regeln MUST. EG-SEC-11 review (nicht maschinenprüfbar), alle übrigen
pipeline (stärkste machbare Form).

### Offene Fragen (Owner-Entscheidung ausstehend)

- **Gruppierung:** umgesetzt (Owner: 3 Gruppen à 3 Regeln — Daten im Repo
  10–12, Pipeline & Workflow 20–22, Externe Abläufe 30–32).
- **Qualitäts-Pass V2 Security:** Owner kündigt an, die Qualität noch zu
  steigern.
- **Commit/Push der sec-Runde inkl. gelöschter V1-Quellen:** freigegeben und
  erledigt (Owner).
- **law-Block (license.md, 6 Regeln):** danach.
