"""Run a bounded series of checks and print alerts to stderr."""
import argparse
import sys
import time
from history import record

def alerts(results):
    return [f"Check failed: {row['url']} (status={row.get('status')})" for row in results if row.get("ok") is not True]

def run(urls, output, interval=300, cycles=1):
    if not 60<=interval<=86400 or not 1<=cycles<=1000:
        raise ValueError("Interval 60-86400 seconds; cycles 1-1000")
    for i in range(cycles):
        for message in alerts(record(urls,output)):
            print(message,file=sys.stderr)
        if i+1<cycles:
            time.sleep(interval)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urls",nargs="+")
    parser.add_argument("--output",default="history.jsonl")
    parser.add_argument("--interval",type=int,default=300)
    parser.add_argument("--cycles",type=int,default=1)
    args=parser.parse_args()
    run(args.urls,args.output,args.interval,args.cycles)
