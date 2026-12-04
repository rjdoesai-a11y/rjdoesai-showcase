# RJ Does AI: showcase

I'm Ron Basawil. I'm from Perth. I build AI helpers and automation for trade and service businesses.

This repo shows what I have built and run. It has write-ups, a sample report, and a few small scripts you can run.

Everything here is described in general terms. No client, company, staff member or private data is named or included. The sample data is invented.

Website: [rjdoesai.com.au](https://rjdoesai.com.au)

## What I build

- **Admin automation.** Paperwork in, checked results out. A person approves anything that matters.
- **Monitoring and screening.** A daily scan that reads many sources, applies written rules and reports what is worth a look.
- **Checks and reconciliations.** Supplier statements, remittances and claim sheets, matched to the accounts.
- **Internal tools and portals.** Crew and staff portals, estimating tools, registers.
- **Websites for trade businesses.** Quoted at live within 10 business days.
- **Faceless YouTube channels.** Scripts, AI narration, 3D maps, animation and Shorts.

## How I work

- **Code does the sums.** An AI model reads and drafts. It never produces a dollar figure.
- **Read-only first.** Most tools read and report. They do not send, pay or lodge.
- **A person approves.** Sends, lodgements and money go through a person.
- **Proof, not promises.** I re-check results from the source. An agent's own summary is not evidence.
- **Honest about gaps.** Each write-up says what the tool does not do.

## Case studies

| # | Case study | In one line |
|---|---|---|
| 1 | [AI agent fleet](case-studies/01-ai-agent-fleet.md) | A small fleet of agents across several machines for a multi-business trade group. |
| 2 | [Daily tender scan](case-studies/02-daily-tender-scan.md) | 55 weekday scans of nine sources, screened against a written bid profile. |
| 3 | [Internal portals](case-studies/03-internal-portals.md) | One shared portal kit with a release gate. Two portals run on it so far. |
| 4 | [Plan take-off and estimating](case-studies/04-plan-takeoff-estimating.md) | Reads a plan's legend, counts items and drafts an estimate. Flags what is a guess. |
| 5 | [Supplier statements and remittances](case-studies/05-supplier-statements-and-remittances.md) | Finds missing invoices and checks payments against the accounts. |
| 6 | [Job claim sheets](case-studies/06-job-claim-sheets.md) | Delivered: a weekly sheet of what each job could be invoiced for. 395 tests. |
| 7 | [Vehicle licence register](case-studies/07-vehicle-licence-register.md) | An expiry register built from a licensing authority's vehicle list. |
| 8 | [Certificates and safe copies](case-studies/08-certificates-and-safe-copies.md) | Certificate PDFs, and a verified second copy. |
| 9 | [Nightly backups and code reviews](case-studies/09-backups-and-code-reviews.md) | Checked backups, one code review a night, and a nightly build shift. |
| 10 | [Trade-business websites](case-studies/10-trade-business-websites.md) | A reusable site kit, a 40-plus-page rebuild, and a clear delivery standard. |
| 11 | [Faceless YouTube channels](case-studies/11-faceless-youtube-channels.md) | Three channels in production, with a written quality bar. |
| 12 | [Social posting](case-studies/12-social-posting.md) | Planned, approved and scheduled posts on X, Threads, Facebook and Instagram. |
| 13 | [Animated host character](case-studies/13-animated-host-character.md) | 12 AI clips of one cartoon host, with the best three picked. |

## Samples

Everything in [`samples/`](samples/) is example data. Nothing is real.

- [`samples/SAMPLE-tender-screening-report.pdf`](samples/SAMPLE-tender-screening-report.pdf) is a sample daily tender report. See also the [PNG](samples/SAMPLE-tender-screening-report.png).
- [`samples/tender-screening/`](samples/tender-screening/) is a small script that screens tenders against criteria.
- [`samples/statement-check/`](samples/statement-check/) compares a supplier statement with a ledger.
- [`samples/rego-register/`](samples/rego-register/) turns a vehicle list into an expiry register.

To run the checks:

```
python3 -m unittest samples/test_samples.py
```

The scripts use only the Python standard library.

## What I have not done

I have not prepared or lodged a tender submission. I have not used EstimateOne. I have not built a live AI receptionist. I do not claim tools I have not used.

## Tools I use

Python, Claude, GPT, Gemini and Grok, Blender, ffmpeg, Whisper, Xero's read-only data access, and browser tools for sites that have no API.

## Contact

[rjdoesai.com.au](https://rjdoesai.com.au)
