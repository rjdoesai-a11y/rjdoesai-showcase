#!/usr/bin/env python3
"""Turn a vehicle list CSV into an expiry register. Example code, written fresh for this showcase.

Sorts by expiry date and sorts each vehicle into: EXPIRED, DUE SOON or OK.
It only reads a file. It never pays, renews or contacts anyone.

Usage:
    python3 rego_expiry.py example_vehicles.csv --today 2026-12-02 --soon 30
"""
import argparse
import csv
from datetime import date


def status(days_left, soon):
    if days_left < 0:
        return "EXPIRED"
    return "DUE SOON" if days_left <= soon else "OK"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_file")
    ap.add_argument("--today", required=True)
    ap.add_argument("--soon", type=int, default=30)
    a = ap.parse_args()
    today = date.fromisoformat(a.today)

    rows = []
    with open(a.csv_file, newline="") as f:
        for r in csv.DictReader(f):
            exp = date.fromisoformat(r["licence_expiry"])
            days = (exp - today).days
            rows.append((exp, r["asset"], r["plate"], days, status(days, a.soon)))
    rows.sort()

    print("# Example licence expiry register\n\nEXAMPLE DATA ONLY.\n")
    print("| Asset | Plate | Expires | Days left | Status |")
    print("|---|---|---|---|---|")
    for exp, asset, plate, days, st in rows:
        print(f"| {asset} | {plate} | {exp:%-d %b %Y} | {days} | {st} |")


if __name__ == "__main__":
    main()
