"""Summarize locally recorded design decisions without collecting session data."""

import argparse
import csv
import json
import math
import statistics
import sys
from pathlib import Path


FIELDS = "task,arm,kind,nudge,kept,removed,noise,minutes".split(",")
ARMS = ("baseline", "discovery")


def read_rows(stream):
    reader = csv.DictReader(stream, strict=True)
    if reader.fieldnames != FIELDS:
        raise ValueError("Expected header " + ",".join(FIELDS))
    seen = set()
    for row in reader:
        def fail(reason):
            raise ValueError(f"Line {reader.line_num} — {reason}")

        if None in row or None in row.values():
            fail("Expected eight fields. Keep empty fields for pending outcomes.")
        row = {key: value.strip() for key, value in row.items()}
        if not row["task"] or row["task"] in seen:
            fail("Give each decision a unique task code.")
        seen.add(row["task"])
        if row["arm"] not in ARMS or row["kind"] not in ("open", "quiet"):
            fail("Expected baseline or discovery and open or quiet.")
        if any(row[key] not in ("", "0", "1") for key in ("nudge", "kept", "removed", "noise")):
            fail("Flags must be 0, 1 or blank.")
        if row["kind"] == "open" and row["noise"]:
            fail("Leave noise blank for open decisions.")
        if row["kind"] == "quiet" and any(row[key] for key in ("nudge", "kept", "removed")):
            fail("Only noise and minutes apply to quiet tasks.")
        if row["minutes"]:
            try:
                minutes = float(row["minutes"])
            except ValueError:
                fail("Invalid review minutes.")
            if not math.isfinite(minutes) or minutes < 0:
                fail("Expected finite nonnegative review minutes.")
            row["minutes"] = minutes
        yield row


def fraction(yes, observed, assigned):
    return {"yes": yes, "observed": observed, "pending": assigned - observed}


def retained_gain(row):
    """A known disqualifier settles this outcome even if another flag is pending."""
    if row["nudge"] == "1" or row["kept"] == "0" or row["removed"] == "0":
        return False
    if row["nudge"] == "0" and row["kept"] == row["removed"] == "1":
        return True
    return None


def summarize(rows):
    rows = list(rows)
    groups = {}
    for arm in ARMS:
        group = [r for r in rows if r["arm"] == arm]
        choices = [r for r in group if r["kind"] == "open"]
        quiet = [r for r in group if r["kind"] == "quiet"]
        known = [r for r in choices if r["nudge"]]
        gains = [retained_gain(r) for r in choices]
        times = [r["minutes"] for r in group if r["minutes"] != ""]
        median = statistics.median(times) if times else None
        if median is not None and not math.isfinite(median):
            raise ValueError("Review time is too large to summarize.")
        groups[arm] = {
            "assigned": len(group),
            "owner_nudge": fraction(sum(r["nudge"] == "1" for r in known),
                                    len(known), len(choices)),
            "unprompted_retained_gain": fraction(
                gains.count(True), len(choices) - gains.count(None), len(choices)
            ),
            "quiet_noise": fraction(sum(r["noise"] == "1" for r in quiet),
                                    sum(r["noise"] != "" for r in quiet), len(quiet)),
            "reviews_timed": len(times),
            "median_minutes": median,
        }
    nudges = [groups[arm]["owner_nudge"] for arm in ARMS]
    ratio = None
    if all(r["yes"] and not r["pending"] for r in nudges):
        old, new = (r["yes"] / r["observed"] for r in nudges)
        ratio = old / new
    return {"arms": groups, "baseline_over_discovery_nudge_rate": ratio}


def report(summary):
    for name, group in summary["arms"].items():
        print(f'{name} ({group["assigned"]} assigned)')
        for key in ("owner_nudge", "unprompted_retained_gain", "quiet_noise"):
            item = group[key]
            count = f'{item["yes"]}/{item["observed"]}' if item["observed"] else "no observations"
            print(f'  {key.replace("_", " ")}  {count}  ({item["pending"]} pending)')
        median = group["median_minutes"]
        print(f'  median review minutes  {median if median is not None else "unavailable"}'
              f'  ({group["reviews_timed"]} timed)')
    ratio = summary["baseline_over_discovery_nudge_rate"]
    if ratio is None:
        print("Rate ratio withheld. Both groups need complete, nonzero nudge rates.")
    else:
        print(f"Observed nudge rate ratio (baseline / discovery)  {ratio:.3g}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", nargs="?", type=Path)
    parser.add_argument("--template", action="store_true", help="print the CSV header and exit")
    parser.add_argument("--json", action="store_true", help="emit counts as JSON")
    args = parser.parse_args()
    if args.template:
        if args.log or args.json:
            parser.error("Use --template on its own.")
        print(",".join(FIELDS))
        return
    if not args.log:
        parser.error("Supply a CSV path or use --template.")
    try:
        with args.log.open(encoding="utf-8-sig", newline="") as stream:
            summary = summarize(read_rows(stream))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    if args.json:
        json.dump(summary, sys.stdout, indent=2, allow_nan=False)
        print()
    else:
        report(summary)


if __name__ == "__main__":
    main()
