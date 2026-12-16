# Update the Agent Inventory

From *The Agentic Delivery Playbook*, Appendix B.10, Chapter 10.

| Field | Entry |
|---|---|
| Agent and purpose | ___ |
| Owner | ___ |
| Where it runs, such as engineer sessions or a CI job | ___ |
| Permission tier and highest data class | ___ |
| Model and tool version | ___ |
| Tokens it holds, with scope and expiry | ___ |
| Monthly cost | ___ |
| Last used | ___ |

To find agents nobody registered, search CI configurations for agent tool commands, and audit the tokens and bot accounts with write access to repositories or production, then register each one you find or turn it off.

Each quarter:

1. Give each agent without an owner two weeks to get one, or turn it off.
2. Retire each agent nobody used in the quarter, and revoke its tokens the same day.
3. Check each agent's tier and data class against the approved list (B.4).
