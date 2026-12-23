# Engineering Guidelines V2 — Konzeptpapier

> STATUS: Discussion draft (German), untracked, NOT for commit.
> A repo-ready version must be English, carry SPDX headers, and be mdformat/markdownlint-clean.
>
> Stand: Runde 7 — Migration auf **positive Selektion** umgestellt (Owner-Entscheidung):
> V2 startet leer, nur aktiv adoptierte Regeln werden übernommen. Alle zuvor beschlossenen
> Punkte (Runden 1–6) bleiben gültig. Runde 8: bewusster Breaking Change (keine alten
> Deep-Links), Übergang via separatem Branch; ID-Schema und Index-Aufbau im Clean
> Break neu zu definieren. Runde 9: ID-Schema beschlossen (ID folgt dem Subject),
> Indexe beschlossen (generierte Sichten ohne Regeltext-Duplikate). Runde 10:
> Subject-Katalog auf 5–6 Fächer verdichtet (Owner-Leitideen: code/docs als
> Verhaltenskriterium, sec = Abwehr von Schäden); zur Review. Runde 11: `law` als
> eigener Subject mit Präfix EG-LAW beschlossen; git+ci zusammengelegt (Coding-
> Workflow); Name/Präfix des Workflow-Subjects noch offen. Runde 12: Workflow-Subject
> heißt `dev` (EG-DEV) — Katalog damit final: 5 Subjects. Runde 13: offene Punkte
> aufgelöst (Abbruchkriterium, Adoptions-Reihenfolge, linter/pre-commit → pipeline ohne
> Git-Hooks); Regel-Kandidat „Benennung von Dateien" ins Backlog (§7) statt als Regel;
> ADR-Begründung als Owner-Notiz in §4 ergänzt.

## 1. Entscheidungen (bestätigt)

1. **Ablage:** eine Datei pro Regel unter `rules/EG-<ID>.md`. Stabile Adresse — der
   `apply-guidelines`-Skill wird künftig in Konsumenten-Repos tief auf Regeln verlinken;
   ab V2 müssen IDs daher stabil bleiben.
2. **Katalog nur mit checkbaren Regeln.** Enforcement in Präferenzordnung:
   `pipeline` | `review` (stärkste zuerst; bei der Wahl die stärkste
   machbare Form). `prevention` entfällt (Owner, Qualitätsrunde D) — strukturelle
   Unmöglichkeit wird als `pipeline` über Rulesets/Repo-Contract abgebildet.
   `linter`/`pre-commit` werden in `pipeline`
   subsumiert. `convention` entfällt. Owner-Shärfung (Docs-Runde): so strikt wie
   möglich — `pipeline` ist der Default, `review` nur wenn eine Maschinenprüfung
   nicht machbar ist. Regeldetails liegen SSOT-konform in gepinnten Configs
   (z. B. `markdownlint.yaml` für Markdown); für andere Subjects legt der
   Project-Owner den Regelsatz fest (Owner, Docs-Runde). Project-Owner ist, wer administrativ über das Repo
   entscheiden darf (Owner-Definition, Qualitätsrunde B1). Review-Verständnis
   (Owner, dev-Runde 3): Review ist menschlicher Gesamteindruck — Approval
   oder Kommentar; strukturierte Prüfungen laufen über Pipeline bzw. KI.
3. **Metadaten minimal:** 5 Frontmatter-Felder (`id`, `title`, `subject`, `enforcement`,
   `binding`) plus Body.
4. **Subject:** genau eines pro Regel, trägt das ID-Präfix. **ID folgt dem Subject**
   (Runde 9): bei der Adoption behält eine Regel ihre ID, wenn das Subject gleich
   bleibt; bei Subject-Wechsel bekommt sie eine neue ID im neuen Präfix. V1-Präfixe
   retire mit V1. Subject-Katalog: §4 (Runde 10/11) — 5 Fächer statt 13; `architecture`
   entfällt (EG-DOC-05 bleibt bei docs); `law` ist eigener Subject mit Präfix EG-LAW
   (Runde 11); git+ci+review+rpd bilden den Subject `dev` (EG-DEV, Runde 12).
5. **Binding:** nur `MUST` / `SHOULD` (MAY entfällt). `MUST` = absolut, Verstoss
   blockiert. `SHOULD` = die Regel gilt grundsätzlich, definierte Ausnahmen sind
   erlaubt (Owner, Qualitätsrunde: z. B. PRs ohne Issue bei Typo-Fixes, mutable
   Daten in Ausnahmefällen); ein Verstoss ohne greifende Ausnahme wird gemeldet.
   Default ist `MUST`. Matrix in §2. Berechtigungen wandern als Prosa aus dem Katalog.
6. **Meta-Wissen bleibt Prosa** außerhalb des Katalogs (rollout.md, nicht checkbare
   Regeln wie EG-REV-03).
7. **Migration = positive Selektion** (Runde 7): V2 startet leer; nur aktiv adoptierte
   Regeln werden übernommen. Default ist Nicht-Übernahme (§6). Katalog-Disziplin
   (Owner, dev-Runde 3): Guidelines bleiben knapp — lieber wenige Regeln, die
   eingehalten werden, als viele, die niemand beachtet; der Rückfluss von
   Kleinigkeiten aus Reviews vermüllt den Katalog (EG-REV-13 daher beerdigt).
8. **Lokaler Main:** hard reset auf origin/main erledigt; Commit be78eba verworfen.
9. **Bewusster Breaking Change** (Runde 8, Owner): Es existieren keine alten Deep-Links;
   V1→V2 darf brechen. Übergang via **separatem Branch**; V1 bleibt auf `main`
   verbindlich bis zum Merge.
10. **Indexe = generierte Sichten** (Runde 9): Sichten (pro Subject, pro Enforcement)
    werden aus `rules/` generiert und enthalten nur Links + Title — kein duplizierter
    Regeltext, `rules/` bleibt Single Source of Truth.
11. **Abbruchkriterium** (Runde 13): v2.0.0 ist abgeschlossen, wenn alle Regeln
    umgezogen sind und der Katalog steht — je Regel eine bewusste Adoptionsentscheidung.
12. **Adoptions-Reihenfolge** (Runde 13): Tabellenreihenfolge aus §4 — code → docs →
    sec → law → dev. Start bei den Subjects mit bereits existierendem Präfix (code,
    docs, sec); law und dev zuletzt. Details (Batch-Größe etc.) werden bei Beginn der
    Adoption festgelegt — bewusst deferred (Owner).
13. **linter/pre-commit → pipeline** (Runde 13 bestätigt): keine Git-Hooks, alles in
    die Pipeline.

## 2. Das minimale Regelformat

````markdown
---
id: EG-TST-05
title: Coverage floor of 80 percent
subject: testing
enforcement: pipeline
binding: MUST
---

CI enforces a minimum code coverage of 80 percent; below that the pipeline fails.
````

Der **Body** ist der normative Regeltext: er beschreibt, was gilt bzw. was geprüft wird.
Die Frontmatter-Felder klassifizieren ihn. Mehr gibt es nicht.

| Bestandteil | Bedeutung |
|---|---|
| `id` | `EG-<SUBJECT>-<NN>`, stabil, nie wiederverwendet |
| `title` | Kurztext für Übersichten |
| `subject` | genau einer aus dem Subject-Katalog (§4), steckt im ID-Präfix |
| `enforcement` | `pipeline` \| `review` (Präferenzordnung) — wie geprüft wird |
| `binding` | `MUST` \| `SHOULD` — wie hart die Konsequenz ist |
| Body | normativer Regeltext: was gilt / was geprüft wird |

### Binding-Semantik (beschlossen)

| Binding | pipeline | review |
|---|---|---|
| MUST | Check fails, Merge blockiert | Blocking Finding, Merge blockiert |
| SHOULD | Report/Warnung, Ausnahme prüfen | Non-blocking Finding, Ausnahme prüfen → ggf. Backlog-Issue |

`SHOULD` bedeutet (Owner, Qualitätsrunde): Die Regel gilt grundsätzlich,
definierte Ausnahmen sind erlaubt. Ein Verstoss ohne greifende Ausnahme wird
gemeldet. `prevention` entfällt als Enforcement-Wert (Owner, Qualitätsrunde D).

## 3. Referenz: Prüfbarkeit der 31 V1-Konventionen (Adoptionshilfe)

Diese Analyse ist Eingabe für Adoptionsentscheidungen, keine Migrationsmaschine:

| Bucket | Anzahl | Beispiele | Bei Adoption zu entscheiden |
|---|---|---|---|
| A: review-promotable | ~13 | EG-REV-09, EG-DOC-05, EG-COD-10, EG-TST-03/04, EG-DOC-06/07 | adoptieren mit `enforcement: review` + Checklisten-Eintrag — oder nicht adoptieren |
| B: pipeline/prevention-promotable | ~8 | EG-GIT-10 (→ Ruleset), EG-GIT-14 (→ Setting), EG-STR-07 (→ Contract-Check), EG-DOC-10 (→ Regex), EG-SEC-02/03 | adoptieren mit `pipeline`/`prevention` — oder nicht adoptieren |
| C: nicht checkbar | ~7 | EG-REV-03, EG-REV-10, EG-REV-11, EG-DOC-02, EG-LIC-02 | nicht in den Katalog; Wissen ggf. als Prosa (Review-Guide) erhalten |

## 4. Subject-Katalog (Runde 10/11, fast final)

Leitideen (Owner): **code** = alles, deren Änderung das Programmverhalten ändert;
**docs** = weglassbar ohne Verhaltensänderung; **sec** = Abwehr von Schäden (breit);
**law** = alle rechtlichen Angelegenheiten; **dev** = der Coding-Workflow, wie Code
entsteht (Branches, Commits, PRs, Reviews, Pipelines, Builds).

| Subject | Präfix | Absorbiert (V1) | Regeln |
|---|---|---|---|
| code | EG-COD | EG-COD + EG-TST + EG-STR | 28 |
| docs | EG-DOC | EG-DOC + EG-MKD | 15 |
| sec | EG-SEC | EG-SEC + EG-PRV + EG-DEP | 29 |
| law | EG-LAW | EG-LIC | 6 |
| dev | EG-DEV | EG-GIT + EG-REV + EG-CI + EG-RPD | 55 |

> **Owner-Notiz Runde 13 (Gretchenfrage: ADRs → docs).** Begründung: (1) Verhaltenstest —
> eine ADR-Datei ist weglassbar, ohne dass sich das Programmverhalten ändert → docs.
> (2) Artifact vs. Prozess — Regeln über Artefakte und ihre Pflege gehören zu
> docs/code/sec/law, Regeln über Workflow-Verhalten zu dev; EG-DOC-05 ist eine
> Artefakt-Regel. (3) Orthogonale Achsen — die ADR-*Pflicht* (z. B. Gate vor Merge)
> ist eine Enforcement-Frage (`enforcement: review`), keine Subject-Frage. Dev käme
> nur für Regeln über den Entscheidungsprozess selbst in Frage.

Summe: 133 Regeln auf 5 Subjects statt 13. EG-TST, EG-STR, EG-MKD, EG-PRV, EG-DEP,
EG-REV, EG-CI, EG-RPD, EG-LIC, EG-GIT retire mit V1; verbleibende V2-Präfixe:
EG-COD, EG-DOC, EG-SEC, EG-LAW, EG-DEV. Die Umnummerierung bei der Adoption ist im
Clean Break unproblematisch (ID folgt dem Subject). Ausreißer-Regeln (z. B.
EG-RPD-06 Logging → code) dürfen bei der Adoption fachlich umziehen.
Owner-Notiz Runde 12: `flow` als Name verworfen (konnotiert DevOps/gesamten
Lifecycle zu breit), `dev` bei leichter Unschärfe gewählt.

- **ID-Schema (beschlossen, Runde 9): ID folgt dem Subject.** Gleiche Subject → ID
  bleibt; Subject-Wechsel → neue ID im neuen Präfix (z. B. EG-MKD-01 → EG-DOC-xx,
  EG-LIC-xx → EG-LAW-xx, EG-GIT-xx → EG-DEV-xx). Ab V2 bleiben IDs stabil (Skill erzeugt künftig Deep-Links).
- rollout.md und Bucket-C-Wissen: Prosa, keine IDs.

## 5. Was gegenüber früheren Drafts entfällt

- Phasen-Dimension, Concerns/Verification/Scope, `convention`, 6-Dimensionen-Schema.
- **Codemod und Triage-Maschinerie** (Runde 7): positive Selektion ersetzt die
  automatische Übernahme — V2 startet leer, es gibt nichts zu codemodden.

## 6. Migration: positive Selektion

1. **Subject-Katalog definieren** (§4) — erst die Fächer, dann die Regeln.
2. **V2 startet leer:** `rules/` ist anfangs leer. Keine automatische Übernahme.
3. **Adoption:** Regeln werden bewusst einzeln oder in reviewbaren Batches (Vorschlag:
   pro Subject) nach `rules/<ID>.md` übernommen. Jede Adoption entscheidet Subject,
   Enforcement, Binding und Body. Dabei können mehrere V1-Regeln zu einem V2-Dokument
   konsolidiert werden (Kriterien: gleiches Subject/Enforcement/Binding, ein gemeinsames
   Konzept; ID-Verbleib nach der ID-Schema-Entscheidung, §4).
   Arbeitsgrundlage: Owner-Diktat im Dialog; abgeleitete Regeln in `V2-REGELN-*.md`
   (code bereits abgeleitet und committed, dev/sec/docs offen).
4. **Default = Nicht-Übernahme.** Was nicht aktiv adoptiert wird, ist in V2 nicht
   enthalten. V1 bleibt als getaggter Release lesbar — Wissen geht nicht verloren,
   es wird nur nicht mehr verbindlich.
5. **Bewusster Bruch statt Fate-Tracking** (Runde 8): Es gibt keine alten Deep-Links;
   V1-IDs dürfen mit V2 entfallen. Eine informelle V1→V2-Zuordnung kann bei der
   Adoption dennoch hilfreich sein (Wissensspur), ist aber nicht verbindlich.
6. **Übergang via separatem Branch** (Runde 8): V2 wächst isoliert; `main`/V1 bleibt
   verbindlich. Merge + Release-PR am Ende: V1-Area-Dateien entfernen, Plugin-Skills
   und `template/` umstellen, v2.0.0 taggen. Konsumenten pinnen via
   `.guidelines-version`. Abbruchkriterium und Adoptions-Reihenfolge: §1 (Runde 13).
7. **Sichten generieren** (Runde 9, beschlossen): Index-Dateien (pro Subject, pro
   Enforcement) werden aus `rules/` generiert — nur Links + Title, kein duplizierter
   Regeltext. Durch genau ein Subject pro Regel ist jeder Subject-Index eine
   disjunkte Partition ohne Doppelungen.

## 7. Backlog (V2)

Bewusst nicht vorab entschieden (Owner, Runde 13): Adoptions-Details wie Batch-Größe
und Vorgehen je Subject — werden bei Beginn der Adoption festgelegt.

### Regel-Kandidaten

- **CODEOWNERS** (V1 EG-GIT-20) — geparkt (Owner, dev-Runde 1: „optional,
  für den Moment streichen“). Reaktivierung bei Bedarf entscheiden.
- **„Benennung von Dateien"** (Arbeitstitel; vorläufig `subject: code`,
  `enforcement: pipeline`, `binding: MUST`) — bewusst noch **nicht** als Regel
  angelegt, wird noch erweitert (Owner, Runde 13). Erste Aspekte:
  1. Dateinamen werden case-insensitive behandelt: keine Namen, die sich nur in
     Groß-/Kleinschreibung unterscheiden (Vorfall `SECURITY.md` vs. `security.md`).
  2. Keine Zeichen in Dateinamen, die unter Windows nicht auscheckbar sind.

### Sonstiges

- **README.md** wird am Schluss komplett neu geschrieben (Owner) — brechende und alte
  Links in der alten Struktur sind egal und werden nicht nachträglich gefixt. Die
  Links in den noch stehenden V1-Dateien (z. B. privacy.md, code-review.md) werden
  mit ihren Subject-Blöcken umgeschrieben oder die Dateien fliegen mit raus.
