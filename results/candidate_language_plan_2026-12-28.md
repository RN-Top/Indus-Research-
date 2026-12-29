# Candidate-language test plan (draft, not in force)

Date: 2026-12-28
Status: planning only. No data run. Nothing here is registered until a prediction file is hashed and committed.

## Purpose

Rank candidate language families for the Indus signs and set a test that can fail. A language that fits well must not be accepted automatically. Each candidate has to beat a scrambled-script control.

## Candidates, in the order to test

1. Dravidian (for example Tamil or Kannada): a common proposal, with a strong case in the older literature.
2. Indo-Aryan (for example Sanskrit or Prakrit): a proposal with a different structure from Dravidian.
3. Munda: a proposal in the regional literature.
4. Elamite: a near-neighbour script and language.
5. Sumerian: a related-contact proposal.
6. Aramaic and Hebrew: a Semitic-script test.
7. Basque: included as an oddball control. We do not expect it to fit well.
8. Scrambled-script control: the same sign sequences with sign identities shuffled while keeping frequencies and positions. This is the test that matters most.

The order above is a ranking of how much prior work supports each candidate, not a claim that any of them is right.

## Test design (to be pre-registered)

- Input: sign sequences from the holdout texts only, under the holdout rule in indus_workbench/data.py.
- Metric: fit of each candidate to a fixed sound-value table, scored against the scrambled-script control on the same texts.
- Decision rule, written before the run: a candidate is "supported" only if it beats the control by a margin set in advance, on texts not used to build its table.
- Multiple comparisons: correct across all candidates.

## What this plan does not do

- It does not assign sound values from memory or from a preferred language.
- It does not treat a fit to one family as a reading.

## Blocked until ICIT data arrives

- Holdout list completion (pages 82 to 452 are unscanned).
- Sign-table mapping for the candidate sound values.
- Licence check: codes and any model stay internal unless Andreas Fuls agrees otherwise in writing.
