# V2 — Regelentwürfe: Subject dev

> STATUS: Discussion draft (German), untracked, NOT for commit.
> Bewusst fast leer — der dev-Block wird noch befüllt.
> Bodies auf Englisch gemäß Repo-Konvention.

## Offen aus dem code-Block übernommen

- **V1 EG-COD-05** (Branch-/Commit-Disziplin: „One branch solves one problem; one commit
  makes one step. Steps are traceable and well documented.") — gehört fachlich zu
  **dev** (Workflow: wie Code entsteht), nicht zu code. Muss hier angeschaut und als
  dev-Regel ausgearbeitet werden (Titel als Definition of Done, Binding und Stufe
  festlegen).

## AI Guidance — erledigt/verlegt

- **V1 EG-STR-06** (AGENTS.md im Root) ist durch **EG-DOC-20** (docs) abgedeckt —
  AGENTS.md liegt im Root, die inhaltliche Autorität für KI liegt in docs
  (Autonomie-Grenzen + Automatisierungs-Anweisungen).
- **V1 EG-STR-07** (`.agents/`-Unterordner) ist **gestrichen** — ein `.agents/`-Ordner
  existiert nicht (nicht mit dem internen `.agents`-Repo verwechseln, Owner).
- **RPD-Migration abgeschlossen:** V1 EG-RPD-01…05 und EG-RPD-07 sind nach code
  gewandert (EG-COD-22 „Builds are deterministic“), EG-RPD-06 (Logging) nach code
  (EG-COD-23 „Runs are traceable“), EG-RPD-08 (Environment-/Secret-Bindings) nach
  **sec** (Owner) — in `V2-REGELN-SEC.md` notiert. In dev verbleibt von RPD nichts.
