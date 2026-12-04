#!/usr/bin/env python3
"""Compare a supplier statement with your own ledger. Example code, written fresh for this showcase.

Three lists come out:
  1. On the statement but not in the ledger (maybe an invoice nobody entered).
  2. In both, but the amounts differ.
  3. In the ledger but not on the statement (maybe a credit, or a wrong supplier).
Read-only. It changes nothing. A person decides what each line means.

Usage:
    python3 reconcile_statement.py example_statement.csv example_ledger.csv
"""
import csv
import sys
from decimal import Decimal


def load(path):
    out = {}
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            key = (row["supplier"].strip().lower(), row["invoice_no"].strip().upper())
            out[key] = Decimal(row["amount"])
    return out


def reconcile(statement, ledger):
    missing = sorted(k for k in statement if k not in ledger)
    different = sorted(k for k in statement if k in ledger and statement[k] != ledger[k])
    extra = sorted(k for k in ledger if k not in statement)
    return missing, different, extra


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    statement, ledger = load(sys.argv[1]), load(sys.argv[2])
    missing, different, extra = reconcile(statement, ledger)

    print("# Example statement check\n\nEXAMPLE DATA ONLY.\n")
    print(f"Statement lines: {len(statement)}. Ledger lines: {len(ledger)}.\n")
    print("## On the statement, not in the ledger")
    for k in missing:
        print(f"- {k[1]}: {statement[k]}")
    print("\n## Amounts differ")
    for k in different:
        print(f"- {k[1]}: statement {statement[k]}, ledger {ledger[k]}, gap {statement[k] - ledger[k]}")
    print("\n## In the ledger, not on the statement")
    for k in extra:
        print(f"- {k[1]}: {ledger[k]}")


if __name__ == "__main__":
    main()
