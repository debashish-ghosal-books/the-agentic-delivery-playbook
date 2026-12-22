# CI Starter Configs

Starter configurations from *The Agentic Delivery Playbook*, Appendix F. The workflows here are samples and don't run from this folder. Copy one into your repository's `.github/workflows/` folder to use it.

| File | From the book |
|---|---|
| [`diff-size.yml`](diff-size.yml) | F.1 Diff-Size Check (Chapter 3) |
| [`coverage.yml`](coverage.yml) | F.2 Coverage on New Code (Chapter 4) |
| [`pre-commit-config.yaml`](pre-commit-config.yaml), [`secret-scan.yml`](secret-scan.yml) | F.3 Secret Scanning (Chapter 4) |
| [`policy/workflows.rego`](policy/workflows.rego), [`workflow-policy.yml`](workflow-policy.yml) | F.4 Read-Only Workflow Permissions (Chapter 4) |
| [`CODEOWNERS.example`](CODEOWNERS.example) | F.5 Code Owners for "Human Elevation Required" Paths (Chapters 4 and 5) |
| This README | F.6 Merge Queue (Chapter 3) and F.7 If You Are Not on GitHub |

Starter GitHub Actions jobs and repository settings for the guardrails in Chapters 3, 4, and 5. Adjust the paths and team names (and the languages) to match your repository, and test them on a branch before requiring them.

Pin third-party actions to a full commit SHA rather than a tag, so a compromised tag can't change what runs, even if an attacker moves that tag to point at malicious code overnight. The SHAs below were current at the time of writing (with the version in a comment), but they'll probably be out of date by the time you read this. When you upgrade, change the SHA and the comment together. Or let Dependabot do it. Pin container images to a version too, or to a digest for the same protection a commit SHA gives.

## F.1 Diff-Size Check (Chapter 3)

The check warns above 300 changed lines and fails above 500, and lockfiles and test snapshots don't count toward the total. A tech lead can add the `size-exempt` label to skip it for a codemod or a generated change. But anyone with triage access can add a label, so the job also checks who actually added it. That person must be in `TECH_LEADS`, a repository variable that holds the tech leads' GitHub usernames separated by commas (the job ignores spaces).

The workflow is [`diff-size.yml`](diff-size.yml).

On a `pull_request` event, `actions/checkout` checks out the merge commit GitHub builds for the PR. Its first parent is the base branch, so `HEAD^1 HEAD` is the whole PR, counted as added plus deleted lines. Locally, on `push`, or in another CI system, `HEAD^1 HEAD` can be the last commit alone, and a 2,000-line PR spread over ten commits passes the check. There, fetch the full history (`fetch-depth: 0`) and compare with the base branch: `git diff --numstat origin/main...HEAD`.

## F.2 Coverage on New Code (Chapter 4 and Appendix B.4, Layer 3)

[diff-cover](https://pypi.org/project/diff-cover/) compares a coverage report with the PR's diff and fails if coverage of the changed lines is under a threshold. This example uses Python and pytest. Other languages usually work the same way if your coverage tool writes Cobertura, Clover, or JaCoCo XML (or LCov).

The workflow is [`coverage.yml`](coverage.yml).

`fetch-depth: 0` makes sure `origin/<base>` exists for the comparison. If diff-cover doesn't find coverage for any changed line, the report's paths probably don't match the repository's. Run it from the directory that produced the report.

## F.3 Secret Scanning (Chapter 4 and Appendix B.4, Layers 2 and 3)

Turn on your Git host's built-in secret scanning and push protection first, if you have them. Then scan on every commit locally and in CI.

Locally, use the [pre-commit](https://pre-commit.com/) framework with [gitleaks](https://github.com/gitleaks/gitleaks).

The configuration is [`pre-commit-config.yaml`](pre-commit-config.yaml). Save it as `.pre-commit-config.yaml` at the root of your repository.

In CI, use the gitleaks action.

The workflow is [`secret-scan.yml`](secret-scan.yml).

The gitleaks action needs a license key for organization-owned repositories, so check its terms first. The gitleaks command-line tool is open source.

## F.4 Read-Only Workflow Permissions (Chapter 4 and the LF Case in Appendix B.4)

Start every workflow with read-only permissions, and grant more per job where a job needs it.

```yaml
permissions:
  contents: read
```

Then enforce it automatically with [conftest](https://www.conftest.dev/), which runs Open Policy Agent policies against configuration files. Save this as `policy/workflows.rego`.

The policy is [`policy/workflows.rego`](policy/workflows.rego).

Run the policy in CI, together with a check for the trigger from the LF case.

The workflow is [`workflow-policy.yml`](workflow-policy.yml).

The check skips anything after a `#`, so a comment that mentions the trigger doesn't fail it. If a workflow truly needs `pull_request_target`, read GitHub's security guidance for it first (see Appendix D), then add an `--exclude` for that one file. Don't make `workflow-policy` a required check, because its path filter skips most PRs, which leaves a required check pending.

## F.5 Code Owners for "Human Elevation Required" Paths (Chapters 4 and 5, and Appendix B.4, Layer 1)

A `CODEOWNERS` file names who must approve changes to sensitive paths.

The file is [`CODEOWNERS.example`](CODEOWNERS.example). Save it as `.github/CODEOWNERS` in your repository.

It blocks merges once you turn on "Require review from Code Owners" in branch protection or a repository ruleset for your main branch. Owning `/.github/` also protects this file. Each team named must have write access to the repository, or its lines assign no owner at all. Pair it with path rules in your agent tool, so agents can't edit these paths without a human granting access.

## F.6 Merge Queue (Chapter 3)

On GitHub, the merge queue builds groups of PRs and sends them a `merge_group` event. Every required check must also run on that event, or it never reports and the merge eventually fails. Checks meant for the PR alone, such as F.1 and F.2, can add the trigger and skip the job with `if: github.event_name == 'pull_request'`, since a skipped job counts as passed and the queue can move on to the next group:

```yaml
on:
  pull_request:
  merge_group:
```

Then turn on "Require merge queue" in branch protection or a ruleset for main. Set "Maximum pull requests to merge" to three to five (Chapter 3), and set "Build concurrency" to the number of queue builds your runners can handle at once. Adjust both gradually, using the approval-to-merge times in E.1. For the current settings, see GitHub's "Managing a merge queue" documentation.

## F.7 If You Are Not on GitHub

Most controls above exist on other platforms, usually under another name. The diff-size check is plain `git` and shell, run with the base-branch comparison from F.1, and the secret scan can call the gitleaks command-line tool from any runner that has it installed. Both run as a job in any CI system that can see the target branch of the pull request. Each platform has its own setting to make the job required.

| Control in this book | GitHub | GitLab | Azure DevOps | Bitbucket Cloud |
|---|---|---|---|---|
| Checks must pass before merge | Required status checks (branch protection or ruleset) | "Pipelines must succeed" merge check | Build validation branch policy | Merge check requiring successful builds (blocking needs Premium) |
| Diff-size and secret-scan jobs | Workflow on `pull_request` | Job in a merge request pipeline | Pipeline run by build validation | Pull request pipeline |
| Named approvers for sensitive paths (F.5) | `CODEOWNERS` with code owner review required | `CODEOWNERS` with code owner approval required on the protected branch | Automatically included reviewers set to Required, with a path filter | Reviewers suggested by `CODEOWNERS`, enforced by a required custom merge check |
| Test each change against the code it will merge into (F.6) | Merge queue | Merge trains | Check for a queue feature or extension; otherwise see the note below | Check for a queue feature or app; otherwise see the note below |
| Ticket states for the audit (Chapter 1) | GitHub Issues or Projects | GitLab issues and boards | Azure Boards | Jira |

Feature names and plan tiers change between releases, and so do settings. So check your platform's current documentation before you rely on a row. Where your platform has no merge queue, require a fresh build against the current target commit before each merge. You lose batching. But no change merges on a build that ran against an older main. For the audit, practically any tracker works if it exports ticket state changes with timestamps.
