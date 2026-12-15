#!/usr/bin/env python3
"""Removes deals whose last day has passed (UAE time) and bumps the feed version.

Run daily by .github/workflows/prune-expired.yml. Prints what it removed.
Exit code 0 always; writes nothing when there is nothing to remove.
"""
import json
from datetime import datetime, timedelta, timezone

UAE = timezone(timedelta(hours=4))
today = datetime.now(UAE).date()

with open("deals.json", encoding="utf-8") as f:
    data = json.load(f)

keep, removed = [], []
for d in data["deals"]:
    end = d.get("endDate")
    if end and datetime.strptime(end, "%Y-%m-%d").date() < today:
        removed.append(d)
    else:
        keep.append(d)

if not removed:
    print(f"{today}: nothing expired")
else:
    data["deals"] = keep
    data["version"] = int(data["version"]) + 1
    with open("deals.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    lines = [f"\n## {today} · automatic clean-up (version {data['version']})\n"]
    lines += [f"- Removed (ended {d['endDate']}): {d['title']} — {d['venue']}, {d['emirate']}\n" for d in removed]
    with open("UPDATES.md", "a", encoding="utf-8") as f:
        f.writelines(lines)
    print("".join(lines))
