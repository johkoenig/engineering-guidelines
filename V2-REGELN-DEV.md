# V2 — Regelentwürfe: Subject dev

> STATUS: Discussion draft (German), committed as working state.
> Stand: Owner-Diktat Runden 1–3 (git.md, ci.md, code-review.md), 14 Regeln in 5 Gruppen
> (EG-DEV-10…51, Schema wie bei code/docs: 01–09 bleibt leer, Gruppen starten
> bei 10, 20, 30, 40, 50; Clean Break ohne Rücksicht auf V1-Historie). Bodies
> auf Englisch.
> Quelldateien: V1 git.md (23 Regeln) — verarbeitet und gelöscht (Commit
> bc51a18); V1 ci.md (9 Regeln) — verarbeitet, Löschung nach Owner-Freigabe.
> code-review.md (15 Regeln) — verarbeitet, beerdigt und gelöscht (Owner,
> Runde 3).
> Strenge-Prinzip gilt: Binding-Default MUST, pipeline vor review.

## Struktur

| ID | Titel (DoD) | Absorbiert | Enforcement | Binding |
|---|---|---|---|---|
| EG-DEV-10 | Commit messages follow Conventional Commits | V1 EG-GIT-01 + 02 + 03 (21 als Replikation) | pipeline | MUST |
| EG-DEV-11 | Versions follow Semantic Versioning | V1 EG-GIT-04…08 | pipeline | MUST |
| EG-DEV-12 | Each branch addresses one topic and each commit is one step | V1 EG-COD-05 (abgeschwächt, Owner) | review | MUST |
| EG-DEV-20 | main is protected and changes go through pull requests | V1 EG-GIT-09 + 10 + 11 + 15 | pipeline | MUST |
| EG-DEV-21 | Branch names are lowercase and carry a prefix | V1 EG-GIT-12 + 13 + 14 (gelockert, Owner) | pipeline | MUST |
| EG-DEV-22 | History is rewritten only outside protected branches | neu (Owner: „Wildern“-Regel) | pipeline | MUST |
| EG-DEV-23 | Pull request branches run on the latest main | V1 EG-GIT-18 (umformuliert, Owner) | pipeline | MUST |
| EG-DEV-30 | Every pull request references an issue | V1 EG-GIT-16 | pipeline | SHOULD |
| EG-DEV-31 | Issues carry type and area metadata | V1 EG-GIT-17 (kondensiert, Owner: behalten) | pipeline | MUST |
| EG-DEV-32 | Pull requests are reviewed by humans | V1 EG-GIT-19 (bestätigt, Owner) | pipeline | MUST |
| EG-DEV-33 | Pull requests are merged with a merge commit | neu (Owner: Merge-Strategie) | pipeline | MUST |
| EG-DEV-40 | AI involvement is disclosed and has a human operator | AI-Anteil aus V1 EG-GIT-21 + EG-GIT-23 | pipeline | MUST |
| EG-DEV-50 | Every pull request runs the pipeline gates | V1 EG-CI-01 + 02 (PR-Anteil); Main-Build-only aus EG-CI-01/08 (Owner) | pipeline | MUST |
| EG-DEV-51 | Issue and pull request templates are provided | V1 EG-CI-04 | pipeline | MUST |

Gruppen: Commits & Versionen (10–12), Branching (20–23), Issues & PRs (30–33),
AI (40), CI (50–51).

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

*Die Warum-Sätze werden bei der Erstellung der Regel-Dateien als erster Satz in
den Body integriert (auf Englisch).*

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

Commit messages follow Conventional Commits 1.0.0
(https://www.conventionalcommits.org/) with all elements specified there.
Repository-specific details — mandatory scope, allowed types, and subject and
body form — are pinned in the commit-lint config.

*Owner: EG-GIT-01/02/03 unter dem Terminus Conventional Commit zusammengefasst.
  Entscheiden (Owner): Pflicht-Scope, Typenliste und Subject-/Body-Form sind
  mit Conventional Commits erschlagen und kommen in diesen Body; zusätzlich
  wird eine Commit-Lint-Config gepinnt (Regelsatz-Prinzip).*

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

Version numbers follow Semantic Versioning 2.0.0 (https://semver.org/).
Development proceeds through pre-release suffixes (dev, alpha, rc), which are
never tagged. Each release has exactly one commit that carries the release
version without suffix, and that commit is tagged — release tags are the only
tags. After a release, work continues directly with the next dev version.

*Owner: EG-GIT-04…08 in einer Regel; Flow Dev → Alpha → RC → Release (ohne
  Suffix, getaggt) → nächste Dev-Version. Entscheiden (Owner): Tag-Präfix
  bleibt das kleine „v“ (z. B. v1.2.3), gepinnt im Release-Tooling;
  Bump-Ableitung (V1 EG-GIT-07) gestrichen — „ergibt sich aus Semantic
  Versioning automatisch“; „niemals git describe“ (V1 EG-GIT-08) gestrichen
  (Owner); GitHub-Pre-Release-Flag/Release-Notes (V1 EG-GIT-06) gestrichen —
  mit „nur Release-Tags“ erledigt (Owner). Tag-Präfix-Lesart „kleines v“
  bestätigt (Owner).*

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

Each branch addresses one topic; multiple related problems may be solved in one
branch as long as they belong to the same topic. Each commit is one step — one
problem solution.

*Owner: abgeschwächte Form von V1 EG-COD-05 — „in einem Branch können auch
  mehrere Probleme auf einmal gelöst werden, solange sie irgendwie zusammenhängend
  sind. Ein Branch kümmert sich um ein Thema. Und ein Commit ist ein Schritt
  bzw. eine Problemlösung.“ Nicht maschinenprüfbar → review.*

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

main is protected: no direct pushes, no force pushes. Every change goes through
a pull request with passing CI; main is never broken.

*Owner: EG-GIT-09/10/11/15 zusammengefasst (15 war Replikation von 09).
  EG-DEV-20 und EG-DEV-22 bleiben getrennte Regeln (Owner: zusammenlegbar
  „wahrscheinlich nicht“ — wegen der Force-Pushes).*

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

Branch names are lowercase and carry a prefix: a type from the pinned
commit-lint config (feature written out in full), or an additional allowed
prefix — developer initials, dependabot, or vibe. The type list lives in the
commit-lint config and applies to both commit messages and branch names.
Delete-on-merge is enabled: when a pull request is merged, its branch is
deleted automatically. The executable pattern lives in the pinned branch-name
check (tools/check_branch_name.py).

*Owner: gelockert gegenüber V1. Prefix-Set entschieden (Owner): „feature“ nur
  in der ausgeschriebenen Variante (nicht „feat“); ansonsten ist alles, was als
  Conventional-Commit-Typ erlaubt ist, auch als Prefix erlaubt; zusätzlich
  Developer-Initialen; „dependabot“ und „vibe“ bleiben. Typenliste liegt SSOT-konform in der Commitlint-Config und gilt für Commit-
  Messages und Branch-Namen; Branch-Namen erlauben zusätzliche Prefixe (Owner,
  Qualitätsrunde B4). Executable Pattern in tools/check_branch_name.py. „Branches sind alle
  lowercase. Delete on Merge ist aktiviert.“*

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

History rewrites (rebase, force push) are confined to branches that are not
protected. What counts is the result at the gate: the pull request with
passing CI. Enforced by the branch-protection ruleset, verified by the
repository-contract check (tools/test_repository_contracts.py) in CI.

*Owner: „innerhalb eines Branches, der nicht protected ist, beliebig wildern
  darf — Rebases, Force Pushes … am Schluss zählt das Ergebnis am Gate, und
  Gate ist der Pull-Request“. Als Pflicht formuliert (Erlaubnisse gehören nicht
  in den Katalog); Enforcement pipeline (Owner, Qualitätsrunde D: prevention entfällt) —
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

Pull request branches always run on the latest main. When main advances, the
branch is rebased or main is merged into the branch.

*Owner: V1 EG-GIT-18 behalten, umformuliert — nach anfänglichem Dubium
  präzisiert: „Es muss immer auf dem letzten Main laufen. Wenn Main
  voranschreitet, muss geribased werden oder gemerged — Main in den Branch.“
  Enforcement pipeline über das Up-to-date-Ruleset (V1).*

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

Every pull request references the issue or issues it resolves, for example
`Closes #42`. A pull request may resolve more than one issue. Few exceptions
exist for trivial fixes that cannot reasonably be discussed first (for example
typos); the reason is stated in the pull request. Enforced by a pull-request
body check in CI.

*Owner: „Pull-Requests brauchen Issues, von wenigen Sonderfällen abgesehen“
  (V1 EG-GIT-16). Präzisiert (Owner): Ausnahmen wie Schreibfehler-PRs ohne
  Issue sind zulässig; ein PR darf auch MEHR ALS EIN Issue lösen. Der Titel
  bleibt bewusst allgemein („references an issue“ = mindestens eines), der
  Body präzisiert „one or more“. Binding SHOULD (Owner,
  Qualitätsrunde): Regel gilt grundsätzlich, die genannten Ausnahmen sind
  definiert erlaubt.*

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

Every issue has exactly one native type (Bug, Feature, or Task) and carries at
least one type label and, where applicable, area labels. Type and area are
independent metadata layers and are never inferred from each other. Details
live in the pinned issue templates and the triage workflow.

*Owner: „17 finde ich auch gut“ — behalten, aber stark kondensiert gegenüber
  V1 (Beispiele, Backfill-Pfad, Template-Details entfallen ins
  Regelsatz-Prinzip: gepinnte Templates/Workflows). Kondensierung
  bestätigt (Owner).*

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

Every pull request requires a human review; the author never approves their own
change if somebody else is available to cross-check it. In single-maintainer
repositories, self-approval is permitted. Enforced by the required-approvals
ruleset.

*Owner: „Human Review wird behalten, korrekt“ (V1 EG-GIT-19).*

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

*Owner: neu aus der Lücken-Prüfung — „Merge-Strategie auf jeden Fall immer
  Merge-Commit“. Enforcement pipeline über die Repo-Merge-Settings.*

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

AI involvement in commits and pull requests is disclosed. An AI always has a
human operator, who appears in the commit and in the pull request and carries
responsibility for everything submitted. The disclosure form is pinned in the
commit conventions: a Co-Authored-By trailer crediting the AI, followed by a
single `AI: <model>` line naming the model used. Enforced by the
AI-attribution check (tools/check_ai_attribution.py) in CI.

*Owner: kombiniert den AI-Anteil aus V1 EG-GIT-21 (der Rest von 21 war eine
  Replikation von EG-GIT-01) mit der Verantwortung aus V1 EG-GIT-23 —
  „AI-Commits brauchen menschliche Verantwortung, das ist nach wie vor der
  Fall. Eine AI hat immer einen menschlichen Operator.“ V1 EG-GIT-22
  (DCO-Sign-offs nur von Menschen) ist komplett gestrichen (Owner: „mir ist
  das egal mit den Sign-offs“). Die Regel spezifiziert bewusst NICHT das
  Commit-Format (das liegt in EG-DEV-10), nur die Offenlegungspflicht.
  Trailer-Form final (Owner): Co-Authored-By, darunter EINE Zeile
  „AI: <model>“ mit dem verwendeten Modell (entspricht V1-Variante B); die
  exakten Trailer-Tokens werden in den Commit-Conventions gepinnt.*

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

Every rule with enforcement `pipeline` is checked by a pipeline that runs on
every pull request; merging before a green run is forbidden. After merging to
main, only the build must pass — the full test suite does not re-run on main.

*Owner: „alles, was wir als Pipeline-Regel angesetzt haben, soll in einer
  Pipeline abgesichert werden, die bei jedem PR läuft“. Main nach dem Merge:
  „nur prüfen, dass der Build durchläuft, aber nicht alle Tests nochmal“
  (Owner). Absorbiert V1 EG-CI-01 (PR-Anteil) + EG-CI-02; der Main-Anteil
  ersetzt den Post-Merge-Anspruch aus EG-CI-01/08.*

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

Issue and pull request templates are provided (`.github/ISSUE_TEMPLATE/`,
`.github/PULL_REQUEST_TEMPLATE.md`). Existence is enforced by the repository-contract check (tools/test_repository_contracts.py)
in CI.

*Owner: „Wir wollen Templates für Issues und für Pull-Requests“ (V1 EG-CI-04).
  Inhaltliche Details der Templates liegen im Regelsatz-Prinzip (Project-Owner
  pinnt sie), siehe EG-DEV-31.*

## Migrationsstand V1 git.md (23 Regeln) + EG-COD-05

| V1-ID | Schicksal |
|---|---|
| EG-GIT-01 | → EG-DEV-10 (Conventional Commits 1.0.0 referenziert) |
| EG-GIT-02 | → EG-DEV-10 (Typenliste in Commit-Lint-Config gepinnt, Owner) |
| EG-GIT-03 | → EG-DEV-10 (Form-Details in Commit-Lint-Config gepinnt, Owner) |
| EG-GIT-04 | → EG-DEV-11 (SemVer 2.0.0) |
| EG-GIT-05 | → EG-DEV-11 (Tag-Präfix kleines v, im Release-Tooling gepinnt, Owner) |
| EG-GIT-06 | → EG-DEV-11 (Pre-Release-Flow dev/alpha/rc, nie getaggt); GitHub-Flag/Release-Notes gestrichen (Owner) |
| EG-GIT-07 | **gestrichen** (Owner: ergibt sich aus Semantic Versioning automatisch) |
| EG-GIT-08 | **gestrichen** (Owner) |
| EG-GIT-09 | → EG-DEV-20 (main protected) |
| EG-GIT-10 | → EG-DEV-20 (PRs für jede Änderung) |
| EG-GIT-11 | → EG-DEV-20 (CI grün vor Merge) |
| EG-GIT-12 | → EG-DEV-21 (Prefix-Set gepinnt: feature ausgeschrieben + alle CC-Typen + Initialen + dependabot + vibe) |
| EG-GIT-13 | → EG-DEV-21 (lowercase) |
| EG-GIT-14 | → EG-DEV-21 (Delete-on-Merge) |
| EG-GIT-15 | → EG-DEV-20 (Replikation von 09) |
| EG-GIT-16 | → EG-DEV-30 (PR referenziert Issue, wenige Ausnahmen) |
| EG-GIT-17 | → EG-DEV-31 (kondensiert; Details ins Regelsatz-Prinzip) |
| EG-GIT-18 | → EG-DEV-23 (behalten, umformuliert: immer auf letztem Main) |
| EG-GIT-19 | → EG-DEV-32 (Human Review, bestätigt) |
| EG-GIT-20 | **geparkt** (Owner: CODEOWNERS optional, „für den Moment streichen“ — Backlog-Notiz im Concept-Dokument) |
| EG-GIT-21 | als Eigenregel **gestrichen** (Replikation von 01, Owner); AI-Anteil → EG-DEV-40 |
| EG-GIT-22 | **gestrichen** (Owner: „mir ist das egal mit den Sign-offs“) |
| EG-GIT-23 | als Eigenregel **gestrichen**; Verantwortung in EG-DEV-40 aufgegangen |
| EG-COD-05 | → EG-DEV-12 (abgeschwächt: Branch = ein Thema, Commit = ein Schritt) |

## Migrationsstand V1 ci.md (9 Regeln)

| V1-ID | Schicksal |
|---|---|
| EG-CI-01 | → EG-DEV-50 (PR-Gates); Main-Anteil: nur Build (Owner) |
| EG-CI-02 | → EG-DEV-50 (alle Pipeline-Regeln laufen in der Pipeline) |
| EG-CI-03 | → EG-SEC-22 (Least Privilege als sec-Regel, Owner) |
| EG-CI-04 | → EG-DEV-51 (Templates, Repo-Contract-Check) |
| EG-CI-05 | → EG-DEV-32 (Human Review existiert bereits; keine Doppelregel) |
| EG-CI-06 | **gestrichen** (Owner: Deployment entscheidet der Nutzer des Codes, nicht der Developer) |
| EG-CI-07 | **gestrichen** als CI-Eigenregel; Verweis auf EG-COD-54 (Evidenz-Ehrlichkeit) |
| EG-CI-08 | **gestrichen** (Owner: Post-Merge-Runs nicht wichtig; Main-Build in EG-DEV-50); Sec-Verweis EG-SEC-13 mit gestrichen (Owner) |
| EG-CI-09 | **gestrichen** (Owner: Feinheiten wie Pipeline-Namen raus) |

## Migrationsstand V1 code-review.md (15 Regeln) — beerdigt (Owner, Runde 3)

Owner-Verständnis: „Review ist eine einfache Sache: jemand prüft, nicht
zufrieden → Kommentar, hin und her bis zur Approval. Strukturierte Prüfungen
kann die KI machen; der Mensch verschafft sich den Gesamteindruck.“ Daher kein
eigener Review-Regelblock; Human Review existiert als EG-DEV-32.

| V1-ID | Schicksal |
|---|---|
| EG-REV-01 | → EG-DEV-32 (Human Review existiert); Zusatz „was das Review prüft“ + Acceptance-Kommentar gestrichen (Owner: Mensch = Gesamteindruck) |
| EG-REV-02 | **gestrichen** (Owner: Acceptance Criteria entfallen; strukturierte Prüfung = Pipeline/KI) |
| EG-REV-03 | **gestrichen** (Convention; Owner: Convention-Regeln sowieso beerdigt) |
| EG-REV-04 | **gestrichen** als Review-Checkliste; zugrunde liegende Regeln leben in code und werden dort enforced |
| EG-REV-05 | **gestrichen** als Checkliste; Test-Regeln leben in EG-COD-50…54 |
| EG-REV-06 | **gestrichen** als Checkliste; Secrets-/Daten-Regeln leben in EG-SEC-10/11 |
| EG-REV-07 | **gestrichen**; TODO-/Platzhalter-Verbot lebt in EG-COD-60 |
| EG-REV-08 | **gestrichen**; Doku-/Changelog-Pflicht lebt in EG-DOC-41 + EG-COD-60 |
| EG-REV-09 | **gestrichen** (Convention); Konsolidierung lebt in EG-COD-13 |
| EG-REV-10 | **gestrichen** (Convention; Finding-Format ist Review-Praxis, keine Regel) |
| EG-REV-11 | **gestrichen** (Convention); Blocking/Non-blocking mappt auf das Binding-Konzept (MUST/SHOULD) |
| EG-REV-12 | **gestrichen** (Owner: Review = Kommentar-Hin-und-Her bis Approval) |
| EG-REV-13 | **gestrichen** (Owner: Rückfluss von Kleinigkeiten vermüllt die Guidelines — Katalog bleibt knapp) |
| EG-REV-14 | **gestrichen** (Owner: Review ist einfach) |
| EG-REV-15 | **gestrichen** als Regel; Details-Block-Aspekt ins PR-Template (Regelsatz-Prinzip, siehe EG-DEV-51) |

## AI Guidance — erledigt/verlegt (aus früheren Runden)

- **V1 EG-STR-06** (AGENTS.md im Root) ist durch **EG-DOC-20** (docs) abgedeckt —
  AGENTS.md liegt im Root, die inhaltliche Autorität für KI liegt in docs
  (Autonomie-Grenzen + Automatisierungs-Anweisungen).
- **V1 EG-STR-07** (`.agents/`-Unterordner) ist **gestrichen** — ein `.agents/`-Ordner
  existiert nicht (nicht mit dem internen `.agents`-Repo verwechseln, Owner).
- **RPD-Migration abgeschlossen:** V1 EG-RPD-01…05 und EG-RPD-07 sind nach code
  gewandert (EG-COD-22), EG-RPD-06 (Logging) nach code (EG-COD-23), EG-RPD-08
  (Environment-/Secret-Bindings) nach **sec** — in `V2-REGELN-SEC.md` notiert.
  In dev verbleibt von RPD nichts.

## Qualitätsprüfung — Lücken, Strenge, Überlappungen

### Lücken (entschieden, Owner)

- **Merge-Strategie:** aufgenommen als **EG-DEV-33** (immer Merge-Commit).
- **Commit-Signierung:** keine Regel (Owner: „ist mir egal, da treffen wir
  keine Regeln“).
- **Tag-Form:** keine Regel — es gibt nur Release-Tags (Owner), in EG-DEV-11
  vermerkt.

### Offene Fragen (Owner-Entscheidung ausstehend)

- **CODEOWNERS (EG-GIT-20):** geparkt im Backlog — wann reaktivieren?
- **code-review.md löschen + committen/pushen:** freigegeben und erledigt (Owner).
- **ci.md löschen + committen/pushen:** freigegeben und erledigt (Owner).

Erledigt in dieser Runde (Owner): „niemals git describe“ gestrichen;
  EG-DEV-31-Kondensierung bestätigt; Pre-Release-Flag/Release-Notes gestrichen;
  Warum-Tabelle bestätigt; Trailer-Form final: Co-Authored-By + eine Zeile
  „AI: <model>“. CI-Runde: EG-CI-06/08/09 gestrichen; EG-CI-05 → EG-DEV-32;
  EG-CI-07 → Verweis EG-COD-54; EG-CI-03 → EG-SEC-22. Warum-Texte DEV-50/51 und
  sec-Lesart bestätigt (Owner); ci.md-Löschung + Commit/Push freigegeben.
  Review-Runde: code-review.md komplett beerdigt (Owner); REV-15-Details-Block
  → PR-Template; REV-13 mit beerdigt (Owner: Katalog bleibt knapp).

### Strenge-Prüfung

Bindung: alle MUST außer EG-DEV-30 SHOULD (Regel mit definierten
Ausnahmen, Owner Qualitätsrunde). Enforcement stärkste machbare Form:
EG-DEV-22 pipeline (Branch-Protection-Ruleset, per Repo-Contract in CI
verifiziert), EG-DEV-12 review (nicht maschinenprüfbar), EG-DEV-40 pipeline
(AI-Attribution-Check in CI), alle übrigen pipeline.

### Überlappungen (geprüft)

- **EG-DEV-10 vs. EG-DEV-11:** Bump-Ableitung verknüpft beide — in DEV-11 nur
  referenzieren, nicht duplizieren.
- **EG-DEV-20 / 22 / 23:** komplementär (Gate, Freiheit davor, Aktualität) —
  gewollt, keine Doppelung.
- **EG-DEV-30 vs. EG-DOC-41:** PR-Issue-Pflicht (dev) vs. Changelog-Issue-Pflicht
  (docs) — verschiedene Artefakte, klare Grenze.
- **EG-DEV-40 vs. EG-DEV-10:** AI-Regel spezifiziert kein Commit-Format (deshalb
  war V1 EG-GIT-21 eine Replikation) — nur Offenlegungspflicht.
- **EG-DEV-12 vs. EG-DEV-21/22:** Thema/Schritt (Inhalt) vs. Naming/Mutabilität
  (Form) — verschiedene Ansprüche, kein Overlap.

### CI-Runde (Runde 2)

- **Überlappungen:** DEV-50 vs. DEV-20 (dass vs. welche Checks am Gate) —
  komplementär; DEV-50 vs. DEV-32 (CI-Gates vs. Ruleset-Review) — verschiedene
  Mechanismen am selben Gate; DEV-51 vs. DEV-31 (Templates existieren vs.
  Metadaten-Inhalt) — komplementär.
- **Lücken:** Actions-Pinning (SHA statt Tags) und Concurrency waren in V1
  nicht geregelt — Concurrency = Feinerary (raus), Actions-Pinning als
  Prüfpunkt ins sec-Block mitgegeben.
- **Strenge:** DEV-50/51 pipeline/MUST (stärkste machbare Form).
