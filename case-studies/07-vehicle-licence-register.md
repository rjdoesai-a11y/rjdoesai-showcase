# 7. Vehicle licence register

## The problem
A business with a vehicle fleet of over a thousand vehicles needs to know when each licence expires. The dates are easy to lose track of.

## What I built
- A register built from the vehicle list that the licensing authority gives out as a CSV, sorted by expiry date.
- A one-vehicle check against the authority's public expiry enquiry. The date matched the list.
- Read-only. Nothing was paid, renewed or sent.

## Status
A first run and a spot check. It is not a long-running system and I do not claim it is.

## Try it
[`samples/rego-register/`](../samples/rego-register/) turns an example vehicle list into an expiry register.
