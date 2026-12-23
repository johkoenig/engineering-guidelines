# V2 — Regelentwürfe: Subject docs

> STATUS: Discussion draft (German), untracked, NOT for commit.
> Stand: Owner-Diktat, 8 Regeln in 4 Gruppen (EG-DOC-10…41, Schema wie bei code:
> 01–09 bleibt leer, Gruppen starten bei 10, 20, 30, 40; Clean Break ohne
> Rücksicht auf V1-Historie). Bodies auf Englisch.
> Quelldateien: V1 documentation.md (10 Regeln) und V1 markdown.md (5 Regeln) —
> beide vollständig verarbeitet und gelöscht (Owner); die Migrationstabellen
> unten bleiben als Historie (V1-IDs in linker Spalte unverändert).
> Die Code-Dokumentationsregel bleibt bewusst in code (EG-COD-60, Datei-Grenze).
> Markdown in 2 Regeln (Owner: Formatierung + Ordered Lists zu einer Regel
> gemergt, per Pipeline enforced — wird aktuell so gemacht), Markdown-
> Spezifikation wird nicht repliziert (Owner). Tools: mdformat (Formatter) +
> markdownlint-cli2 (Linter), gepinnte Configs im Repo.

## Struktur

| ID | Titel (DoD) | Absorbiert | Enforcement | Binding |
|---|---|---|---|---|
| EG-DOC-10 | Documentation has exactly one authoritative location | V1 EG-DOC-11 inkl. Führungs-Frage | review | MUST |
| EG-DOC-11 | Developer documentation is in English | V1 EG-DOC-01; V1 EG-DOC-03 gelöscht; „AI-facing“ entfernt (Owner: KI kann Developer oder User sein) | review | MUST |
| EG-DOC-20 | Each audience has its authoritative document | V1 EG-DOC-02 + EG-DOC-04 + Verweiskette + Lesemodell (Owner) | review | MUST |
| EG-DOC-30 | Markdown documents are formatted and uniform | V1 EG-MKD-01 + Ordered-Lists-Aspekt aus MKD-02 (sequenziell statt alles „1.“); MKD-02-Katalog nicht repliziert | pipeline | MUST |
| EG-DOC-31 | Tables are compact | V1 EG-MKD-03 (bestätigt) | pipeline | MUST |
| EG-DOC-32 | Links in documentation are valid | neu aus Lücke L1 (Owner: aufnehmen) | pipeline | MUST |
| EG-DOC-40 | Architecture decisions are recorded as ADRs | V1 EG-DOC-05 + MADR-Standard (Owner) | review | MUST |
| EG-DOC-41 | Changelog entries are short and link to their ticket | V1 EG-DOC-06 + 07 + 08 + 10 | pipeline | MUST |

Gruppen: Prinzipien (10–11), Dokumentenstruktur (20), Formate (30–32),
Prozess-Artefakte (40–41).

## Warum je Regel

| Regel | Warum |
|---|---|
| EG-DOC-10 SSOT | Damit nicht an verschiedenen Stellen verschiedene Dokumentationsstände existieren (Owner) |
| EG-DOC-11 Sprache | Damit jeder alles versteht (Owner) |
| EG-DOC-20 Audience | Damit jeder weiß, wohin er springen muss (Owner) |
| EG-DOC-30 Markdown allgemein | Stellt sicher, dass Änderungen atomar sind, weil Formatierung immer forciert wird (Owner) |
| EG-DOC-31 Tables | Eigene Regel, weil klassisches Markdown mit Tabellen nicht richtig umgehen kann und hier eigene Formate und Linter verwendet werden (Owner) |
| EG-DOC-32 Links | Damit keine toten Links in der Doku liegen (Owner: L1 aufgenommen) |
| EG-DOC-40 ADRs | Steigert die Dokumentationsqualität: Entscheidungen bleiben nachvollziehbar dokumentiert (Owner, leicht geschärft) |
| EG-DOC-41 Changelog | Steigert die Lesbarkeit durch standardisiertes Changelog; Changelog ist user-facing — nur für Nutzer sichtbare funktionale Änderungen, keine Commit-Messages, Typos oder Refactorings (Owner) |

*Die Warum-Sätze werden bei der Erstellung der Regel-Dateien als erster Satz in
den Body integriert (auf Englisch), damit jede Regel ihren Grund selbst trägt.*

## EG-DOC-10 — Documentation has exactly one authoritative location

```yaml
---
id: EG-DOC-10
title: Documentation has exactly one authoritative location
subject: docs
enforcement: review
binding: MUST
---
```

Every fact has exactly one authoritative location per language; secondary
documents link to it instead of restating it. Documentation is never replicated —
references connect the documentation locations. New information is documented in
exactly one place, and changes resolve duplications by moving to the
authoritative location and leaving a link.

Where documentation and implementation disagree, the implementation is
authoritative for behavior; documentation is authoritative for decisions and
processes.

## EG-DOC-11 — Developer documentation is in English

```yaml
---
id: EG-DOC-11
title: Developer documentation is in English
subject: docs
enforcement: review
binding: MUST
---
```

English is the standard for everything developer-facing.

*Owner: „AI-facing“ entfernt — eine KI kann Developer oder User sein, nur halt
automatisiert; wichtig ist nur, dass Developer-Docs englisch sind.*

## EG-DOC-20 — Each audience has its authoritative document

```yaml
---
id: EG-DOC-20
title: Each audience has its authoritative document
subject: docs
enforcement: review
binding: MUST
---
```

Each audience has its authoritative document, and the documents reference each
other in a reference chain: AGENTS.md addresses AI agents only and points to
CONTRIBUTING.md; CONTRIBUTING.md addresses AI agents and developers and points
to the README and the ADRs; ADRs address AI agents and developers.

Users read only the README; developers read everything except AGENTS.md. The
README is user-facing in content, plus one small "how to contribute" paragraph
that links to CONTRIBUTING.md.

AGENTS.md contains above all how far the AI may act autonomously (for example
pushing or creating pull requests) and further instructions that steer
automation. How to work is identical for humans and machines and therefore lives
in CONTRIBUTING.md or the ADRs, not duplicated in AGENTS.md.

Required files are enforced by the repository-contract check (tools/test_repository_contracts.py) in CI. AGENTS.md lies at
the repository root.

## EG-DOC-30 — Markdown documents are formatted and uniform

```yaml
---
id: EG-DOC-30
title: Markdown documents are formatted and uniform
subject: docs
enforcement: pipeline
binding: MUST
---
```

Markdown documents in the repository are formatted and uniform. Ordered lists
are numbered sequentially (1, 2, 3, …), not with every item numbered 1. It does
not matter whether a deterministic formatter or the AI formats them — what
matters is that formatted documents land in the repo; the pinned formatter
mdformat and the pinned linter markdownlint-cli2 check the result in CI. The
style is defined precisely enough that rendering a document repeatably produces
the same document.

*Owner: Formatierungs- und Ordered-Lists-Regel zu einer Regel gemergt, per
Pipeline enforced („das wird aktuell auch so gemacht“ — gepinnte Tools mdformat
+ markdownlint-cli2 in CI). Markdown-Spezifikation nicht replizieren (auch nicht
textlich); der Mechanismus (Formatter vs. KI) ist frei, das geprüfte Ergebnis
zählt. Sequenzielle Ordered-List-Nummerierung ist die einzige inhaltliche
Änderung an der ohnehin hohen Qualität der Repo-Markdown-Dateien; V1 EG-MKD-02
erlaubte beides.*

## EG-DOC-31 — Tables are compact

```yaml
---
id: EG-DOC-31
title: Tables are compact
subject: docs
enforcement: pipeline
binding: MUST
---
```

Table separator rows contain no spaces. Table rows are not aligned — each row is
only as long as necessary, so adding a row with long content does not require
reflowing the other rows. The pinned linter markdownlint-cli2 and the formatter
mdformat verify the table style in CI.

*Owner: Separator-Reihe ohne Leerzeichen (als Regel übernommen); Zeilen nicht
ausgerichtet, damit eine neue lange Zeile keine anderen nachziehen muss.
Entspricht V1 EG-MKD-03. Eigene Regel, weil klassisches Markdown mit Tabellen
nicht richtig umgehen kann und eigene Formate/Linter dafür verwendet werden.*

## EG-DOC-32 — Links in documentation are valid

```yaml
---
id: EG-DOC-32
title: Links in documentation are valid
subject: docs
enforcement: pipeline
binding: MUST
---
```

Links in documentation are valid. A link checker in CI verifies that no link in
the documentation is broken.

*Owner: L1 aufgenommen — pipeline, MUST, Gruppe Formate.*

## EG-DOC-40 — Architecture decisions are recorded as ADRs

```yaml
---
id: EG-DOC-40
title: Architecture decisions are recorded as ADRs
subject: docs
enforcement: review
binding: MUST
---
```

Architecture decisions are recorded as ADRs in docs/. ADRs follow the MADR
template standard (https://adr.github.io/madr/); the template variant is pinned
per repository.

## EG-DOC-41 — Changelog entries are short and link to their ticket

```yaml
---
id: EG-DOC-41
title: Changelog entries are short and link to their ticket
subject: docs
enforcement: pipeline
binding: MUST
---
```

The changelog is mandatory and follows Keep a Changelog. It is user-facing:
entries describe functional changes visible to users, not commit messages.
Internal changes without user-visible effect — for example refactorings or typo
fixes — are omitted; they do not need an issue and do not belong in the
changelog. Entries are short — at most two lines, without the 72-character
commit limit — and reference the ticket in which the content stands. Every entry
ends with the issue ID plus a link. A release adds a new version heading rather
than an entry. Format and line count are checked in CI.

## Migrationsstand V1 documentation.md

| V1-ID | Schicksal |
|---|---|
| EG-DOC-01 | → EG-DOC-11 (Developer-Doku = Englisch; „AI-facing“ entfernt) |
| EG-DOC-02 | → EG-DOC-20 (Audience-Dokumente + Verweiskette + Lesemodell) |
| EG-DOC-03 | **gelöscht** (Owner) — zusätzliche User-Sprachen brauchen keine Regel und keinen Satz |
| EG-DOC-04 | → EG-DOC-20 (CONTRIBUTING obligatorisch, Repo-Contract-Check) |
| EG-DOC-05 | → EG-DOC-40 (ADRs in `docs/`, MADR-Standard referenziert) |
| EG-DOC-06 | → EG-DOC-41 (Changelog: kurz, max. zwei Zeilen) |
| EG-DOC-07 | → EG-DOC-41 (funktionale Inhalte statt Commit-Nachricht; keine 72-Zeichen-Grenze) |
| EG-DOC-08 | → EG-DOC-41 (Keep a Changelog verbindlich) |
| EG-DOC-10 | → EG-DOC-41 (ID + Link zum Issue; Changes ohne Issue kommen nicht ins Changelog) |
| EG-DOC-11 | → EG-DOC-10 (SSOT + Führungs-Frage: Implementierung führt bei Verhalten, Dokumentation bei Entscheidungen/Prozessen) |

## Migrationsstand V1 markdown.md

| V1-ID | Schicksal |
|---|---|
| EG-MKD-01 | → EG-DOC-30 (per Pipeline enforced, wie aktuell: mdformat + markdownlint-cli2 in CI; Formatter-oder-KI frei, das geprüfte Ergebnis zählt) |
| EG-MKD-02 | aufgeteilt: Ordered-Lists-Aspekt → EG-DOC-30 (gemergt, sequenziell statt alles „1.“); übriger Style-Katalog **gestrichen** (Owner: Markdown nicht replizieren; allgemeine Einheitlichkeit in EG-DOC-30) |
| EG-MKD-03 | → EG-DOC-31 (bestätigt: Separator ohne Leerzeichen, Zeilen unausgerichtet) |
| EG-MKD-04 | **gestrichen** (Owner: Kleinigkeit) |
| EG-MKD-05 | **gestrichen** (Owner: Kleinigkeit) |

## Abgrenzungen — Stand

- **Führungs-Frage (gelöst):** Implementierung führt bei Verhalten, Dokumentation
  bei Entscheidungen und Prozessen — Satz in EG-DOC-10; keine Verschiebung zu den
  code-Evidenzregeln.
- **AGENTS.md-Schnittstelle (gelöst):** AGENTS.md liegt im Root; ein `.agents/`-Ordner
  existiert nicht (nicht mit dem internen `.agents`-Repo verwechseln). V1 EG-STR-07
  gestrichen, V1 EG-STR-06 durch EG-DOC-20 abgedeckt — dev-Notizen aktualisiert.
- **Englisch-Doppelung (gelöst):** Satz „in English“ aus EG-COD-60 entfernt;
  EG-DOC-11 sagt nur noch „English is the standard for everything developer-facing“;
  „AI-facing“ entfernt (Owner: KI kann Developer oder User sein). Zusätzliche
  User-Sprachen: keine Regel, kein Satz.
- **ADR-Template (gelöst):** EG-DOC-40 referenziert den öffentlichen Standard
  **MADR** (https://adr.github.io/madr/, Owner: „Wir nehmen MADR“) — SSOT-konform:
  verlinken statt Template in den Body zu kopieren. Template-Variante wird pro
  Repository gepinnt.
- **Verweiskette (gelöst):** Owner: „keine Hierarchie, sondern eine Verweiskette;
  ich denke es ist klar wer was lesen muss“ — keine eigene Regel, die Kette bleibt
  im Body von EG-DOC-20, das Lesemodell steht daneben.
- **Markdown-Umfang (gelöst):** 2 Regeln statt Style-Katalog (Owner: Formatierung
  und Listen zu einer Regel, pipeline-enforced wie aktuell); EG-MKD-04 und
  EG-MKD-05 gestrichen (Kleinigkeiten); MKD-02-Katalog nicht repliziert.
- **Changelog-Scope (gelöst):** Owner: Changelog ist user-facing — keine Typos,
  keine Refactorings, keine Changes ohne Issue; der PR-Referenz-Fallback entfällt.
  Releases ändern den Changelog als Ganzes (neue Versions-Überschrift), kein
  Eintrag im klassischen Sinn nötig (Owner).
- **Regeldetails (gelöst):** Owner: Markdown-Regeln werden in `markdownlint.yaml`
  definiert; bei anderen Subjects entscheidet der Project-Owner den Regelsatz.

## Qualitätsprüfung — Lücken, Strenge, Überlappungen, Clustering

### Überlappungen (geprüft)

- **EG-DOC-10 vs. EG-DOC-20:** SSOT regelt Fakten (genau ein Ort, Verweise statt
  Replikate), EG-DOC-20 regelt Dokumenten-Rollen (wer liest was). Die Verweiskette
  ist die SSOT-Umsetzung über Dokumente hinweg — keine Doppelung, bewusst so.
- **EG-DOC-30 vs. EG-DOC-31:** Tabellen sind Markdown — die Trennung ist eine
  bewusste Owner-Entscheidung: Klassisches Markdown kann mit Tabellen nicht
  richtig umgehen, dafür werden eigene Formate und Linter verwendet (Warum zu
  EG-DOC-31).
- **EG-DOC-11 vs. EG-COD-60:** Sprachregel liegt genau einmal in EG-DOC-11
  (bereits gelöst, siehe Abgrenzungen).
- **EG-DOC-41 vs. dev (Commit-Regeln):** Commit-Messages gehören zu dev,
  Changelog zu docs — klare Grenze, kein Overlap.

### Strenge-Prüfung (Owner: „Vergiss Senken — im Gegenteil: so strikt wie möglich“)

Prinzip (ins Concept-Dokument übernommen): Binding-Default ist **MUST**, `SHOULD`
nur als bewusste Ausnahme; Enforcement so streng wie machbar — **pipeline vor
review**, review nur wenn eine Maschinenprüfung nicht machbar ist.

| Regel | Binding | Enforcement | Strenge-Prüfung |
|---|---|---|---|
| EG-DOC-10 SSOT | MUST | review | Pipeline müsste Duplikate erraten — review bleibt, MUST bleibt |
| EG-DOC-11 Sprache | MUST | review | Sprachprüfung in CI fehleranfällig — review bleibt, MUST bleibt |
| EG-DOC-20 Audience | MUST | review | Dateiexistenz läuft bereits per Repo-Contract-Check in CI (pipeline-Anteil im Body); Verweisketten-Inhalt = review |
| EG-DOC-30 Markdown | MUST | pipeline | bereits die stärkste machbare Form |
| EG-DOC-31 Tabellen | MUST | pipeline | bereits die stärkste machbare Form; MUST bleibt (Owner: strikt, kein SHOULD) |
| EG-DOC-32 Links | MUST | pipeline | bereits die stärkste machbare Form |
| EG-DOC-40 ADRs | MUST | review | ADR-Pflicht maschinell nicht zuverlässig prüfbar — review bleibt, MUST bleibt (kein SHOULD für Mini-Entscheidungen) |
| EG-DOC-41 Changelog | MUST | pipeline | bereits die stärkste machbare Form |

### Lücken (entschieden, Owner)

- **L1 Link-Gültigkeit:** aufgenommen als **EG-DOC-32** (pipeline, MUST, Gruppe
  Formate).
- **L2 Changelog-Scope:** geklärt — Changelog ist **user-facing**; nur
  funktionale, für Nutzer sichtbare Changes mit Issue; Typos, Refactorings und
  Changes ohne Issue entfallen; PR-Referenz-Fallback entfernt (Body EG-DOC-41
  angepasst).
- **L3 Code-Beispiele:** gestrichen (Owner). Markdown-Details werden in
  `markdownlint.yaml` definiert; bei anderen Subjects entscheidet der
  Project-Owner den Regelsatz.

### Clustering (angewandt)

Owner: „arbeite das mal so in die v2-datei ein“ — Umnummerierung angewandt,
Referenzen in V2-REGELN-CODE.md (EG-DOC-03→11) und V2-REGELN-DEV.md
(EG-DOC-02→20) mitgezogen. Schema wie bei code: 01–09 bleibt leer, Gruppen
starten bei 10, 20, 30, 40.

| Gruppe | IDs | Regeln (alt → neu) |
|---|---|---|
| Prinzipien | 10–11 | 10 SSOT (alt 01), 11 Developer-Doku englisch (alt 03) |
| Dokumentenstruktur | 20 | 20 Audience-Dokumente + Verweiskette (alt 02) |
| Formate | 30–32 | 30 Markdown formatiert/einheitlich (alt 06), 31 Tabellen kompakt (alt 07), 32 Links gültig (neu, L1) |
| Prozess-Artefakte | 40–41 | 40 ADRs (alt 04), 41 Changelog (alt 05) |

Reihenfolge-Logik: erst Prinzipien (Grundlagen), dann Dokumentenstruktur (wer
liest was), dann Formate (wie Dokumente aussehen), dann Prozess-Artefakte (was
im Prozess entsteht).
