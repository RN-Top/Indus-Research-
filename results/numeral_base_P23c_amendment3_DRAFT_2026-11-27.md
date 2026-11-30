# P23c amendment 3 (DRAFT, not yet dated or committed)

Status: draft. Not part of the pre-registration until Erin confirms and the access date is filled in.

## Change
The stroke-only holdout list will be taken from the ICIT database (Fuls, online, paid temporal access), not from the book scans.

## Reason
Scans of the book cover only pp. 28-81 and 453 (partial). Pages 82-452 were not available. The ICIT database is the source the prediction file already names for sign codes.

## Procedure (to be filled in)
- Access purchased on: [DATE]
- Access ticket: [type, duration]
- Source: ICIT database, Fuls (Oct 15 2026 email from Andreas Fuls confirms ICIT access options)
- Rows copied: [count], one row per text, each checked once against the ICIT page before counting
- Count logged before coding: [number]
- Holdout rule unchanged: stroke-only sign sets G1-G7, G13-G19, G27-G29, G31-G37, G55; excludes G12, G56; holdout split via scripts/p23b_holdout_ids.py.

## Not changed
- Statistic, null model, falsifier, and the amendment 1 and 2 rules stay as written.
- Exploration/holdout split stays as defined in data.py.
