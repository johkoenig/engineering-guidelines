# V2 — Regelentwürfe: Subject sec

> STATUS: Discussion draft (German), untracked, NOT for commit.
> Bewusst fast leer — der sec-Block wird noch befüllt.
> Bodies auf Englisch gemäß Repo-Konvention.
> Anhgelegt analog zu V2-REGELN-DEV.md, nachdem RPD-08 dem Subject sec zugeordnet
> wurde (Owner-Entscheid).

## Offen aus reproducibility.md übernommen

- **V1 EG-RPD-08** (Environment- und Secret-Bindings: dokumentierte, maschinenprüfbare
  Namenskonvention — exact names per key, copy-pasteable, anchored pattern; nach jedem
  Deploy, der eine Binding hinzufügt oder ändert, wird die Registrierung im Ziel
  verifiziert; Fail-closed: ein falscher Name wird als Absenz sichtbar, nicht als
  Fehler) — Owner-Entscheid: gehört zu **sec**. Hier als sec-Regel ausarbeiten
  (Titel als Definition of Done, Binding und Stufe festlegen; V1-Annotation:
  enforced: review).

## Offen aus ci.md uebernommen (CI-Runde, Owner)

- **V1 EG-CI-03** (Workflow-Permissions least-privilege, `persist-credentials:
  false` als Default) — Owner: „Least Privilege ist ein sicheres [Security-]
  Thema“ → gehoert zu **sec** (Lesart zur Bestaetigung). Als sec-Regel
  ausarbeiten, wenn der sec-Block dran ist (V1-Annotation: enforced: pipeline).
- **V1 EG-CI-08-Verweis** (Post-Merge-Security-Screening nach EG-SEC-13) —
  wandert mit ins sec-Block, wenn security.md verarbeitet wird.
- **Luecken-Kandidat:** Actions-Pinning (SHA statt Tags) — in V1 nicht geregelt,
  als Pruefpunkt fuer den sec-Block notiert.
