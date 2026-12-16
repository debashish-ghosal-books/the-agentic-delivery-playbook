# Chapter 4: Set Guardrails and Agent Autonomy

From *The Agentic Delivery Playbook*, Appendix A.

## Your 90-Day Checklist

Days 1 to 30:

- [ ] Every agent, tool, and connector has an owner on the list.
- [ ] Each repository has committed its shared settings and permission tiers.
- [ ] The Git host's push protection is on, and secret scanning runs in pre-commit hooks and CI (Appendix F.3).
- [ ] Engineering managers have split every workflow that had all three trifecta legs.

Days 31 to 60:

- [ ] Every repository's AGENTS.md states its data class.
- [ ] The approved list is open, with its fast path and a published answer time.
- [ ] You've written down the autonomy levels and the classes allowed at Level 3.
- [ ] The guardrail stack runs on every repository, from the local checks to canary rollback, with the CI flag on weakened tests.
- [ ] Each critical gate has failed once on purpose.
- [ ] The outbound allowlist is on, and agent sessions log tool calls and outbound requests.

Days 61 to 90:

- [ ] Security has reviewed the first monthly sample of agent action logs.
- [ ] The platform lead has moved slow checks out of the fast tier.
- [ ] You've held the first exceptions review with the security lead.

The plan is complete when no workflow combines all three legs and every connector is on the list, with the fast checks finishing in under three minutes. Review the oldest open tool request and the fast-check duration every week. Each month, go through the log sample and the Level 3 sample, then the open exceptions.

## Brief for Your VP or CTO

- Tell them the fast approval path keeps code off personal accounts, and the tiers and the outbound allowlist keep it out of public pastes.
- Ask them to back the published answer time and the autonomy levels, including the narrow Level 3 limits. When a team wants an exception to hit a date, ask them to support the security lead.
- Show the number of agent workflows that combine all three legs of the trifecta, against a target of zero.
