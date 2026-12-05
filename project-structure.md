# Project structure conventions

## Python

- Standard `src` layout; configuration lives only in `pyproject.toml`.
- `uv` manages environments and the lockfile; `ruff` is used for linting and formatting.
- Packages ship a `py.typed` marker.

## Java

- Maven standard layout with the Maven wrapper committed.
- Checkstyle and SpotBugs run in CI. ArchUnit tests enforce the layered architecture (domain,
  application, infrastructure, ui/bootstrap), and every package has a `package-info.java`.

## AI guidance files

- Every repository has an `AGENTS.md` at the root: the contract for human contributors and AI
  agents.
- All other AI guidance files live in the `.agents/` subfolder.
