# V2 — Regelentwürfe: Subject code

> STATUS: Discussion draft (German), untracked, NOT for commit.
> Stand: 18 Regeln in 6 Gruppen — Struktur (10–19), Fundamentals (20–29),
> API (30–39), Fehler (40–49), Test (50–59), Doc (60–69). 01–09 bleibt leer
> (Owner). Thematisch geordnet ohne Rücksicht auf V1-Historie (Clean Break);
> V1-IDs retire mit V1. Bodies auf Englisch gemäß Repo-Konvention.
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

## Nummerierung und Herkunft

| Neue ID | Titel | Bisherige ID | V1-Herkunft |
|---|---|---|---|
| EG-COD-10 | Code is organized in clear layers | EG-COD-11 | V1 EG-STR-05 (ArchUnit) + V1 EG-TST-03 |
| EG-COD-11 | Projects follow the standard layout | EG-COD-12 | V1 EG-STR-01 + EG-STR-04 |
| EG-COD-12 | Names are descriptive and consistent | EG-COD-13 | V1 EG-COD-10 |
| EG-COD-13 | Existing code is reused whenever possible | EG-COD-14 | V1 EG-COD-04 |
| EG-COD-20 | Strict typing is enforced | EG-COD-21 | V1 EG-COD-07 + V1 EG-STR-03 (py.typed) |
| EG-COD-21 | The core is free of side effects | EG-COD-22 | löst V1 EG-COD-11 auf |
| EG-COD-22 | Builds are deterministic | EG-COD-23 | V1 EG-RPD-01…05 + EG-STR-02 + EG-STR-04 |
| EG-COD-23 | Runs are traceable | EG-COD-24 | V1 EG-RPD-06 + Diagnostics aus V1 EG-COD-08 |
| EG-COD-24 | Data is immutable by default | EG-COD-25 | aus Lücken-Analyse G2 |
| EG-COD-30 | Input sides accept broad types | EG-COD-31 | neu |
| EG-COD-31 | Return values use distinct types | EG-COD-32 | Aspekt aus V1 EG-COD-08 |
| EG-COD-40 | Exceptions are never swallowed | EG-COD-41 | V1 EG-COD-08 (Rest, ohne Diagnostics) |
| EG-COD-50 | Tests are scoped to their own unit's responsibility | EG-COD-51 | V1 EG-TST-04 + 03 + 02 |
| EG-COD-51 | Code coverage is at least 80 percent | EG-COD-52 | V1 EG-TST-05 |
| EG-COD-52 | Every test asserts a defined expectation | EG-COD-53 | V1 EG-TST-08 |
| EG-COD-53 | Failures are classified before fixes | EG-COD-54 | V1 EG-TST-09 |
| EG-COD-54 | Evidence is reported honestly | EG-COD-55 | V1 EG-TST-10 + TST-01-Rest |
| EG-COD-60 | Code is fully documented at every level | EG-COD-61 | V1 EG-COD-06 + 01 + 03 + STR-05 |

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

*Die Warum-Sätze werden bei der Erstellung der Regel-Dateien als erster Satz in
den Body integriert (auf Englisch), damit jede Regel ihren Grund selbst trägt.*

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

Code is organized in clear layers: a base layer (for example calculation
functions) and layers above it that each aggregate the layers below. The layer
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

The project layout follows the standard structure of the framework or
programming language in use. A structure check in CI verifies the layout.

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

Names are descriptive and used consistently across the whole software.
Established domain abbreviations may be used (for example v for velocity);
otherwise variables, methods, and classes carry descriptive names.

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

Before writing new code, existing code is reused whenever possible, in this
priority order: first existing internal code, then existing code of the
underlying framework or library, then existing code in the base libraries of
the programming language.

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

All code is strictly typed, as strict as the language and tooling allow: no weak
typing, no untyped signatures. Packages ship their type information (for example
py.typed for Python). Static checks run with the strictest available settings in
the IDE and in CI (for example mypy --strict for Python, the corresponding strict
tooling for Java); violations are blocking.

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

Business logic is pure: the same input produces the same output, without I/O,
network, clock, or hidden state. Side effects are pushed to the boundaries
(adapters, entry points); the core depends on nothing outside itself.

*Owner-Beschluss: Ziel ist Nebenwirkungsfreiheit als Grenzprinzip (Kern rein,
Side Effects an den Rändern) — Testbarkeit und Ausführungsisolation folgen
automatisch; V1 EG-COD-11 damit aufgelöst, kein Zusatzsatz in EG-COD-50 nötig.*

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

Builds are deterministic: the same inputs produce the same outputs. Everything
executed during the build is hard-pinned — tool, runtime, and build dependency
versions in the project manifest (for example the POM or pyproject.toml),
lockfiles, and CI images; workflow actions are pinned per EG-SEC-21.
Libraries declare version ranges for what they ship,
so consumers can resolve them. A check in CI verifies the pinning.

*Owner-Beschluss: Titel = übergeordnetes Ziel (Determinismus), Body = Mechanismus
(Pinning als Best Practice). Der Widerspruch zu V1 EG-RPD-07 ist durch die Trennung
„pinnen, was man ausführt“ vs. „Bereiche deklarieren, was man ausliefert“ aufgelöst —
V1 trennte selbst schon Dependency-Pinning (RPD-02) von Runtime-Ranges (RPD-07).*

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

Applications log their runs so that behavior is traceable and reproducible,
using the standard logging framework of the language. Full stack traces appear
only in access-controlled operational logs where diagnostics require them;
issues, pull requests, and shared reports use structured field selection and
synthetic data.

*Neu aus Lücken-Analyse G1 (Owner: „logging noch rein“). Schluckt V1 EG-RPD-06
sowie den Diagnostics-Aspekt aus V1 EG-COD-08 — Stack Traces und Field Selection
sind ab jetzt hier eindeutig verortet, nicht mehr in der Exceptions-Regel.*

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

Data structures are immutable by default; state changes happen only through
explicit, controlled mechanisms. Immutable data makes behavior predictable and
avoids hidden state changes.

*Neu aus Lücken-Analyse G2 (Owner: „immutability noch rein“). Ergänzt EG-COD-21
um die Datenseite: 21 regelt fehlende Side Effects, 24 unveränderliche Daten.*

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

Be tolerant in what you accept: input sides — parameters, constructor arguments,
configuration — tend toward broad classes or interfaces rather than concrete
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

Be strict in what you return: output sides use distinct, defined types rather
than generic ones — generic types (for example Java's Object) are never return
values. An exception is a return value and must be a distinct, specific
exception class.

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

Exceptions are never swallowed: empty catch blocks are forbidden, and broad
catches must not hide unexpected programming errors. Catch narrowly at the
relevant trust boundary.

*Diagnostics-Aspekt (Stack Traces, Field Selection) ist nach EG-COD-23
(Logging) gewandert — dort eindeutig verortet.*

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

Every layer has tests. Each test is scoped to the responsibility of the unit it
tests: a function's tests verify that function's own correctness; an aggregating
layer's tests verify only that the run flows through as intended. The topmost
layer — a main or entry point representing the full functionality — is covered by
a large integration test. Tests never re-check correctness that belongs to
another unit or layer — tests are restricted to what happens in the code of
their own unit.

*Entwurf aus Test-Diskussion (Owner). V1 EG-TST-02 wurde hier integriert:
Top-Layer = Main/Einstiegspunkt mit großem Integrationstest. Die V1-Spezifizitäten
(Live-Roundtrip gegen die deployed Revision, Byte-Identität per Checksumme,
Negativfälle) entfallen beim Merge, sofern der Owner sie nicht ausdrücklich
in den Body aufnimmt. Die Klärung „einzelne Funktion“ (a/b) ist durch den
Main-Gedanken des Owners implizit als (b) einheitsbezogen beantwortet.*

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

CI enforces a minimum code coverage of 80 percent; below that the pipeline fails.
Coverage gains come from focused tests, not from repeated testing of the same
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

Each test focuses on one behavior and asserts it concretely: expected results,
statuses, and content — rather than merely executing code and checking for the
absence of obvious errors (for example only asserting that a result is not NaN).
A test without a defined expectation is not a test.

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

Before changing product code, tests, or the verification method, the failure is
classified — product defect, test defect, harness defect, or pre-existing or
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

Checks that did not run are reported as not run, with the affected check and the
reason. A skipped test is acceptable, a silently faked test is not. Successful
unrelated checks never replace missing evidence.

## EG-COD-60 — Code is fully documented at every level

> **Owner-Notiz (Gretchenfrage Code-Doku):** Bleibt im Subject **code**. Begründung:
> Die docs-Definition des Owners ist datei-basiert („Dateien, die man weglassen
> könnte“); ein Doc-Block ist Inhalt einer Code-Datei, keine eigene Datei. Die Regel
> reguliert das Schreiben von Code und hängt am Code-Werkzeug (Docstring-Linter in
> der Code-Pipeline). Inhalts-basierte Lesart (→ docs) wurde verworfen, um die
> code/docs-Grenze nicht zu verwischen.

```yaml
---
id: EG-COD-60
title: Code is fully documented at every level
subject: code
enforcement: pipeline
binding: MUST
---
```

Every package, class, method, and field carries a documentation block, and the
block is complete: methods document all input parameters, the return value, and
every exception that can be thrown. The documentation describes what the code
itself does — behavior, signatures, constraints — in the idiomatic form of the
language (Javadoc, docstrings), with information useful to a developer, not
filler. Author or AI attribution never appears in documentation blocks
(EG-SEC-12, EG-LAW-11). TODOs are not allowed in code.

*Englisch-Satz entfernt (Owner, Doppelung): Die Sprachregel liegt jetzt genau
einmal in EG-DOC-11 (docs) — SSOT auch für Sprachregeln.*

## Bindung und Stufe (wie hart, in welcher Stufe)

Präferenzordnung der Stufen: prevention > pipeline > review — je Regel die stärkste
machbare Stufe. Bindung: MUST = blockiert, SHOULD = meldet.

| Regel | Binding | Stufe | Begründung |
|---|---|---|---|
| EG-COD-10 Layering | MUST | pipeline | Schichtstruktur per ArchUnit in CI erzwingbar (V1 EG-STR-05) |
| EG-COD-11 Layout | MUST | pipeline | Struktur-Check in CI (V1 EG-STR-01) |
| EG-COD-12 Naming | SHOULD | review | Deskriptivität ist semantisches Urteil; Konsistenz teilweise lint-bar |
| EG-COD-13 Reuse | SHOULD | review | Design-Urteil („whenever possible“), nicht maschinell prüfbar |
| EG-COD-20 Strict typing | MUST | pipeline | maschinenprüfbar in IDE und CI (mypy --strict o. ä.), blockierend |
| EG-COD-21 Side-effect-frei | SHOULD | review | Purheit ist Design-Urteil; pipeline-unterstützbar per Architecture-Tests (Core ohne Infra-Imports) |
| EG-COD-22 Determinismus | MUST | pipeline | Ziel deterministischer Builds; Pinning als Mechanismus, Check in CI |
| EG-COD-23 Logging | MUST | review | Vorhandensein teils statisch prüfbar (Logging-Framework-Import); Angemessenheit ist Review-Urteil |
| EG-COD-24 Immutability | SHOULD | review | Design-Tendenz („by default“), semantisches Urteil |
| EG-COD-30 Input sides | SHOULD | review | Design-Urteil („tend toward“), nicht maschinell beweisbar; review ist die stärkste machbare Stufe; SHOULD, weil Tendenz, kein Absolut |
| EG-COD-31 Return values | MUST | pipeline | statisch prüfbar (kein generischer Return), blockierend |
| EG-COD-40 Exceptions | MUST | pipeline | leere Catches lint-bar; Diagnostics jetzt bei EG-COD-23 |
| EG-COD-50 Testscope | MUST | review | Test-Scope (was Assertions prüfen) ist Review-Urteil |
| EG-COD-51 Coverage | MUST | pipeline | Coverage-Gate in CI, blockierend; Zugewinn nur durch fokussierte Tests, nicht Wiederholung |
| EG-COD-52 Assertions | MUST | review | Ob eine Erwartung definiert und konkret ist, ist Review-Urteil; ein Test = eine Sache |
| EG-COD-53 Fehlerklassifikation | MUST | review | Prozess-Disziplin, Review prüft das Vorgehen |
| EG-COD-54 Evidenz | MUST | review | Integritätsprinzip; die Meldung selbst ist Review-Sache |
| EG-COD-60 Dokumentation | MUST | pipeline | Vollständigkeit lint-bar (Parameter/Exceptions dokumentiert); semantische Qualität bleibt Review-Aspekt |

## Was diese Regeln schlucken

- **EG-COD-10 (Layering)** schluckt den Layering-Aspekt aus V1 EG-STR-05 (ArchUnit) und die Struktur-Idee aus V1 EG-TST-03.
- **EG-COD-11 (Layout)** schluckt V1 EG-STR-01 und den Layout-Aspekt aus EG-STR-04, verallgemeinert ohne Sprachspezifika.
- **EG-COD-12 (Naming)** schluckt V1 EG-COD-10, erweitert um Deskriptivität und die Abkürzungs-Ausnahme.
- **EG-COD-13 (Reuse)** schluckt V1 EG-COD-04, erweitert um die Prioritätenordnung intern → Framework/Bibliothek → Sprach-Basisbibliotheken.
- **EG-COD-20 (Strict typing)** schluckt V1 EG-COD-07 komplett und V1 EG-STR-03 (py.typed/Typinformation).
- **EG-COD-21 (Side-effect-frei)** löst V1 EG-COD-11 auf (Loose Coupling / statisch testbarer Code): Testbarkeit und Ausführungsisolation folgen aus der Purheit automatisch.
- **EG-COD-22 (Determinismus)** schluckt V1 EG-RPD-01…05 (Lockfiles, Dependency-Pinning, Actions-SHAs, Docker-Images, Sprachversionen), V1 EG-STR-02 und den Wrapper-Aspekt aus EG-STR-04 sowie den Declare-Ranges-Aspekt aus V1 EG-RPD-07; der Widerspruch ist durch die Trennung „ausführen pinnen / ausliefern als Bereiche“ aufgelöst.
- **EG-COD-23 (Logging)** schluckt V1 EG-RPD-06 und den Diagnostics-Aspekt aus V1 EG-COD-08 (Stack Traces, Field Selection).
- **EG-COD-24 (Immutability)** ist neu (aus Lücken-Analyse G2); ergänzt EG-COD-21 um die Datenseite.
- **EG-COD-30 (Input sides)** ist neu — keine V1-Quellregel.
- **EG-COD-31 (Return values)** schluckt den Definierte-Exceptions-Aspekt aus V1 EG-COD-08.
- **EG-COD-40 (Exceptions)** schluckt den Rest von V1 EG-COD-08 (Schluck-Verbot, leere Catches, Catch-Verhalten) — ohne Diagnostics, das zu EG-COD-23 wanderte.
- **EG-COD-50 (Testscope)** schluckt V1 EG-TST-04, den Präsenz-Aspekt aus V1 EG-TST-03 und V1 EG-TST-02 (Top-Layer-Integrationstest; V1-Spezifizitäten entfallen beim Merge).
- **EG-COD-51 (Coverage)** schluckt V1 EG-TST-05 (80-%-Floor als Pipeline-Gate, mit Anti-Gaming-Klausel).
- **EG-COD-52 (Assertions)** schluckt V1 EG-TST-08, verschlankt auf den Kern „definierte Erwartung statt leerer Prüfung“.
- **EG-COD-53 (Fehlerklassifikation)** schluckt V1 EG-TST-09, verschlankt (Kategorien inline; Kern: Tests nie schwächen, um grün zu werden).
- **EG-COD-54 (Evidenz)** schluckt V1 EG-TST-10 und den TST-01-Rest (stilles Faken unzulässig) — gemeinsamer Integritätskern.
- **EG-COD-60 (Dokumentation)** schluckt V1 EG-COD-06, EG-COD-01 (Code-Beschreibung; Autor-Aspekt entfällt zugunsten SPDX/Commit), EG-COD-03 (vereinfacht zu „keine TODOs“) und package-info.java aus V1 EG-STR-05 (Package-Ebene aufgenommen). V1 EG-COD-02 war bereits entfernt.
- **V1 EG-STR-05 ist verteilt:** Checkstyle/SpotBugs → EG-COD-20, ArchUnit → EG-COD-10, package-info.java → EG-COD-60.

## Lücken und Überlappungen

### Überlappungen (dokumentiert, mit Abgrenzung)

- **EG-COD-31 ↔ EG-COD-40 (Exceptions):** 31 regelt, *was* geworfen/zurückgegeben wird
  (definierte Exception-Klassen); 40 regelt *das Verhalten beim Fangen* (nie schlucken,
  eng cachen). Bewusste Trennung.
- **EG-COD-40 ↔ EG-COD-23 (Diagnostics):** Stack Traces und Field Selection wanderten
  von der Exceptions-Regel in die Logging-Regel — ab jetzt eindeutig bei EG-COD-23
  verortet. Durch den Umzug aufgelöst.
- **EG-COD-50 ↔ EG-COD-52 (Tests):** 50 zieht die Scope-Grenze (wessen Verantwortung),
  52 die Assertionsqualität innerhalb des Scopes (definierte Erwartung, eine Sache).
- **EG-COD-50 ↔ EG-COD-51 (Anti-Redundanz):** absichtlich in beiden sichtbar — 50
  verbietet Doppelprüfung fremder Verantwortlichkeiten, 51 die Anti-Gaming-Klausel
  am Floor.
- **EG-COD-20 ↔ EG-COD-31:** 31 ist die API-seitige Spezialisierung von 20 — bewusst
  eigenständig sichtbar (Owner wollte Return Types explizit).
- **EG-COD-21 ↔ EG-COD-30:** Purheit (keine Side Effects im Kern) vs. Abstraktion
  (breite Input-Typen) — verschiedene Ansprüche, keine Redundanz.
- **EG-COD-21 ↔ EG-COD-24:** komplementär statt redundant — 21 regelt fehlende Side
  Effects, 24 unveränderliche Daten (die Datenseite).

### Lücken

- **G1 Logging:** **aufgelöst** → EG-COD-23 (Owner: „logging noch rein“, Subject code
  nach Verhaltens kriterium).
- **G2 Immutability:** **aufgelöst** → EG-COD-24 (Owner: „immutability noch rein“).
- **G3 — V1 EG-RPD-08** (Environment-/Secret-Bindings): **aufgelöst** → Subject **sec**
  (Owner-Entscheid), in `V2-REGELN-SEC.md` notiert.
- **Sonst:** Die Owner-Vision ist vollständig abgedeckt.

## Noch offene V1-Regeln im Subject code

- **EG-COD-05** Branch-/Commit-Disziplin — fachlich Subject **dev** (Workflow), nicht code; in `V2-REGELN-DEV.md` notiert

*EG-COD-11 ist durch EG-COD-21 aufgelöst (Testbarkeit folgt aus Nebenwirkungsfreiheit automatisch) und damit erledigt. V1 EG-RPD-08 ist durch die Owner-Entscheidung „sec“ verortet.*

## Abdeckung V1 coding.md — alle 11 IDs haben ein Schicksal

| V1-ID | Schicksal |
|---|---|
| EG-COD-01 | geschluckt von EG-COD-60 (Dokumentation); Autor-Aspekt entfällt zugunsten SPDX/Commit |
| EG-COD-02 | in V1 bereits entfernt — bleibt draußen |
| EG-COD-03 | geschluckt von EG-COD-60 (vereinfacht: keine TODOs, Sonderregel entfällt) |
| EG-COD-04 | → EG-COD-13 (Reuse, erweitert um Prioritätenordnung) |
| EG-COD-05 | → Subject **dev** (Workflow); in `V2-REGELN-DEV.md` als offen notiert |
| EG-COD-06 | → EG-COD-60 (Dokumentation) |
| EG-COD-07 | → EG-COD-20 (Strict typing) |
| EG-COD-08 | aufgeteilt: definierte Exceptions → EG-COD-31; Schluck-Verbot/Catch → EG-COD-40; Diagnostics → EG-COD-23 |
| EG-COD-09 | **gestrichen** (Owner-Entscheid) |
| EG-COD-10 | → EG-COD-12 (Naming, erweitert um Deskriptivität + Abkürzungs-Ausnahme) |
| EG-COD-11 | **aufgelöst durch EG-COD-21** (The core is free of side effects) — Testbarkeit folgt automatisch |

## Migrationsstand V1 testing.md (→ Subject code)

| V1-ID | Status |
|---|---|
| EG-TST-01 | **gestrichen** (Owner); der Evidenz-Integritäts-Rest ist in EG-COD-54 aufgefangen |
| EG-TST-02 | → in EG-COD-50 integriert (Top-Layer-Integrationstest) |
| EG-TST-03 | aufgeteilt: Struktur-Idee → EG-COD-10, Test-Präsenz → EG-COD-50 |
| EG-TST-04 | → EG-COD-50 |
| EG-TST-05 | → EG-COD-51 (Coverage-Regel, 80 %) |
| EG-TST-06 | **gestrichen** (Owner: Frameworks ergeben sich automatisch) |
| EG-TST-07 | **gestrichen** (Owner: führt zu Übertestung) |
| EG-TST-08 | → EG-COD-52 (verschlankt: definierte Erwartung statt leerer Prüfung) |
| EG-TST-09 | → EG-COD-53 (verschlankt: Kategorien inline, Tabelle entfällt) |
| EG-TST-10 | → EG-COD-54 (gemergt mit TST-01-Rest zu „Evidence is reported honestly“) |

## Migrationsstand V1 project-structure.md (→ Subject code, außer AI Guidance)

| V1-ID | Status |
|---|---|
| EG-STR-01 | → EG-COD-11 (Layout, verallgemeinert) |
| EG-STR-02 | → EG-COD-22 (Pinning); uv/ruff-Toolwahl entfällt als Sprachspezifikum |
| EG-STR-03 | → in EG-COD-20 integriert (Packages shippen Typinformation, py.typed) |
| EG-STR-04 | Layout → EG-COD-11; Maven-Wrapper (gepinnte Maven-Version) → EG-COD-22 |
| EG-STR-05 | verteilt: Checkstyle/SpotBugs → EG-COD-20; ArchUnit → EG-COD-10; package-info.java → EG-COD-60 (Package-Ebene ergänzt) |
| EG-STR-06 | → Subject **dev** (AI Guidance, Owner) — in `V2-REGELN-DEV.md` notiert |
| EG-STR-07 | → Subject **dev** (AI Guidance, Owner) — in `V2-REGELN-DEV.md` notiert |

## Migrationsstand V1 reproducibility.md

| V1-ID | Status |
|---|---|
| EG-RPD-01 | → EG-COD-22 (Lockfiles committed, CI prüft Sync) |
| EG-RPD-02 | → EG-COD-22 (Dependency-Pinning; V1 trennte selbst schon Dependency-Pinning von Runtime-Ranges) |
| EG-RPD-03 | → EG-COD-22 (Actions auf Commit-SHAs gepinnt = „ausführen pinnen“) |
| EG-RPD-04 | → EG-COD-22 (Docker-Base-Images gepinnt) |
| EG-RPD-05 | → EG-COD-22 (Sprachversionen gepinnt) |
| EG-RPD-06 | → EG-COD-23 (Logging, verallgemeinert ohne SLF4J/Logback-Spezifikum) |
| EG-RPD-07 | → EG-COD-22 (Declare-Ranges-Aspekt: „Libraries declare version ranges for what they ship“) |
| EG-RPD-08 | → Subject **sec** (Owner-Entscheid) — in `V2-REGELN-SEC.md` notiert |
