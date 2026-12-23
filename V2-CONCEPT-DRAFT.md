<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Engineering Guidelines V2 — Konzeptpapier (Diskussionsentwurf)

> STATUS: Discussion draft (German), committed as working state. A repo-ready version must be English, carry SPDX headers, and be mdformat/markdownlint-clean.
>
> Stand: Ableitung abgeschlossen — 54 Regeln in 5 Subjects (code 18, docs 8, dev 14, sec 9, law 5), die bisherigen Quelldateien sind gelöscht, Qualitätsrunden
> (Strenge, Überlappungen, Lücken, Altlasten-Strip) durchlaufen. Nächste Schritte: repo-ready Regeldateien unter `rules/`, generierte Index-Sichten,
> README-Neuschreibung, PR mit Human Review.

## 1. Entscheidungen (bestätigt)

1. **Ablage:** eine Datei pro Regel unter `rules/EG-<ID>.md`. Stabile Adresse — Konsumenten-Repos verlinken tief auf einzelne Regeln; IDs bleiben daher ab
   Veröffentlichung stabil.
1. **Katalog nur mit checkbaren Regeln.** Enforcement in Präferenzordnung: `pipeline` | `review` (stärkste zuerst; bei der Wahl die stärkste machbare Form).
   `prevention` entfällt (Owner) — strukturelle Unmöglichkeit wird als `pipeline` über Rulesets/Repo-Contract abgebildet. `linter`/`pre-commit` werden in
   `pipeline` subsumiert, keine Git-Hooks. `convention` entfällt. Owner-Shärfung: so strikt wie möglich — `pipeline` ist der Default, `review` nur wenn eine
   Maschinenprüfung nicht machbar ist. Regeldetails liegen SSOT-konform in gepinnten Configs (z. B. `markdownlint.yaml` für Markdown); für andere Subjects legt
   der Project-Owner den Regelsatz fest. Project-Owner ist, wer administrativ über das Repo entscheiden darf (Owner-Definition). Review-Verständnis (Owner):
   Review ist menschlicher Gesamteindruck — Approval oder Kommentar; strukturierte Prüfungen laufen über Pipeline bzw. KI.
1. **Metadaten minimal:** 5 Frontmatter-Felder (`id`, `title`, `subject`, `enforcement`, `binding`) plus Body.
1. **Subject:** genau eines pro Regel, trägt das ID-Präfix. Subject-Katalog: §3 — 5 Fächer; `architecture` entfällt (ADR-Regeln liegen bei docs, EG-DOC-40).
1. **Binding:** nur `MUST` / `SHOULD` (MAY entfällt). `MUST` = absolut, Verstoss blockiert. `SHOULD` = die Regel gilt grundsätzlich, definierte Ausnahmen sind
   erlaubt (z. B. PRs ohne Issue bei Typo-Fixes, mutable Daten in Ausnahmefällen); ein Verstoss ohne greifende Ausnahme wird gemeldet. Default ist `MUST`.
   Matrix in §2.
1. **Meta-Wissen bleibt Prosa** außerhalb des Katalogs.
1. **Positive Selektion:** V2 startet leer; nur aktiv adoptierte Regeln werden übernommen, Default ist Nicht-Übernahme. Katalog-Disziplin (Owner): Guidelines
   bleiben knapp — lieber wenige Regeln, die eingehalten werden, als viele, die niemand beachtet; der Rückfluss von Kleinigkeiten aus Reviews vermüllt den
   Katalog, deshalb werden Review-Kleinigkeiten nicht als Regeln aufgenommen.
1. **Bewusster Breaking Change** (Owner): Es existieren keine alten Deep-Links; der Übergang erfolgt via separatem Branch (`djk/v2`), Merge am Ende.
1. **Indexe = generierte Sichten:** Sichten (pro Subject, pro Enforcement) werden aus `rules/` generiert und enthalten nur Links + Title — kein duplizierter
   Regeltext, `rules/` bleibt Single Source of Truth.
1. **Abbruchkriterium:** v2.0.0 ist abgeschlossen, wenn der Katalog vollständig steht — je Regel eine bewusste Adoptionsentscheidung.

## 2. Das minimale Regelformat

```markdown
---
id: EG-COD-51
title: Code coverage is at least 80 percent
subject: code
enforcement: pipeline
binding: MUST
---

CI enforces a minimum code coverage of 80 percent; below that the pipeline fails.
```

Der **Body** ist der normative Regeltext: er beschreibt, was gilt bzw. was geprüft wird. Die Frontmatter-Felder klassifizieren ihn. Mehr gibt es nicht.

| Bestandteil | Bedeutung |
|---|---|
| `id` | `EG-<SUBJECT>-<NN>`, stabil, nie wiederverwendet |
| `title` | Kurztext für Übersichten |
| `subject` | genau einer aus dem Subject-Katalog (§3), steckt im ID-Präfix |
| `enforcement` | `pipeline` \\ |
| `binding` | `MUST` \\ |
| Body | normativer Regeltext: was gilt / was geprüft wird |

### Binding-Semantik (beschlossen)

| Binding | pipeline | review |
|---|---|---|
| MUST | Check fails, Merge blockiert | Blocking Finding, Merge blockiert |
| SHOULD | Report/Warnung, Ausnahme prüfen | Non-blocking Finding, Ausnahme prüfen → ggf. Backlog-Issue |

`SHOULD` bedeutet (Owner, Qualitätsrunde): Die Regel gilt grundsätzlich, definierte Ausnahmen sind erlaubt. Ein Verstoss ohne greifende Ausnahme wird gemeldet.
`prevention` entfällt als Enforcement-Wert (Owner, Qualitätsrunde D).

## 3. Subject-Katalog (final)

Leitideen (Owner): **code** = alles, dessen Änderung das Programmverhalten ändert; **docs** = weglassbar ohne Verhaltensänderung; **sec** = Abwehr von Schäden
(breit); **law** = alle rechtlichen Angelegenheiten; **dev** = der Coding-Workflow, wie Code entsteht (Branches, Commits, PRs, Reviews, Pipelines, Builds).

| Subject | Präfix | Regeln |
|---|---|---|
| code | EG-COD | 18 |
| docs | EG-DOC | 8 |
| sec | EG-SEC | 9 |
| law | EG-LAW | 5 |
| dev | EG-DEV | 14 |

> **Owner-Notiz (Gretchenfrage: ADRs → docs).** Begründung: (1) Verhaltenstest — eine ADR-Datei ist weglassbar, ohne dass sich das Programmverhalten ändert →
> docs. (2) Artifact vs. Prozess — Regeln über Artefakte und ihre Pflege gehören zu docs/code/sec/law, Regeln über Workflow-Verhalten zu dev; EG-DOC-40 ist eine
> Artefakt-Regel. (3) Orthogonale Achsen — die ADR-*Pflicht* (z. B. Gate vor Merge) ist eine Enforcement-Frage (`enforcement: review`), keine Subject-Frage. Dev
> käme nur für Regeln über den Entscheidungsprozess selbst in Frage.

Summe: 54 Regeln auf 5 Subjects. Nummerierungsschema: 01–09 bleibt je Subject leer, die Gruppen starten bei 10, 20, 30, … (Owner). IDs folgen dem Subject-Präfix
und bleiben ab Veröffentlichung stabil — nie renummeriert, nie wiederverwendet. Owner-Notiz: `flow` als Name für dev verworfen (konnotiert DevOps/gesamten
Lifecycle zu breit), `dev` bei leichter Unschärfe gewählt.

## 4. Was gegenüber früheren Drafts entfällt

- Phasen-Dimension, Concerns/Verification/Scope, `convention`, 6-Dimensionen-Schema.
- **Codemod und Triage-Maschinerie** (Runde 7): positive Selektion ersetzt die automatische Übernahme — V2 startet leer, es gibt nichts zu codemodden.

## 5. Stand der Ableitung

Alle 54 Regeln sind in den fünf Subjects abgeleitet und als Working State committed (`V2-REGELN-*.md`); die bisherigen Quelldateien sind gelöscht.
Qualitätsrunden durchlaufen: Strenge (MUST-Default, pipeline vor review), Überlappungen und Lücken je Subject, Altlasten-Strip. Nächste Schritte: repo-ready
Regeldateien unter `rules/` (englisch, SPDX-Header, mdformat/markdownlint-clean), generierte Index-Sichten, README-Neuschreibung, PR mit Human Review.

## 6. Backlog

Bewusst nicht vorab entschieden (Owner, Runde 13): Adoptions-Details wie Batch-Größe und Vorgehen je Subject — werden bei Beginn der Adoption festgelegt.

### Regel-Kandidaten

- **CODEOWNERS** — geparkt (Owner: „optional, für den Moment streichen“). Reaktivierung bei Bedarf entscheiden.
- **„Benennung von Dateien"** (Arbeitstitel; vorläufig `subject: code`, `enforcement: pipeline`, `binding: MUST`) — bewusst noch **nicht** als Regel angelegt,
  wird noch erweitert (Owner, Runde 13). Erste Aspekte:
  1. Dateinamen werden case-insensitive behandelt: keine Namen, die sich nur in Groß-/Kleinschreibung unterscheiden (Vorfall `SECURITY.md` vs. `security.md`).
  1. Keine Zeichen in Dateinamen, die unter Windows nicht auscheckbar sind.

### Sonstiges

- **CI-Gates für Pipeline-Regeln** (SAST, strikte Typprüfung, Docstring-Lint, Link-Check, PR-Issue-Referenz, Pinning-Manifeste, Dependency-Audit,
  Secrets-/Authorship-Scans): nach dem `rules/`-Endspurt als eigene Arbeitspakete (Owner).
- **GitHub-Ruleset:** Required Check umbenennen zu `EG-DEV-50: all checks are green before merge` (Owner, GitHub-Seite).
