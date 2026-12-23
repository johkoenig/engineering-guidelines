# V2 — Regelentwürfe: Subject law

> STATUS: Discussion draft (German), untracked, NOT for commit.
> Stand: Owner-Diktat Runde 1 (license.md), 5 Regeln in 2 Gruppen
> (EG-LAW-10…22, Schema wie bei code/docs/dev/sec: 01–09 bleibt leer, Gruppen
> starten bei 10, 20; Clean Break ohne Rücksicht auf V1-Historie, V1-Präfix
> LIC retiert mit V1). Bodies auf Englisch.
> Quelldatei: V1 license.md (6 Regeln, EG-LIC-01…06) — verarbeitet und
> gelöscht (Owner).
> Owner-Rahmen: Law läuft unter zwei Gesichtspunkten — (1) klar sein, unter
> welchen Bedingungen wir rausgeben (Release-Bedingungen), (2) Ehre, wem Ehre
> gebührt: sauber atributieren, wer mitgearbeitet hat und auf welche
> Inhaltsquellen/Bibliotheken wir uns stützen (Attribution).
> Strenge-Prinzip gilt: Binding-Default MUST, pipeline vor review.

## Struktur

| ID | Titel (DoD) | Absorbiert | Enforcement | Binding |
|---|---|---|---|---|
| EG-LAW-10 | Every repository carries a LICENSE file | V1 EG-LIC-01 | pipeline | MUST |
| EG-LAW-11 | Commentable files carry SPDX headers | V1 EG-LIC-04 (pre-commit → pipeline) | pipeline | MUST |
| EG-LAW-20 | AUTHORS.md names every contributor | neu (Owner) | pipeline | MUST |
| EG-LAW-21 | THIRD-PARTY-LICENSES.md lists all third-party licenses | V1 EG-LIC-03 + 06 (Listing-Anteil) | pipeline | MUST |
| EG-LAW-22 | Third-party licenses are compatible with the repository license | V1 EG-LIC-05 + 06 (Kompatibilitäts-Anteil) | review | MUST |

Gruppen: Release-Bedingungen (10–11), Attribution (20–22).

## Warum je Regel (Owner-bestätigt)

| Regel | Warum |
|---|---|
| EG-LAW-10 LICENSE | Klarheit über die Bedingungen, unter denen das Projekt genutzt und weitergegeben werden darf |
| EG-LAW-11 SPDX-Header | Lizenz und Copyright-Holder sind pro Datei maschinenprüfbar sichtbar |
| EG-LAW-20 AUTHORS | Ehre, wem Ehre gebührt — alle Mitwirkenden sind sauber atributiert |
| EG-LAW-21 Third-Party-Listing | Alle Fremdinhalte und ihre Lizenzen sind an einem Ort dokumentiert |
| EG-LAW-22 Kompatibilität | Nur lizenzkompatible Fremdinhalte kommen ins Repo — kein rechtliches Risiko |

*Die Warum-Sätze werden bei der Erstellung der Regel-Dateien als erster Satz in
den Body integriert (auf Englisch).*

## EG-LAW-10 — Every repository carries a LICENSE file

```yaml
---
id: EG-LAW-10
title: Every repository carries a LICENSE file
subject: law
enforcement: pipeline
binding: MUST
---
```

Every repository carries a LICENSE file at its root that states the project's
license in full. Existence is enforced by the repository-contract check (tools/test_repository_contracts.py) in CI.

*Owner: LIC-01 bleibt — „Lizenz ist Pflicht“.*

## EG-LAW-11 — Commentable files carry SPDX headers

```yaml
---
id: EG-LAW-11
title: Commentable files carry SPDX headers
subject: law
enforcement: pipeline
binding: MUST
---
```

Every file whose format supports comments carries two SPDX headers naming the
repository's license and its copyright holder. Formats without comment syntax
and the LICENSE file itself are exempt. Enforced by the pinned header check
in CI.

*Owner: LIC-04 bleibt. Enforcement von V1 `pre-commit` zu `pipeline` gehoben
  (pre-commit wird in V2 in pipeline subsumiert, keine Git-Hooks). Details
  (MD041 allow_preamble, Header-Script, Ausnahmen) liegen in den gepinnten
  Configs — Regelsatz-Prinzip.*

## EG-LAW-20 — AUTHORS.md names every contributor

```yaml
---
id: EG-LAW-20
title: AUTHORS.md names every contributor
subject: law
enforcement: pipeline
binding: MUST
---
```

Every contributor is named in AUTHORS.md at the repository root. A pipeline
check compares the git author history against AUTHORS.md.

*Owner: neu — „alle Autoren sauber in Authors genannt“. Komplementär zu
  EG-SEC-12: SEC-12 schränkt ein, WO Autorenschaft erscheinen darf (nur
  SPDX-Header + AUTHORS.md), LAW-20 fordert, DASS alle dort stehen.*

## EG-LAW-21 — THIRD-PARTY-LICENSES.md lists all third-party licenses

```yaml
---
id: EG-LAW-21
title: THIRD-PARTY-LICENSES.md lists all third-party licenses
subject: law
enforcement: pipeline
binding: MUST
---
```

THIRD-PARTY-LICENSES.md at the repository root lists all third-party content
the project relies on — dependencies and external sources — each with its
license and provenance. Adapted third-party text carries an attribution with
source and license. Existence is enforced by the repository-contract check (tools/test_repository_contracts.py) in CI.

*Owner: LIC-03 + LIC-06 (Listing-Anteil) vereint und umgezogen — Dependency-
  Lizenzen kommen in THIRD-PARTY-LICENSES.md statt in die Projektspec
  („kommt in Third-Party-Licenses“). Aufteilung auf Owner-Wunsch: Listing =
  pipeline, Kompatibilität = eigene Regel EG-LAW-22.*

## EG-LAW-22 — Third-party licenses are compatible with the repository license

```yaml
---
id: EG-LAW-22
title: Third-party licenses are compatible with the repository license
subject: law
enforcement: review
binding: MUST
---
```

All third-party licenses listed in THIRD-PARTY-LICENSES.md are compatible with
the repository license. Vendored third-party fixtures are only committed when
their license is verifiably compatible; per-file provenance (source URL,
upstream file, license) is recorded next to the fixtures.

*Owner: LIC-05 + LIC-06 (Kompatibilitäts-Anteil) — „Third-Party-Licenses
  müssen nicht nur alle gelistet werden, sondern sie müssen auch kompatibel
  sein“. Review, weil Kompatibilität ein Rechtsurteil ist, keine
  Maschinenprüfung.*

## Migrationsstand V1 license.md (6 Regeln)

| V1-ID | Schicksal |
|---|---|
| EG-LIC-01 | → EG-LAW-10 (LICENSE-Datei Pflicht) |
| EG-LIC-02 | **gestrichen** (Owner; Entscheidungsprozess, V1 convention — Kategorie in V2 tot) |
| EG-LIC-03 | → EG-LAW-21 (umgezogen: Dependency-Lizenzen in THIRD-PARTY-LICENSES.md) |
| EG-LIC-04 | → EG-LAW-11 (SPDX-Header; pre-commit → pipeline) |
| EG-LIC-05 | → EG-LAW-22 (Kompatibilität + Vendored-Fixtures) |
| EG-LIC-06 | → EG-LAW-21 (Listing + Attribution angepasster Texte); Kompatibilitäts-Anteil → EG-LAW-22 |

## Qualitätsprüfung

### Überlappungen (geprüft)

- **EG-LAW-20 vs. EG-SEC-12:** komplementär — SEC-12 schränkt ein, WO
  Autorenschaft erscheinen darf, LAW-20 fordert, DASS alle Autoren in
  AUTHORS.md stehen.
- **EG-LAW-11 vs. EG-SEC-12:** SPDX-Header sind eine der zwei erlaubten
  Autorenschafts-Stellen — SEC-12 erlaubt sie, LAW-11 fordert sie.
- **EG-LAW-21 vs. EG-LAW-22:** bewusste Aufteilung auf Owner-Wunsch —
  Listing (pipeline) vs. Kompatibilitätsurteil (review).
- **EG-LAW-10 vs. EG-LAW-11:** LICENSE-Datei (Gesamttext) vs. pro-Datei-
  Header — komplementär.

### Strenge-Prüfung

Alle 5 Regeln MUST. EG-LAW-22 review (Rechtsurteil, nicht maschinenprüfbar),
alle übrigen pipeline (stärkste machbare Form).

### Offene Fragen (Owner-Entscheidung ausstehend)

- **Qualitätsschleifen:** Owner kündigt mehrere Qualitäts-Pässe vor dem
  Endspurt an.
- **Danach (Endspurt):** README-Rewrite, repo-reife Regel-Dateien (English,
  SPDX, mdformat/markdownlint-clean), PR — die V2-Ableitung selbst ist mit
  law komplett (alle 133 V1-Regeln verarbeitet).
