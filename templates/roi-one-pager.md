# The ROI One-Pager

From *The Agentic Delivery Playbook*, Appendix A and Appendix B.2, Chapter 2.

The Delegate Kit (B.2) has the fill-in steps. Every speed or adoption number appears directly next to lead time or Change Failure Rate (or churn).

## Fill-In Steps

The engineering managers and the platform lead complete the Field Manual template (Appendix A) each quarter:

1. Pull the quarter's scorecard for every team, including the slow ones.
2. List the costs: seats, inference, extra CI, and rework hours above the old churn baseline at the loaded rate.
3. List only the value finance would sign off on, such as earlier launch revenue and incidents avoided at finance's cost per incident.
4. State the net cash result, then the hours moved into named work and what each hour cost.
5. Say what didn't improve, and put a lead time, Change Failure Rate, or churn number next to every speed or adoption number.

## Template

```markdown
# Quarterly Engineering AI Impact Brief: [Quarter / Year]

## 1. Summary
- Friction first: [where review, CI, or rework slowed teams down, and what changes next quarter]
- Delivery: median lead time from approved spec to production moved from [A] to [B] days across [N] teams, with Change Failure Rate at [X%] and 14-day churn at [Y%].
- Cost and capacity: net cash result [$], plus [H] hours moved into [named roadmap or reliability work], at [net cost / H] an hour.

## 2. Verified Wins (two or three, with data)
- [Team or workflow]: [result, with its stability or churn number beside it]

## 3. Constraints, Fixes, and What Didn't Improve
- Constraint: [such as review turnaround up 25% on the backend monorepo]
- Fix in place: [such as the 300-line ceiling and the Tier 1 gate]
- Didn't improve: [such as Type C work moving no faster]

## 4. Run-Rate Cost and Next Quarter
- Monthly run rate: seats [$] + inference and API [$] + extra CI [$] + extra review and rework hours [$]
- Cost per completed task, by task type: [$], against last quarter [$]
- Next quarter's priorities: [each with its target number]
```
