# Open questions

Decisions that still need to be made before the guidelines are finalized. Each item includes a
recommendation based on the current state of the art. The reference projects `PickTheBest`
(Java, Maven) and `mistralai-workflows` (Python, uv workspaces) show the intended target state.

## Git and releases

- Are release tags signed?

## Error handling and logging

- Structured logging (JSON) with defined log levels as the standard? Recommendation: yes.
- Exceptions must never be swallowed; configuration is validated at startup (fail fast)?
  Recommendation: yes.
