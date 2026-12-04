# 9. Nightly backups and code reviews

## The problem
A growing set of codebases and notes needs backups you can trust, and regular review, without a person doing it every night.

## What I built

### Backups that prove themselves
- A nightly job snapshots each repository to GitHub.
- It **checks the commit on GitHub afterwards** and says "verified" only when it matches.
- Any file over 25 MB is left out, and the log names it.
- A second job pulls the code from each agent machine.
- A small library for work-item ledgers (statuses, backups, a watchdog) with **185 checks**. I broke the library 22 ways on purpose, and the checks caught all 22.

### One code review a night
- Each night one codebase is reviewed, picked by how long since the last review and how much has changed.
- The rotation covers fifteen codebases.
- Reviews only report. They never edit. A fix becomes a queue item that a person approves.

### A nightly build shift
- A shift takes the top item of a queue, works on a local copy only, and stops at a fixed time.
- There are **53 shift logs** from August to December 2026.

## Result
Backups that say what they did, one review report per night, and a queue of small fixes that a person approves.
