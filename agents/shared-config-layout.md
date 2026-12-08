# A Layout for the Shared Configuration Repository

From *The Agentic Delivery Playbook*, Appendix B.10, Chapter 10.

```text
agent-config/
  settings/        permission tiers, loop cap, allowed tools, hooks
  versions.yaml    pinned model and tool versions
  templates/       AGENTS.md, pull request template with labels and author proof
  CODEOWNERS       security and platform approve every change
  CHANGELOG.md     what changed in each monthly release
```

Each repository pulls the shared settings, such as through a sync job that opens a pull request in each repository after every release. Local files can override them, so rules that must never loosen go in managed settings (B.4). A team that wants a setting loosened opens a pull request against this repository.
