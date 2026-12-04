# Samples

Everything in this folder is **example data**. The businesses, tenders, suppliers, invoices, vehicles and plates are invented. Nothing is real, and no real client's information is used.

| Folder or file | What it is |
|---|---|
| `SAMPLE-tender-screening-report.pdf` and `.png` | A sample daily tender report. It uses invented data. |
| `tender-screening/` | Screens a tender list against criteria. Gives a fit score, go or no-go, and reasons. |
| `statement-check/` | Compares a supplier statement with a ledger. Gives three lists. |
| `rego-register/` | Turns a vehicle list into an expiry register. |
| `test_samples.py` | Checks for the three scripts. |

Run the checks from the repo's top folder:

```
python3 -m unittest samples/test_samples.py
```

All three scripts use only the Python standard library. Each one only reads files. None of them sends, pays, renews or lodges anything.
