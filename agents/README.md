# Agent Configuration

Starting points for the files agents read, from *The Agentic Delivery Playbook*, Appendix B.10 and B.11.

| File | From the book |
|---|---|
| [`AGENTS.template.md`](AGENTS.template.md) | B.11 A Starter AGENTS File |
| [`shared-config-layout.md`](shared-config-layout.md) | B.10 A Layout for the Shared Configuration Repository (Chapter 10) |
| [`agent-inventory.md`](agent-inventory.md) | B.10 Update the Agent Inventory (Chapter 10) |

With the name `AGENTS.template.md`, agent tools working in this repository don't read the starter file as this repository's rules. Rename it to `AGENTS.md` when you copy it into your own repository.

## A Starter AGENTS File

Keep the root AGENTS.md under 200 lines, because agents routinely miss the rules that matter in a long file. Add one inside a sensitive subdirectory, such as `payments/` or `auth/`, with only the rules that differ from the root. Agents that follow the agents.md convention, including GitHub Copilot, give the nearest AGENTS.md precedence for the file the agent is editing. By default, Claude Code reads AGENTS.md only when no CLAUDE.md sits in the working directory or above it. If your repository has a CLAUDE.md, add the line `@AGENTS.md` to it.

Sections 2 to 4 follow Chapters 4 and 5, and the header comes from B.10. Also move recurring lessons from the Friday session into linters or CI checks wherever you can.

## Adoption Checklist

- [ ] Replace the bracketed paths, commands, and language details with your repository's real setup.
- [ ] Enforce the human elevation and hard deny tiers in the agent tool's deny rules and sandbox. Repeat them in branch rulesets, the code ownership file, and secret and policy checks in pre-commit and CI (Chapter 4, Appendix F).
- [ ] At the Friday session, add at most one or two rules a week from real review findings, and remove rules that no longer match the code.
