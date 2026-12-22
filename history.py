"""Append local monitoring results to a JSON Lines history file."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from monitor import check

def record(urls, path):
    results = [{"checked_at": datetime.now(timezone.utc).isoformat(), **check(url)} for url in urls]
    with Path(path).open("a", encoding="utf-8") as file:
        for result in results:
            file.write(json.dumps(result)+"\n")
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="history.jsonl")
    parser.add_argument("urls", nargs="+")
    args = parser.parse_args()
    print(json.dumps(record(args.urls,args.output),indent=2))
