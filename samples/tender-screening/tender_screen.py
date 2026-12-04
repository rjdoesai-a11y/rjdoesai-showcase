#!/usr/bin/env python3
"""Screen a list of tenders against written criteria. Example code, written fresh for this showcase.

It reads a CSV of tenders and a JSON file of criteria. For each tender it gives:
a fit score out of 10, GO or NO-GO, and the reasons in plain English.
It flags tenders closing soon, notes addenda, and keeps a "seen" list so nothing repeats.
It never lodges anything. A person makes every go or no-go call.

Usage:
    python3 tender_screen.py example_tenders.csv criteria.json --today 2026-12-02 --seen seen.txt
"""
import argparse
import csv
import json
from datetime import date


def screen(row, crit, today):
    text = f"{row['title']} {row['notice_text']}".lower()
    score = 5
    reasons, checks = [], []

    hits = [w for w in crit["want_words"] if w in text]
    if hits:
        score += 2
        reasons.append("product match (" + ", ".join(hits[:3]) + ")")
    else:
        score -= 3
        reasons.append("no product match")

    bad = [w for w in crit["reject_words"] if w in text]
    if bad:
        score -= 3
        reasons.append("outside our product (" + ", ".join(bad) + ")")

    if row["location"].lower() in crit["home_locations"]:
        score += 2
        reasons.append("in home area")
    else:
        score -= 3
        reasons.append(f"{row['location']} is outside the home area")

    flags = [w for w in crit["red_flag_words"] if w in text]
    for w in flags:
        score -= 1
        checks.append(f"{row['id']}: notice mentions '{w}'. A person should read the terms.")

    closes = date.fromisoformat(row["closing_date"])
    days_left = (closes - today).days
    if days_left < crit["min_days_to_price"]:
        score -= 1
        reasons.append(f"only {days_left} days left to price")
    if "not stated" in text or "confirm" in text:
        checks.append(f"{row['id']}: the notice leaves something open. Do not assume it.")

    score = max(0, min(10, score))
    return {
        "id": row["id"],
        "title": row["title"],
        "closes": closes,
        "days_left": days_left,
        "score": score,
        "rec": "GO" if score >= 7 else "NO-GO",
        "reasons": "; ".join(reasons),
        "closing_soon": 0 <= days_left <= crit["closing_soon_days"],
        "addendum": row["addendum_date"] or None,
        "checks": checks,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tenders")
    ap.add_argument("criteria")
    ap.add_argument("--today", required=True, help="YYYY-MM-DD")
    ap.add_argument("--seen", help="text file of ids already reported")
    a = ap.parse_args()

    today = date.fromisoformat(a.today)
    crit = json.load(open(a.criteria))
    seen = set()
    if a.seen:
        try:
            seen = set(open(a.seen).read().split())
        except FileNotFoundError:
            pass

    results = []
    with open(a.tenders, newline="") as f:
        for row in csv.DictReader(f):
            if row["id"] in seen:
                continue
            results.append(screen(row, crit, today))

    print(f"# Example tender screen: {today:%A %-d %B %Y}\n")
    print("EXAMPLE DATA ONLY. Nothing here is a real tender.\n")
    go = sum(r["rec"] == "GO" for r in results)
    print(f"{len(results)} new tenders reviewed. {go} go, {len(results) - go} no-go.\n")
    print("| Tender | Closes | Fit | Rec | Reason |")
    print("|---|---|---|---|---|")
    for r in results:
        print(f"| {r['id']} {r['title']} | {r['closes']:%-d %b %Y} | {r['score']}/10 | {r['rec']} | {r['reasons']} |")

    soon = [r for r in results if r["closing_soon"]]
    adds = [r for r in results if r["addendum"]]
    if soon or adds:
        print("\n## Closing soon and addenda")
        for r in soon:
            print(f"- {r['id']} closes in {r['days_left']} days. Flagged even if it is a no-go.")
        for r in adds:
            print(f"- {r['id']} has an addendum dated {r['addendum']}. Read it before any decision.")

    checks = [c for r in results for c in r["checks"]]
    if checks:
        print("\n## Needs a person to check")
        for i, c in enumerate(checks, 1):
            print(f"{i}. {c}")

    if a.seen:
        with open(a.seen, "a") as f:
            for r in results:
                f.write(r["id"] + "\n")


if __name__ == "__main__":
    main()
