# 3. Internal portals: one shared kit

## The problem
A business that runs several internal portals has to build, test and fix each one separately. Staff and crews use them to file tickets, read reports, check a week board and open folders.

## What I built
- A **shared portal kit** for a multi-business trade group. A new portal starts from the kit instead of from scratch. Two portals run on it so far.
- A build that checks itself. It rebuilds the pages, checks that fixed assets have not changed, runs every test, and **refuses to pass if any test is skipped**.
- An automated permission test with **40,000 generated inputs**.
- Test people and test logins that are all invented.
- A release command that copies only the files named, writes a SHA-256 list of what it copied, and **refuses to overwrite an existing folder**. No private data goes into a release.
- A release gate. Before a portal goes live, a scripted walk-through clicks through the real screens. The release does not go in without a pass on those exact files.
- Staff sign in to use them.

## Result
One kit and one set of checks instead of a separate build for each portal. The work covers internal staff and crew portals. It is not a customer-facing booking system.

## Lesson
Take the working parts out of what already runs, and reuse them. Don't start again.
