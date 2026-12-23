<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Engineering Guidelines V2 — Rules: law (discussion draft)

> STATUS: Discussion draft (German), committed as working state. Stand: 5 Regeln in 2 Gruppen (EG-LAW-10…22: Release-Bedingungen 10–11, Attribution 20–22).
> Frisch nummeriert. Bodies auf Englisch. Owner-Rahmen: Law läuft unter zwei Gesichtspunkten — Release-Bedingungen (unter welchen Bedingungen wir rausgeben) und
> Attribution (Ehre, wem Ehre gebührt: wer mitgearbeitet hat und auf welche Quellen wir uns stützen). Strenge-Prinzip gilt: Binding-Default MUST, pipeline vor
> review.

## Struktur

| ID | Titel (DoD) | Enforcement | Binding |
|---|---|---|---|
| EG-LAW-10 | Every repository carries a LICENSE file | pipeline | MUST |
| EG-LAW-11 | Commentable files carry SPDX headers | pipeline | SHOULD |
| EG-LAW-20 | AUTHORS.md names every contributor | pipeline | MUST |
| EG-LAW-21 | THIRD-PARTY-LICENSES.md lists all third-party licenses | pipeline | MUST |
| EG-LAW-22 | Third-party licenses are compatible with the repository license | review | MUST |

Gruppen: Release-Bedingungen (10–11), Attribution (20–22).

## Warum je Regel (Owner-bestätigt)

| Regel | Warum |
|---|---|
| EG-LAW-10 LICENSE | Klarheit über die Bedingungen, unter denen das Projekt genutzt und weitergegeben werden darf |
| EG-LAW-11 SPDX-Header | Lizenz und Copyright-Holder sind pro Datei maschinenprüfbar sichtbar |
| EG-LAW-20 AUTHORS | Ehre, wem Ehre gebührt — alle Mitwirkenden sind sauber atributiert |
| EG-LAW-21 Third-Party-Listing | Alle Fremdinhalte und ihre Lizenzen sind an einem Ort dokumentiert |
| EG-LAW-22 Kompatibilität | Nur lizenzkompatible Fremdinhalte kommen ins Repo — kein rechtliches Risiko |

*Die Warum-Sätze werden bei der Erstellung der Regel-Dateien als erster Satz in den Body integriert (auf Englisch).*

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

Every repository carries a LICENSE file at its root that states the project's license in full. Existence is enforced by the repository-contract check
(tools/test_repository_contracts.py) in CI.

## EG-LAW-11 — Commentable files carry SPDX headers

```yaml
---
id: EG-LAW-11
title: Commentable files carry SPDX headers
subject: law
enforcement: pipeline
binding: SHOULD
---
```

Every file whose format supports comments carries two SPDX headers naming the repository's license and its copyright holder. Formats without comment syntax and
the LICENSE file itself are exempt. Enforced by the pinned header check in CI.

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

Every contributor is named in AUTHORS.md at the repository root. A pipeline check compares the git author history against AUTHORS.md.

*Owner: neu — „alle Autoren sauber in Authors genannt“. Komplementär zu EG-SEC-12: SEC-12 schränkt ein, WO Autorenschaft erscheinen darf (nur SPDX-Header +
AUTHORS.md), LAW-20 fordert, DASS alle dort stehen.*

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

THIRD-PARTY-LICENSES.md at the repository root lists all third-party content the project relies on — dependencies and external sources — each with its license
and provenance. Adapted third-party text carries an attribution with source and license. Existence is enforced by the repository-contract check
(tools/test_repository_contracts.py) in CI.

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

All third-party licenses listed in THIRD-PARTY-LICENSES.md are compatible with the repository license. Vendored third-party fixtures are only committed when
their license is verifiably compatible; per-file provenance (source URL, upstream file, license) is recorded next to the fixtures.

## Qualitätsprüfung

### Überlappungen (geprüft)

- **EG-LAW-20 vs. EG-SEC-12:** komplementär — SEC-12 schränkt ein, WO Autorenschaft erscheinen darf, LAW-20 fordert, DASS alle Autoren in AUTHORS.md stehen.
- **EG-LAW-11 vs. EG-SEC-12:** SPDX-Header sind eine der zwei erlaubten Autorenschafts-Stellen — SEC-12 erlaubt sie, LAW-11 fordert sie.
- **EG-LAW-21 vs. EG-LAW-22:** bewusste Aufteilung auf Owner-Wunsch — Listing (pipeline) vs. Kompatibilitätsurteil (review).
- **EG-LAW-10 vs. EG-LAW-11:** LICENSE-Datei (Gesamttext) vs. pro-Datei- Header — komplementär.

### Strenge-Prüfung

Bindung: alle MUST außer EG-LAW-11 SHOULD (Format-Ausnahmen definiert, Owner Qualitätsrunde) und EG-LAW-22 MUST. EG-LAW-22 review (Rechtsurteil, nicht
maschinenprüfbar), alle übrigen pipeline (stärkste machbare Form).

### Offene Fragen (Owner-Entscheidung ausstehend)

- **Qualitätsschleifen:** Owner kündigt mehrere Qualitäts-Pässe vor dem Endspurt an.
