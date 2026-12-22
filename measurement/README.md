# Measurement Recipes

Scripts and steps from *The Agentic Delivery Playbook*, Appendix E, that compute the numbers the book asks you to report.

| File | From the book |
|---|---|
| [`audit_sample.sh`](audit_sample.sh), [`audit_stages.py`](audit_stages.py) | E.1 Audit Stage Times (Chapter 1) |
| [`churn14.py`](churn14.py) | E.2 14-Day Code Churn (Chapters 1 and 2) |
| This README | E.3 Review Turnaround Time (Chapters 2 and 3) and E.4 The DORA Metrics (Chapter 2) |
| [`forecast.py`](forecast.py) | E.5 Monte Carlo Date Forecast (Chapter 6) |

These recipes measure the audit stages, 14-day churn, review turnaround, and the DORA metrics with GitHub's `gh` command-line tool, plain `git`, and short Python 3.8+ scripts. And E.5 turns weekly throughput into a forecast of when a project will finish. The `git` steps work anywhere, and GitLab, Azure DevOps, and Bitbucket expose the same pull request timestamps through their REST APIs. Appendix F.7 maps the GitHub settings to other platforms.

Twenty or thirty pull requests is a small sample, so treat percentiles as roughly directional. And report every number at team or system level, never per person (Chapter 2).

## E.1 Audit Stage Times (Chapter 1)

GitHub can give you Stages 2 to 4, plus the time from approval to merge. Take a random 30 of last month's merged pull requests. The example uses October 2026, so change the dates to your own.

The commands are in [`audit_sample.sh`](audit_sample.sh).

The command samples at random because `gh pr list` returns the newest pull requests first, so its first 30 would mostly be the quick ones opened late in the month, and the slow ones that set your P90 would barely appear in the sample. To time every pull request, delete `sort -R | head -n 30 |`. The search returns at most 1,000 results, so split a busier window into weeks.

Then run this script on the file.

The script is [`audit_stages.py`](audit_stages.py).

Notes on the script:

- It ignores reviews by the PR author and by bots, so Stage 3 measures the wait for a human. `gh` prints bot logins without the `[bot]` suffix, so add your review bots to `BOTS`.
- Percentiles are nearest-rank, with no interpolation (Chapter 6).
- If your team opens draft PRs early, Stage 3 will look long. Measure from the "ready for review" event in the PR timeline (`gh api repos/OWNER/REPO/issues/NUMBER/timeline`).
- Run it twice: once on a month before AI adoption, once on the last month. Compare stage by stage.

The other two stages need data from outside GitHub.

- Stage 1 (spec to first commit): take the time the ticket became approved or "ready" in your issue tracker, and subtract it from the first commit time. Most trackers can export status-change history.
- Stage 5 (approval to production): the script gives approval to merge. For merge to production, join each PR's `mergeCommit` SHA against your deployment log and take the first production deployment that includes it.

## E.2 14-Day Code Churn (Chapters 1 and 2)

Run this inside the repository. Its opening comment explains the method.

The script is [`churn14.py`](churn14.py).

What it does and doesn't count:

- It works with squash, rebase, and merge-commit workflows, because it treats every commit a merge brought in as part of the change.
- Reformatting, moved code, and a file renamed within the 14 days all count as churn. A repository-wide formatter run will spike the number for that window.
- It skips renamed files, binary files, and generated lockfiles and snapshots. Add your own generated paths to `SKIP`.
- The optional SHA file splits churn by authorship label (Appendix B.2). It matches squash and merge commits. With rebase merges, GitHub reports the last commit of each pull request as its merge commit. Earlier commits in that pull request aren't in the file.
- It uses 40-character SHA-1 commit IDs. Repositories on SHA-256 need the pattern widened to 64 characters.
- Blame is slow on large repositories, so sample two or three weeks at a time.

## E.3 Review Turnaround Time (Chapters 2 and 3)

Review Turnaround Time runs from a PR being ready for review to human approval. That's Stage 3 plus Stage 4 from E.1, the script's `3+4 Review Turnaround` row, so you don't need a separate script for it. For a team dashboard, run E.1 weekly on all that week's PRs, and track that row's P50 and P90 closely. Chapter 2 calls a P90 under eight business hours healthy. The script counts calendar hours, so expect noticeably higher numbers across weekends.

## E.4 The DORA Metrics (Chapter 2)

From your deployment tool, export one row per production deployment: time, commit SHA, result, and type (planned release or unplanned fix). Link incidents to the deployment that caused them. Then compute each metric as follows.

| Metric | How to compute it | Data you need |
|---|---|---|
| Deployment Frequency | Successful production deploys per week, per service or team | Deploy log |
| Lead Time for Changes | For each deployment, the time from each newly included commit to the deployment. Report P50 and P90. | Deploy log plus `git log` |
| Change Failure Rate | Deploys that caused a failure needing a hotfix, rollback, patch, or incident, divided by all deploys | Deploy log plus incident links |
| Failed Deployment Recovery Time | Time from the start of a deployment-caused failure until service is back. Report the median. | Incident tool |
| Rework rate (DORA, 2024) | Unplanned deploys that fix user-facing bugs, divided by all deploys | Deploy log with planned or unplanned tags |

To find the commits a deployment included, compare it with the production deployment before it:

```bash
git log --format='%H %aI' PREVIOUS_DEPLOY_SHA..THIS_DEPLOY_SHA
```

Lead time for each commit is the deployment time minus that commit time. A GitHub squash merge stamps its commit with the merge time and hides the wait before it, so for squash merges take the earliest commit of the PR whose `mergeCommit` matches (E.1). If you deploy through GitHub Deployments, you can list them directly.

```bash
gh api --paginate "repos/OWNER/REPO/deployments?environment=production&per_page=100" \
  --jq '.[] | [.id, .sha, .created_at] | @tsv'
```

Each deployment's success or failure is under `repos/OWNER/REPO/deployments/ID/statuses`.

Pair every speed number with its stability number in every report (Chapter 2). And keep Chapter 1's end-to-end feature lead time, from approved spec to production, beside DORA's commit-based Lead Time for Changes.

## E.5 Monte Carlo Date Forecast (Chapter 6)

Chapter 6 forecasts a whole project by drawing random past weeks of throughput until they add up to the remaining slices. From your tracker, export the number of slices the team finished in each of the last 26 weeks, one number per line, and keep the weeks with none as 0. Then give the script that file and the count of slices left.

The script is [`forecast.py`](forecast.py).

Notes on the script:

- The weeks with zero finished slices stay in the history (don't drop them as outliers). Holidays, incidents, and blocked weeks are part of the spread that sets P90.
- Use a history with the same mix of task types as the project. If the project has more Type B or C work than usual, use weeks from similar projects (Chapter 6).
- Rerun it when a Type B or C slice runs past its own P90, or when the scope changes (Appendix B.6). The product manager moves the external date only when the P90 date moves.
- Weeks in the output are calendar weeks counted from the start date, so add a holiday shutdown inside the window by hand.
