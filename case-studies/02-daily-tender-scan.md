# 2. Daily tender scan and screening

## The problem
A multi-business trade group wanted to know which public tenders were worth a look. Reading them all by hand takes a long time, and closing dates and addenda are easy to miss.

## What I built
An automated scan that ran every weekday morning from September to November 2026. There are **55 weekday scan reports**.

- It checked state tender portals (about 177 open tenders on a typical day) and eight other sources. These were state utilities, a roads authority, a public transport authority, a water authority, supplier panels and a builder's supplier page.
- It screened each tender against a **written bid profile**. The profile said what the business can bid, where, and what to skip.
- It gave a go or no-go with the reasons.
- It tracked closing dates and addenda.
- It flagged anything closing within 7 days.
- It kept a **seen-list**, so a tender never appeared twice.
- The daily report was short. A day with nothing new said so.

## Rules I kept
- The scan only looked. It never registered or submitted anything.
- If it was unsure whether the business could do the work, it left the tender out. A short list beats a long list.
- A person decided what to do with every result.

## Result
A daily one-page report. A normal day could end with "nothing new survived the profile". See [`samples/SAMPLE-tender-screening-report.pdf`](../samples/SAMPLE-tender-screening-report.pdf) for the format, using invented data.

## What I have not done
I have not prepared or lodged a tender submission. I have not used EstimateOne.

## Try it
[`samples/tender-screening/`](../samples/tender-screening/) is a small script written fresh for this repo. It screens an example tender list against example criteria.
