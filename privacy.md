# Privacy conventions

## Personal data

- No personal data may enter a project, at any level: code, tests, logs, configuration, bug
  reports, feature requests, documentation, commit messages.
- No personal data may ever be made publicly available. Publicly reachable surfaces count as
  publication, not as "inside the project": pull-request descriptions, pull-request and issue
  comments, release notes, commit messages pushed to a public remote, and any notification or
  message content an agent sends. Real names, paths, folder structures, server or domain names,
  document contents and file names of a private environment never appear in them; use dummy
  data instead, including when summarizing verification runs.
- Deleting a published artifact does not count as remediation (caches, notifications, scrapers);
  prevention is the only control. Before any write to a public surface, ask: would a stranger
  learn anything about a real person or the private environment from this text?
- The only exception is authorship information: the name and, if applicable, the email address of
  the people who contributed to the project.
- Operational data must never be committed or uploaded: no real test data, and nothing that
  allows conclusions about real folder structures, security structures, or the real data set.

## Synthetic data only

- Tests, examples, bug reports, and feature requests must always use abstracted, synthetic data
  that allows no conclusions about real data.
- This applies in particular to AI-generated content: when an AI engine creates or formulates bug
  reports, feature requests, tests, code, or documentation, it must use synthetic data only.
