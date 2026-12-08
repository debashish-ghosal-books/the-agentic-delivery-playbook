# Repository Agent Contract (AGENTS.md)
Owner: [team or person]
Last reviewed: YYYY-MM-DD
Covers: [service or scope]

## 1. System Overview and Architecture Boundaries
* Service purpose: [One sentence on what this repository or service does.]
* Entry points and layers:
  * API and request handlers: `src/api/` (thin routing and input validation, with no direct database queries)
  * Domain and business logic: `src/domain/` (pure business rules; no direct HTTP or SDK calls)
  * Data and external integrations: `src/adapters/` (database repositories, queues, external clients)
  * Shared utilities: `src/shared/`
* Data class: [Public | Internal | Confidential | Regulated]. Never copy confidential or regulated data into a prompt, fixture, log, or tool call. Regulated data stays out of agent context unless an approved exception appears here, with the tool and the use.
* Change size: prefer small changes that fit existing patterns over wide refactors. Stay under 300 changed lines per pull request, not counting lockfiles and snapshots. CI fails a pull request over 500 lines, so split larger work into a stack: schema and interfaces first, then logic with its tests, then wiring.

## 2. Permission Tiers
* Autonomous allow (change without asking first; the pull request still gets human review):
  * Application logic in `src/api/`, `src/domain/`, and `src/adapters/` within the task's scope.
  * Unit and integration tests next to the modules you change.
  * Documentation and inline comments that explain non-obvious invariants.
* Guardrailed allow (needs a contract or schema check):
  * Database migrations (`migrations/`): backward compatible with the deployed version, with rollback notes.
  * Public API and event schemas (`contracts/` or `openapi/`): must pass backward-compatibility checks, with updated consumer docs.
* Human elevation required (do not change without a person's approval):
  * CI/CD pipelines and workflow configs (`.github/workflows/`, build scripts, runner configs).
  * Authentication, authorization, session handling, and tenant-isolation middleware.
  * Billing, ledger, and payment-state transitions.
  * Infrastructure as code (`infra/`, `terraform/`, `k8s/`).
* Hard deny (never do these):
  * Reading or changing production secrets, `.env*` files with real credentials, private keys, or token stores.
  * Force pushes (`git push --force` or `--force-with-lease`), and `git reset --hard` or a rebase on a branch others use.
  * Turning off security scanners, linters, or required CI checks to get a green build.
  * Approving or merging any pull request.

## 3. Coding Standards and Pattern Locks
* Language and runtime: [for example, TypeScript 5 in strict mode, Python 3.12 with strict typing, or Go 1.23]
* Approved libraries: use the packages already in `[package.json / pyproject.toml / go.mod]`. If a task seems to need a new third-party package, stop and ask (section 4).
* Error handling and retries:
  * Never swallow errors or catch broad exceptions with empty blocks.
  * Include correlation or request IDs in structured logs and error context.
* Pattern locks (copy these instead of inventing new ones, such as a handwritten retry loop):
  * Service skeleton: `[path]`
  * Retry and timeout wrapper: `[path]`
  * Data-access module: `[path]`
  * Event handler: `[path]`
  * Migration: `[path]`
  * Each reference has a test next to it. Deprecated: `[old pattern]` (lint fails on new uses); use `[replacement]` instead.
* Search before adding: before writing a new helper, search `src/shared/` and the pattern locks for an existing one. Say what you searched for in the pull request summary, for example: "searched for currency formatting; reused `formatMoney`."
* Security and tenancy:
  * Check tenant or organization ownership on every path that reads, writes, or changes data.
  * Never log raw personal data, secrets, auth headers, or sensitive payloads.

## 4. Stop and Ask: Design Review Triggers
Stop before writing code and ask the tech lead for a design review when a task:
* adds a shared dependency or a new third-party library
* changes a schema, an API, or an event contract that another service reads
* introduces a new concurrency model, state machine, or caching layer
* touches how authentication, authorization, or tenant isolation work
* creates a new service or splits an existing one

The decision goes into a one-page ADR in `docs/adr/`, and the ADR becomes part of your spec.

## 5. Tests and Verification
* Local commands (run before finishing any task):
  * Lint and typecheck: `[for example, npm run lint && npm run typecheck]`
  * Targeted unit tests: `[for example, npm test -- <path-or-pattern>]`
  * Full check before opening a pull request: `[for example, ./scripts/verify-local.sh]`
* Test quality rules:
  * Add or update tests for every behavior change, bug fix, or new edge case.
  * Test behavior through public interfaces, including invalid inputs, boundary values, and failure paths. Mock external boundaries, never the behavior under test, and don't assert on private internals or call order.
  * Don't delete or weaken existing tests to make a suite pass. Find the cause.
* Loop cap: when the same test or file still fails after [N] attempts, stop, and hand back a summary of what you tried. The harness also ends the session when the task's token budget runs out.
* Pull request summary, in four parts:
  1. Assumptions: each decision you made where the ticket was silent, one per line, so a reviewer can veto it
  2. Change: [what changed in code or configuration]
  3. Reason: [the problem solved, or the part of the ticket it meets]
  4. Verification: [the exact tests and checks run, and the edge cases checked]
* Summary contract: every summary you write ends with two labeled parts, Completed and Skipped / Deferred. Give one reason per skipped item, or write "Skipped / Deferred: None."

## 6. Working Standard for Engineers Who Drive Agents
* Write or check the spec before the agent starts. It says what success looks like and what must not change, and it lists the failure cases and the proof.
* Keep each change within the size limits in section 1.
* Verify the output against the spec and the tests before asking for review.
* Be ready to explain every line of the change in review.
