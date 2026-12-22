#!/usr/bin/env python3
# From The Agentic Delivery Playbook, Appendix E.5.
"""Monte Carlo date forecast: P50 and P90 weeks to finish the remaining
slices, from a team's weekly throughput history.
Usage: python3 forecast.py throughput.txt REMAINING_SLICES [START_DATE]"""
import math, random, sys
from datetime import date, timedelta

RUNS = 10000

def pct(values, p):  # nearest-rank percentile
    v = sorted(values)
    return v[max(1, math.ceil(p / 100 * len(v))) - 1]

history = [int(x) for x in open(sys.argv[1]).read().split()]
remaining = int(sys.argv[2])
start = date.fromisoformat(sys.argv[3]) if len(sys.argv) > 3 else date.today()
if not history or max(history) == 0:
    sys.exit("The history needs at least one week with a finished slice.")

weeks_needed = []
for _ in range(RUNS):
    done, weeks = 0, 0
    while done < remaining:
        done += random.choice(history)  # one random past week
        weeks += 1
    weeks_needed.append(weeks)

for p in (50, 90):
    w = pct(weeks_needed, p)
    print(f"P{p}: {w} weeks, done by {start + timedelta(weeks=w)}")
