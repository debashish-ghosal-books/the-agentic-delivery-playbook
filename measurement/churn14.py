#!/usr/bin/env python3
# From The Agentic Delivery Playbook, Appendix E.2.
"""14-day code churn for changes merged to one branch.

Run inside the repository:
    python3 churn14.py main 2026-10-01 2026-10-31

To measure one group, add a file of merge commit SHAs, one per line:
    gh pr list --state merged --limit 1000 --json mergeCommit \
      --search "merged:2026-10-01..2026-10-31 label:agent-authored" \
      --jq '.[].mergeCommit.oid' > agent.txt
    python3 churn14.py main 2026-10-01 2026-10-31 agent.txt

For each first-parent commit on the branch in the date range, count the
lines it added, then run git blame on the branch as it stood 14 days later
and count how many of those lines are still attributed to the change.
Churn = 1 - survived / added. Commits younger than 14 days are skipped.
"""
import re, subprocess, sys
from datetime import datetime, timedelta

BRANCH, SINCE, UNTIL = sys.argv[1:4]
ONLY = set(open(sys.argv[4]).read().split()) if len(sys.argv) > 4 else None
SKIP = re.compile(r"(\.lock$|package-lock\.json$|__snapshots__/)")
HEADER = re.compile(r"^([0-9a-f]{40}) \d+ \d+")

def git(*args):
    return subprocess.run(["git", "-c", "core.quotePath=false", *args],
                          capture_output=True, text=True, check=True).stdout

added_total = survived_total = counted = 0
for c in git("rev-list", "--first-parent", f"--since={SINCE}T00:00:00",
             f"--until={UNTIL}T23:59:59", BRANCH).split():
    if ONLY is not None and c not in ONLY:
        continue
    parents = git("rev-list", "--parents", "-n", "1", c).split()[1:]
    if not parents:
        continue
    landed = datetime.fromisoformat(git("show", "-s", "--format=%cI", c).strip())
    cutoff = landed + timedelta(days=14)
    if cutoff > datetime.now(landed.tzinfo):
        continue
    later = git("rev-list", "-1", "--first-parent",
                f"--before={cutoff.isoformat()}", BRANCH).strip()
    introduced = set(git("rev-list", f"{parents[0]}..{c}").split())
    counted += 1
    for row in git("diff", "--numstat", "-M", parents[0], c).splitlines():
        added, _, path = row.split("\t", 2)
        if added == "-" or added == "0" or "=>" in path or SKIP.search(path):
            continue
        try:
            blame = git("blame", "--line-porcelain", later, "--", path)
            survived = sum(1 for line in blame.splitlines()
                           if (m := HEADER.match(line)) and m.group(1) in introduced)
        except subprocess.CalledProcessError:
            survived = 0  # file deleted or renamed within 14 days
        added_total += int(added)
        survived_total += min(survived, int(added))

churn = 1 - survived_total / added_total if added_total else 0.0
print(f"Changes: {counted}  Lines added: {added_total}  "
      f"Still there after 14 days: {survived_total}  14-day churn: {churn:.1%}")
