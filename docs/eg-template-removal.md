<!-- SPDX-License-Identifier: MIT -->

<!-- SPDX-FileCopyrightText: 2026 The engineering-guidelines contributors -->

# Template removal: migrating from 2.x to 3.0

Release 3.0.0 removes the deprecated `template/` directory completely (RM-01). The directory duplicated the workflows, tools, and configuration of the root
repository, so two implementations could drift apart. The target architecture retains the normative rule catalog in `rules/` and exactly one self-applying
reference implementation in the root repository ([ADR-0004](adr/0004-reference-implementation.md)). Historical references in ADRs and the changelog remain
unchanged.

## What consumers must do

1. **Pin the target version.** Set `guidelines_version` in your `.eg.yaml` to `3.0.0` or a later version. The pin is an EG-internal SemVer marker; your own
   project versions follow [EG-DEV-11](../rules/EG-DEV-11.md) in SemVer or PEP 440.
2. **Re-check changed rules.** After pulling the new version, re-check every rule whose `last-change` marker is semver-newer than your pinned version — the
   index view [By last change](../rules/index.md#by-last-change) lists them, newest first (ADR-0002).
3. **Choose your consumer implementation.** Implement the EG gates in your own repository: workflows, tools, and required checks are your responsibility. The
   root repository remains available only as an informative reference — copying its files does not prove conformance with the rules.
4. **Record intentional deviations.** Describe approved deviations in your `.eg.yaml` as defined by [ADR-0003](adr/0003-eg-yaml-deviations.md) and
   [eg-conf-structure.md](eg-conf-structure.md); the `eg-config` gate validates the file.

## Synthetic consumer example

A consumer pinned to `2.1.0` upgrades to 3.0.0:

```yaml
# .eg.yaml in the consumer repository
guidelines_version: 3.0.0
guidelines_repository: https://github.com/johkoenig/engineering-guidelines
schema_version: 1
```

The consumer then re-checks the rules listed under `3.0.0` in [By last change](../rules/index.md#by-last-change), implements the required gates in its own CI,
and records any approved deviations. No `template/` copy is needed or sufficient at any step.

## References

- [ADR-0004: Reference implementation](adr/0004-reference-implementation.md)
- [ADR-0002: Rule metadata last-change markers](adr/0002-rule-metadata-last-change.md)
- [ADR-0003: EG.yaml deviations](adr/0003-eg-yaml-deviations.md)
- [Rule index](../rules/index.md)
