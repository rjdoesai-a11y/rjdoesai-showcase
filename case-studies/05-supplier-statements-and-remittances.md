# 5. Supplier statements and remittances

## The problem
Suppliers send monthly statements. A statement can list invoices that are not in the accounts. A builder's remittance can pay dozens of invoices at once. Matching them by hand is slow, and mistakes cost money.

## What I built

### Finding the original invoice
- Takes a list of invoices that a statement says are owed and that the accounts do not have.
- Searches the business's mailboxes for the original PDF. Read-only. It sends nothing.
- In testing on a month of statements, it found most of the missing originals already sitting in mailboxes. It listed the rest as not found, for a person to chase.
- Its matching rules:
  - The invoice number must appear on the PDF as its own item.
  - A short number must also have the supplier's name on the same PDF.
  - A statement is never an original.
  - An internal forward is a copy, not the original.
  - A throttled search is retried after the wait the server asks for.

### Checking a remittance independently
- One command re-derives every number from the remittance PDF and from the accounting data. **An agent's own summary is not evidence.**
- It handles remittances that cover dozens of invoices or more.
- Read-only. It exits 0 when every check passes, 1 when one fails, and 2 when it cannot run.

### A read-only way into Xero
- Reads invoices, bills, payments, contacts and reports. It cannot change anything.
- Three separate locks keep it read-only. A test proves the code can only read.

## Try it
[`samples/statement-check/`](../samples/statement-check/) compares an example statement with an example ledger.
