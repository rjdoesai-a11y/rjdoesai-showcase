# 1. AI agent fleet for a multi-business trade group

## The problem
A multi-business trade group had a lot of repeat admin. It was spread across the group's businesses, each with its own mailbox, accounts and rules.

## What I built
- A small fleet of AI agents on **5 machines, all small Macs**.
- Each agent has one job in one business unit. Examples are lodging regulated forms, filing plans, reading mail and checking accounts.
- A written register of who each agent is, what it can write to, and what it must never touch.
- A fixed rule for risky actions. **Sends, lodgements and money only go through a person, or through an agent behind a tested gate.**
- A daily rhythm. Overnight: one code review and one build shift. Early morning: a tidy-up. By 7 am: a one-page morning brief with what happened and what needs a decision.
- A weekly review of the fleet itself.

## Safeguards built in
- Agents do not change their own instructions. A person approves every change.
- After every framework upgrade, the settings are checked again.
- A temporary error ends cleanly and tries again next time, so one bad minute does not stop a job.
- Before an email sender is switched back on, I count what it would send, cap it, and ask the recipient's manager first.

## Result
The fleet runs on a schedule, and each machine's job and limits are written down. I did not measure hours saved, so I do not quote a number.
