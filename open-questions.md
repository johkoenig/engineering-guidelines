# Open questions

Decisions that still need to be made before the guidelines are finalized. Each item includes a
recommendation based on the current state of the art. The reference projects `PickTheBest`
(Java, Maven) and `mistralai-workflows` (Python, uv workspaces) show the intended target state.

## Error handling and logging

- Configuration is validated at startup (fail fast)? Recommendation: yes.
