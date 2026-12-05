# Reproducibility conventions

- Lockfiles are mandatory for every ecosystem (`uv.lock`, `bun.lock`, Maven/Gradle dependency
  locks). CI verifies that they are in sync with the manifests.
- Dependencies are pinned to explicit versions. Maven must never use version ranges; CI verifies
  this.
- GitHub Actions are pinned to full commit SHAs, kept current via the Dependabot github-actions
  ecosystem.
- Docker base images are pinned, and CI checks them against the supported language version.
- Language versions are pinned: `.python-version` and `requires-python` for Python, JDK/toolchain
  for Java.
- Logging is mandatory: applications write logfiles so that runs are traceable and reproducible.
- Use the standard logging framework of the language: SLF4J with a backend such as Logback for Java,
  the standard `logging` module for Python.
