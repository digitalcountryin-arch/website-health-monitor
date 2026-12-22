"""Summarize recorded monitoring history without making network requests."""
import argparse
import json
from collections import defaultdict
from pathlib import Path

def summarize(records):
    groups = defaultdict(list)
    for row in records:
        groups[row["url"]].append(row)
    return {url: {"checks": len(rows), "successful_checks": sum(row.get("ok") is True for row in rows),
                  "observed_success_percent": round(100*sum(row.get("ok") is True for row in rows)/len(rows),2)}
            for url, rows in groups.items()}

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("history",type=Path)
    args=parser.parse_args()
    with args.history.open(encoding="utf-8") as f:
        print(json.dumps(summarize(json.loads(line) for line in f if line.strip()),indent=2))
