# 8. Certificates and safe copies

## The problem
Compliance certificates are records a business must be able to produce later. They need a checked second copy, and the copy must stay current.

## What I built
- A portal where field crews submit forms and approvers sign them off. It produces a preview and an **approved** certificate PDF.
- A verified second copy of hundreds of certificates. Every file was hashed at both ends, and the sorted list of hashes was hashed to one value. The two values matched.
- A refresh script that copies new certificates over, reports counts honestly, and retries.
- A freshness check that reports how old the newest file in the copy is.

## Good practice
A second copy is only useful if you can prove it matches and know how current it is. So the copy is checked by hash, and the freshness check says how up to date it is.
