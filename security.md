# Security conventions

## Vulnerability disclosure

- Every repository has a `SECURITY.md` that describes how vulnerabilities are reported.
- On GitHub the private channel is private vulnerability reporting (security advisories); the
  `SECURITY.md` links to it.

## Secrets

- Secrets are stored as secrets on the code development platform (for example GitHub repository or
  organization secrets) and are only provided to the pipeline at runtime.
- Secrets are never stored in the repository.
