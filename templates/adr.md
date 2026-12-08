# Write an ADR

From *The Agentic Delivery Playbook*, Appendix B.5, Chapter 5.

Use Michael Nygard's sections for the context and the decision and its consequences, and add the pattern lock, which points agents to the code to copy. The tech lead or staff engineer signs it. Here is the one from BI's case in Chapter 5:

```markdown
# ADR 014: One retry wrapper for outbound calls
Status: Accepted. Owner: tech lead, claims platform.

## Context
The claims platform has four retry wrappers. The one on the payout path
retried a payment without an idempotency key and paid a claimant twice.
Agents copy whichever wrapper is nearest.

## Decision
All outbound calls use shared/resilience/retry: three attempts with
backoff and jitter, and retries limited to idempotent requests or requests
that carry an idempotency key.

## Consequences
The other three wrappers are deprecated, and a lint rule fails on new
imports. Callers migrate in small tickets. Payout calls must send an
idempotency key before they can use the wrapper.

## Pattern lock
AGENTS.md points to shared/resilience/retry and its test.
```
