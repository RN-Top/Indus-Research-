# P23c amendment 4 (PROPOSAL, not in force, not dated, not hashed)

Status: proposal only. Erin chooses one option. Nothing is counted until the choice is dated and hashed.

## Problem

Amendment 3 says the holdout uses "stroke-only sign sets". Read literally, the registered holdout (texts not on the exclusion list, S-numbers, 1,020 texts) contains zero texts made only of stroke signs. The test cannot run as written.

## Facts

- Exclusion list: results/numeral_base_P23c_exclusion_ids_2026-11-27.txt (1,523 S-numbers).
- Registered holdout: 1,020 texts outside that list (bundled corpus, reading order).
- Texts made only of stroke signs, across the whole corpus: 3. None is in the holdout.
- Holdout texts containing at least one stroke sign: 514.

## Option A: score stroke signs inside holdout texts (recommended)

- Holdout: the 514 texts containing at least one stroke sign.
- Test unit: each stroke sign occurrence, coded to its stroke value (G1 to G7 and so on, as in the exploration file). Non-stroke signs are not scored.
- Rule to register: the numeral-base statistic and null from the original P23c, unchanged, applied to these units.
- Risk: stroke signs inside mixed texts may not behave like numerals. This is what the test is designed to check.

## Option B: keep "stroke-only" as written

- Holdout: zero texts. The test is void as registered. Report as inconclusive and write a new prediction on a different holdout.

## What does not change under either option

- Exclusion list, exploration split, stroke set (G1-G7, G13-G19, G27-G29, G31-G37, G55), statistic, null model, falsifier.

## Required before any count

1. Erin's choice, in writing here.
2. Date and hash of this amendment.
3. Holdout count logged before coding.
