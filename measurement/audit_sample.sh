#!/usr/bin/env bash
# From The Agentic Delivery Playbook, Appendix E.1.
# Writes prs.jsonl for audit_stages.py. Replace OWNER/REPO and the dates with your own.

gh pr list --repo OWNER/REPO --state merged --limit 1000 \
  --search "merged:2026-10-01..2026-10-31 -author:app/dependabot" \
  --json number --jq '.[].number' | sort -R | head -n 30 |
  while read -r n; do
    gh pr view "$n" --repo OWNER/REPO \
      --json number,author,createdAt,mergedAt,mergeCommit,commits,reviews
  done > prs.jsonl
