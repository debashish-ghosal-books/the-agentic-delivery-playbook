# The Reality Check

From *The Agentic Delivery Playbook*, Appendix A, Chapter 6.

The tech lead and product manager run it within a week of the demo, before anyone commits an external date. An area fails when the answer is no. It also fails if a warning sign shows.

1. Data and scale. Has the team tested against messy, high-volume production data, with a plan for migrating existing records? Warning signs:
   - The team hasn't run a load test or planned the migration.
   - Nobody has tested the assumptions about nulls and duplicates.
2. Failure and concurrency. What happens when a downstream service times out or sends a duplicate webhook, or when ten requests hit the same record? Warning signs:
   - Error handlers that swallow errors.
   - Missing idempotency keys.
   - Synchronous external calls inside user requests.
3. Security and tenancy. Does the code check whether the user's organization can access each record, and are audit logging and rate limiting in place? Warning sign:
   - A login check without verifying that the user's organization can see the record.
4. Operations. Could an on-call engineer diagnose a 2:00 AM failure with the existing logs, alerts, and on-call guides? Warning signs:
   - Debugging by print statements.
   - Missing business health metrics.
   - Requests that nobody can trace across services.
5. Release and rollback. Can a feature flag turn it off in under sixty seconds without corrupting data? Warning sign:
   - A one-step schema migration that breaks backward compatibility, without an off switch.

If three or more areas fail, treat the project (as a rough rule of thumb) as about 20 percent done, and budget real time for hardening in the date, since most of what's left is the integration and production work the demo skipped.
