import argparse
import csv
import json
import math

def summarize(rows):
    stages = {}
    seen = set()
    for row in rows:
        key = row["run_id"].strip(), row["stage"].strip()
        status = row["status"].strip().lower()
        duration = float(row["duration_seconds"])
        if not all(key) or key in seen:
            raise ValueError("Blank or duplicate run/stage")
        if status not in {"pass", "fail", "skip"} or not math.isfinite(duration) or duration < 0:
            raise ValueError("Invalid status or duration")
        seen.add(key)
        stage = stages.setdefault(key[1], {"pass": 0, "fail": 0, "skip": 0, "seconds": 0.0})
        stage[status] += 1
        stage["seconds"] += duration
    if not stages:
        raise ValueError("No regression records")
    return stages

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, newline="", encoding="utf-8") as file:
        report = summarize(csv.DictReader(file))
    print(json.dumps(report, indent=2, sort_keys=True))
    return int(any(stage["fail"] for stage in report.values()))

if __name__ == "__main__":
    raise SystemExit(main())
