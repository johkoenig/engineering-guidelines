<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Engineering Guidelines V2 — Rules: code (discussion draft)

> STATUS: Discussion draft (German), committed as working state. Stand: 18 Regeln in 6 Gruppen — Struktur (10–19), Fundamentals (20–29), API (30–39), Fehler
> (40–49), Test (50–59), Doc (60–69). 01–09 bleibt leer (Owner). Frisch nummeriert, thematisch geordnet. Bodies auf Englisch gemäß Repo-Konvention.
> Lücken-/Überlappungsanalyse in eigener Sektion.

## Gruppenübersicht

| Gruppe | Nummern | Regeln |
|---|---|---|
| Struktur | 10–19 | 10 Layering · 11 Layout · 12 Naming · 13 Reuse |
| Fundamentals | 20–29 | 20 Strict typing · 21 Side-effect-frei · 22 Determinismus · 23 Logging · 24 Immutability |
| API | 30–39 | 30 Input sides · 31 Return values |
| Fehler | 40–49 | 40 Exceptions never swallowed |
| Test | 50–59 | 50 Testscope · 51 Coverage · 52 Assertions · 53 Fehlerklassifikation · 54 Evidenz |
| Doc | 60–69 | 60 Code fully documented |

## Warum je Regel

| Regel | Warum |
|---|---|
| EG-COD-10 Layering | Klare Ebenen machen Verantwortlichkeiten explizit und einzeln testbar |
| EG-COD-11 Layout | Standard-Layouts verstehen Tools und Menschen ohne Konventions-Overhead |
| EG-COD-12 Naming | Deskriptive, konsistente Namen ersetzen zusätzliche Dokumentation |
| EG-COD-13 Reuse | Wiederverwendeter Code ist bereits getestet und verstanden; neuer Code bringt Risiko |
| EG-COD-20 Strict typing | Möglichst viele Fehler bereits in der IDE oder zur Compile-Zeit statt zur Laufzeit auffallen lassen |
| EG-COD-21 Side-effect-frei | Determinismus-Achse, unteres Ende: beginnend bei der einzelnen Rechnung — reine Einheiten liefern bei gleichem Input immer dasselbe Output und sind ohne Infrastruktur testbar; Testbarkeit folgt automatisch |
| EG-COD-22 Determinismus | Determinismus-Achse, oberes Ende: gleiche Inputs erzeugen gleiche Outputs — bis hin zum kompletten Build reproduzierbar (Fortsetzung von EG-COD-21) |
| EG-COD-23 Logging | Läufe sind nachvollziehbar und reproduzierbar; ohne Logs sind Fehler im Betrieb nicht diagnostizierbar |
| EG-COD-24 Immutability | Unveränderliche Daten machen Verhalten vorhersagbar und nebenläufig sicher; versteckte Zustandsänderungen entfallen |
| EG-COD-30 Input sides | Breite Input-Typen entkoppeln Aufrufer von konkreten Implementierungen |
| EG-COD-31 Return values | Definierte Rückgabetypen machen APIs vorhersagbar und maschinell prüfbar |
| EG-COD-40 Exceptions | Geschluckte Exceptions verbergen Fehler und verfälschen Diagnosen |
| EG-COD-50 Testscope | Ebenenbezogene Tests bleiben schnell und lokalisieren Fehler in der verursachenden Ebene |
| EG-COD-51 Coverage | Ungedeckter Code ist ungetesteter Code; der Floor sichert Mindest-Testdichte — erworben durch fokussierte Tests, nicht durch Wiederholung |
| EG-COD-52 Assertions | Ein Test ohne definierte Erwartung beweist nichts; jeder Test prüft fokussiert eine Sache |
| EG-COD-53 Fehlerklassifikation | Am falschen Layer zu fixen verschwendet Aufwand und verbirgt echte Defekte |
| EG-COD-54 Evidenz | Entscheidungen brauchen vertrauenswürdige Evidenz; gefakte oder fehlende Evidenz täuscht |
| EG-COD-60 Dokumentation | Jede Ebene ist verständlich, ohne die Implementierung lesen zu müssen |

*Die Warum-Sätze werden bei der Erstellung der Regel-Dateien als erster Satz in den Body integriert (auf Englisch), damit jede Regel ihren Grund selbst trägt.*

## EG-COD-10 — Code is organized in clear layers

```yaml
---
id: EG-COD-10
title: Code is organized in clear layers
subject: code
enforcement: pipeline
binding: MUST
---
```

Code is organized in clear layers: a base layer (for example calculation functions) and layers above it that each aggregate the layers below. The layer
structure is enforced by architecture tests (for example ArchUnit) in CI.

## EG-COD-11 — Projects follow the standard layout of their framework or language

```yaml
---
id: EG-COD-11
title: Projects follow the standard layout of their framework or language
subject: code
enforcement: pipeline
binding: MUST
---
```

The project layout follows the standard structure of the framework or programming language in use. A structure check in CI verifies the layout.

## EG-COD-12 — Names are descriptive and consistent

```yaml
---
id: EG-COD-12
title: Names are descriptive and consistent
subject: code
enforcement: review
binding: SHOULD
---
```

Names are descriptive and used consistently across the whole software. Established domain abbreviations may be used (for example v for velocity); otherwise
variables, methods, and classes carry descriptive names.

## EG-COD-13 — Existing code is reused whenever possible

```yaml
---
id: EG-COD-13
title: Existing code is reused whenever possible
subject: code
enforcement: review
binding: SHOULD
---
```

Before writing new code, existing code is reused whenever possible, in this priority order: first existing internal code, then existing code of the underlying
framework or library, then existing code in the base libraries of the programming language.

## EG-COD-20 — Strict typing is enforced

```yaml
---
id: EG-COD-20
title: Strict typing is enforced
subject: code
enforcement: pipeline
binding: MUST
---
```

All code is strictly typed, as strict as the language and tooling allow: no weak typing, no untyped signatures. Packages ship their type information (for
example py.typed for Python). Static checks run with the strictest available settings in the IDE and in CI (for example mypy --strict for Python, the
corresponding strict tooling for Java); violations are blocking.

## EG-COD-21 — The core is free of side effects

```yaml
---
id: EG-COD-21
title: The core is free of side effects
subject: code
enforcement: review
binding: SHOULD
---
```

Business logic is pure: the same input produces the same output, without I/O, network, clock, or hidden state. Side effects are pushed to the boundaries
(adapters, entry points); the core depends on nothing outside itself.

## EG-COD-22 — Builds are deterministic

```yaml
---
id: EG-COD-22
title: Builds are deterministic
subject: code
enforcement: pipeline
binding: MUST
---
```

Builds are deterministic: the same inputs produce the same outputs. Everything executed during the build is hard-pinned — tool, runtime, and build dependency
versions in the project manifest (for example the POM or pyproject.toml), lockfiles, and CI images; workflow actions are pinned per EG-SEC-21. Libraries declare
version ranges for what they ship, so consumers can resolve them. A check in CI verifies the pinning.

## EG-COD-23 — Runs are traceable

```yaml
---
id: EG-COD-23
title: Runs are traceable
subject: code
enforcement: review
binding: MUST
---
```

Applications log their runs so that behavior is traceable and reproducible, using the standard logging framework of the language. Full stack traces appear only
in access-controlled operational logs where diagnostics require them; issues, pull requests, and shared reports use structured field selection and synthetic
data.

## EG-COD-24 — Data is immutable by default

```yaml
---
id: EG-COD-24
title: Data is immutable by default
subject: code
enforcement: review
binding: SHOULD
---
```

Data structures are immutable by default; state changes happen only through explicit, controlled mechanisms. Immutable data makes behavior predictable and
avoids hidden state changes.

*Neu aus Lücken-Analyse G2 (Owner: „immutability noch rein“). Ergänzt EG-COD-21 um die Datenseite: 21 regelt fehlende Side Effects, 24 unveränderliche Daten.*

## EG-COD-30 — Input sides accept broad types

```yaml
---
id: EG-COD-30
title: Input sides accept broad types
subject: code
enforcement: review
binding: SHOULD
---
```

Be tolerant in what you accept: input sides — parameters, constructor arguments, configuration — tend toward broad classes or interfaces rather than concrete
implementations, so callers stay decoupled from specific implementations.

## EG-COD-31 — Return values use distinct types

```yaml
---
id: EG-COD-31
title: Return values use distinct types
subject: code
enforcement: pipeline
binding: MUST
---
```

Be strict in what you return: output sides use distinct, defined types rather than generic ones — generic types (for example Java's Object) are never return
values. An exception is a return value and must be a distinct, specific exception class.

## EG-COD-40 — Exceptions are never swallowed

```yaml
---
id: EG-COD-40
title: Exceptions are never swallowed
subject: code
enforcement: pipeline
binding: MUST
---
```

Exceptions are never swallowed: empty catch blocks are forbidden, and broad catches must not hide unexpected programming errors. Catch narrowly at the relevant
trust boundary.

*Diagnostics-Aspekt (Stack Traces, Field Selection) ist nach EG-COD-23 (Logging) gewandert — dort eindeutig verortet.*

## EG-COD-50 — Tests are scoped to their own unit's responsibility

```yaml
---
id: EG-COD-50
title: Tests are scoped to their own unit's responsibility
subject: code
enforcement: review
binding: MUST
---
```

Every layer has tests. Each test is scoped to the responsibility of the unit it tests: a function's tests verify that function's own correctness; an aggregating
layer's tests verify only that the run flows through as intended. The topmost layer — a main or entry point representing the full functionality — is covered by
a large integration test. Tests never re-check correctness that belongs to another unit or layer — tests are restricted to what happens in the code of their own
unit.

## EG-COD-51 — Code coverage is at least 80 percent

```yaml
---
id: EG-COD-51
title: Code coverage is at least 80 percent
subject: code
enforcement: pipeline
binding: MUST
---
```

CI enforces a minimum code coverage of 80 percent; below that the pipeline fails. Coverage gains come from focused tests, not from repeated testing of the same
behavior.

## EG-COD-52 — Every test asserts a defined expectation

```yaml
---
id: EG-COD-52
title: Every test asserts a defined expectation
subject: code
enforcement: review
binding: MUST
---
```

Each test focuses on one behavior and asserts it concretely: expected results, statuses, and content — rather than merely executing code and checking for the
absence of obvious errors (for example only asserting that a result is not NaN). A test without a defined expectation is not a test.

## EG-COD-53 — Failures are classified before fixes

```yaml
---
id: EG-COD-53
title: Failures are classified before fixes
subject: code
enforcement: review
binding: MUST
---
```

Before changing product code, tests, or the verification method, the failure is classified — product defect, test defect, harness defect, or pre-existing or
environmental. Tests are never weakened merely to make a run green.

## EG-COD-54 — Evidence is reported honestly

```yaml
---
id: EG-COD-54
title: Evidence is reported honestly
subject: code
enforcement: review
binding: MUST
---
```

Checks that did not run are reported as not run, with the affected check and the reason. A skipped test is acceptable, a silently faked test is not. Successful
unrelated checks never replace missing evidence.

## EG-COD-60 — Code is fully documented at every level

> **Owner-Notiz (Gretchenfrage Code-Doku):** Bleibt im Subject **code**. Begründung: Die docs-Definition des Owners ist datei-basiert („Dateien, die man
> weglassen könnte“); ein Doc-Block ist Inhalt einer Code-Datei, keine eigene Datei. Die Regel reguliert das Schreiben von Code und hängt am Code-Werkzeug
> (Docstring-Linter in der Code-Pipeline). Inhalts-basierte Lesart (→ docs) wurde verworfen, um die code/docs-Grenze nicht zu verwischen.

```yaml
---
id: EG-COD-60
title: Code is fully documented at every level
subject: code
enforcement: pipeline
binding: MUST
---
```

Every package, class, method, and field carries a documentation block, and the block is complete: methods document all input parameters, the return value, and
every exception that can be thrown. The documentation describes what the code itself does — behavior, signatures, constraints — in the idiomatic form of the
language (Javadoc, docstrings), with information useful to a developer, not filler. Author or AI attribution never appears in documentation blocks (EG-SEC-12,
EG-LAW-11). TODOs are not allowed in code.

*Englisch-Satz entfernt (Owner, Doppelung): Die Sprachregel liegt jetzt genau einmal in EG-DOC-11 (docs) — SSOT auch für Sprachregeln.*

## Lücken und Überlappungen

### Überlappungen (dokumentiert, mit Abgrenzung)

- **EG-COD-31 ↔ EG-COD-40 (Exceptions):** 31 regelt, *was* geworfen/zurückgegeben wird (definierte Exception-Klassen); 40 regelt *das Verhalten beim Fangen*
  (nie schlucken, eng cachen). Bewusste Trennung.
- **EG-COD-40 ↔ EG-COD-23 (Diagnostics):** Stack Traces und Field Selection wanderten von der Exceptions-Regel in die Logging-Regel — ab jetzt eindeutig bei
  EG-COD-23 verortet. Durch den Umzug aufgelöst.
- **EG-COD-50 ↔ EG-COD-52 (Tests):** 50 zieht die Scope-Grenze (wessen Verantwortung), 52 die Assertionsqualität innerhalb des Scopes (definierte Erwartung,
  eine Sache).
- **EG-COD-50 ↔ EG-COD-51 (Anti-Redundanz):** absichtlich in beiden sichtbar — 50 verbietet Doppelprüfung fremder Verantwortlichkeiten, 51 die
  Anti-Gaming-Klausel am Floor.
- **EG-COD-20 ↔ EG-COD-31:** 31 ist die API-seitige Spezialisierung von 20 — bewusst eigenständig sichtbar (Owner wollte Return Types explizit).
- **EG-COD-21 ↔ EG-COD-30:** Purheit (keine Side Effects im Kern) vs. Abstraktion (breite Input-Typen) — verschiedene Ansprüche, keine Redundanz.
- **EG-COD-21 ↔ EG-COD-24:** komplementär statt redundant — 21 regelt fehlende Side Effects, 24 unveränderliche Daten (die Datenseite).

### Lücken

- **G1 Logging:** **aufgelöst** → EG-COD-23 (Owner: „logging noch rein“, Subject code nach Verhaltens kriterium).
- **G2 Immutability:** **aufgelöst** → EG-COD-24 (Owner: „immutability noch rein“).
- **Sonst:** Die Owner-Vision ist vollständig abgedeckt.
