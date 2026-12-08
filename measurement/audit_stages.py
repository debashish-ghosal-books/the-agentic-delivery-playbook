#!/usr/bin/env python3
# From The Agentic Delivery Playbook, Appendix E.1.
"""P50 and P90 for audit Stages 2 to 4, approval to merge, and review
turnaround (3+4), from `gh pr view` JSON lines.
Usage: python3 audit_stages.py prs.jsonl"""
import json, math, sys
from datetime import datetime

BOTS = ("copilot-pull-request-reviewer", "github-actions")  # add yours

def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))

def hours(start, end):
    return max(0.0, (end - start).total_seconds() / 3600)

def pct(values, p):  # nearest-rank percentile
    v = sorted(values)
    return v[max(1, math.ceil(p / 100 * len(v))) - 1]

stages = {"2 First Commit to PR Open": [], "3 PR Open to First Review": [],
          "4 First Review to Approval": [], "Approval to Merge": [],
          "3+4 Review Turnaround": []}

for line in open(sys.argv[1]):
    pr = json.loads(line)
    author = (pr.get("author") or {}).get("login")
    opened, merged = ts(pr["createdAt"]), ts(pr["mergedAt"])
    commits = [ts(c["authoredDate"]) for c in pr.get("commits", [])]
    reviews = sorted(
        (r for r in pr.get("reviews", [])
         if r.get("submittedAt")
         and (r.get("author") or {}).get("login") not in (author, None, *BOTS)
         and not (r.get("author") or {}).get("login", "").endswith("[bot]")),
        key=lambda r: r["submittedAt"])
    if commits:
        stages["2 First Commit to PR Open"].append(hours(min(commits), opened))
    if reviews:
        first = ts(reviews[0]["submittedAt"])
        stages["3 PR Open to First Review"].append(hours(opened, first))
        approvals = [ts(r["submittedAt"]) for r in reviews if r["state"] == "APPROVED"]
        if approvals:
            stages["4 First Review to Approval"].append(hours(first, approvals[0]))
            stages["Approval to Merge"].append(hours(approvals[0], merged))
            stages["3+4 Review Turnaround"].append(hours(opened, approvals[0]))

for name, vals in stages.items():
    if vals:
        print(f"{name:28} n={len(vals):3}  P50={pct(vals, 50):7.1f} h  P90={pct(vals, 90):7.1f} h")
    else:
        print(f"{name:28} no data")
