# SPDX-License-Identifier: Apache-2.0
"""Compare small, sanitized baseline and candidate extracts by stable order ID."""
import argparse
import csv
import json
import re
from pathlib import Path

_AMOUNT = re.compile(r"-?[0-9]{1,12}(?:\.[0-9]{1,2})?")

def cents(amount):
    if amount is None or not _AMOUNT.fullmatch(amount):
        raise ValueError("expected an amount with at most two decimal places")
    whole, _, fraction = amount.lstrip("-").partition(".")
    return (-1 if amount.startswith("-") else 1) * (
        int(whole) * 100 + int(fraction.ljust(2, "0"))
    )

def money(value):
    major, minor = divmod(abs(value), 100)
    return f"{'-' if value < 0 else ''}{major}.{minor:02d}"

def read_rows(stream):
    reader = csv.DictReader(stream, strict=True)
    if reader.fieldnames != ["order_id", "amount"]:
        raise ValueError("expected headers: order_id,amount (in that order)")
    rows = {}
    for row in reader:
        if len(rows) >= 100_000:
            raise ValueError("use a sample of at most 100,000 rows")
        key = row.get("order_id")
        if not key or key.strip() != key or key in rows or None in row:
            raise ValueError(f"line {reader.line_num}: blank, duplicate or malformed ID")
        try:
            rows[key] = cents(row.get("amount"))
        except ValueError as exc:
            raise ValueError(f"line {reader.line_num}: {exc}") from exc
    if not rows:
        raise ValueError("empty extract")
    return rows

def compare(baseline, candidate):
    changed = [
        {"order_id": key, "baseline": money(baseline[key]), "candidate": money(candidate[key])}
        for key in sorted(baseline.keys() & candidate.keys())
        if baseline[key] != candidate[key]
    ]
    added = sorted(candidate.keys() - baseline.keys())
    removed = sorted(baseline.keys() - candidate.keys())
    before, after = sum(baseline.values()), sum(candidate.values())
    return {
        "status": "FAIL" if changed or added or removed else "PASS",
        "baseline_rows": len(baseline), "candidate_rows": len(candidate),
        "baseline_total": money(before), "candidate_total": money(after),
        "candidate_minus_baseline": money(after - before),
        "changed": changed, "added": added, "removed": removed,
    }

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args(argv)
    try:
        with args.baseline.open(encoding="utf-8-sig", newline="") as f:
            baseline = read_rows(f)
        with args.candidate.open(encoding="utf-8-sig", newline="") as f:
            candidate = read_rows(f)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"Input error: {exc}\n")
    report = compare(baseline, candidate)
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
