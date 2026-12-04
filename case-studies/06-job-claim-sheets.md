# 6. Job claim sheets

## The problem
A trade business billed progress claims on its jobs through a job-management app. The app had no programming interface. Working out what each job could be invoiced for each week meant opening every job by hand.

## What I built and delivered
A claim engine that read scraped job data and produced **one weekly sheet that a person read, checked and approved**. It was built, tested and handed over as a complete package.

- It never created an invoice and never sent one. Nothing in it could reach the app's invoice or quote pages.
- The split was deliberate. A person signed in and a separate step scraped the data. The engine only read files. That made it testable and portable.
- It shipped with **395 tests**.
- The package held no credentials and no customer data.

## Rules built in
- **No dollar figure was ever produced by an AI model.** Percentages, bulk and hold-back splits and the running ledger were ordinary arithmetic. The model only read note language and matched addresses.
- A job with an earlier invoice that nobody had explained **proposed nothing**. It was held and listed until a person said what that invoice paid for.
- The engine never guessed how complete a job was. If the evidence did not fix a split, it flagged it.
- **A missing field was treated as a wrong answer, not a gap.** A check ran on every scrape and refused one with missing addresses or attachments.

## Result
A weekly sheet with the reasons shown for each line. Every decision behind it was written down with its reason, and the package was handed over.
