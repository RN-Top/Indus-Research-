# P23c amendment, 27 Nov 2026 (dated, before any count)

Amends predictions/numeral_base_P23c_fuls_2026-11-27.json, field "statistic" only.

Original: base coded from each language's number words for 1-10, 10, 20, 100 by a fixed rule.
Amended: base for each language is taken from the curated `Base` column in
data/numerals/numerals/cldf/languages.csv (Numeralbank annotation, CC BY 4.0).
Languages with a blank Base are excluded from the base comparison and counted.
Labels used as they appear: decimal, vigesimal, quinary, and so on. Compound labels
(e.g. "decimal AND vigesimal") are excluded.

Reason: the word-based rule could not separate vigesimal from decimal (see
results/numeral_base_heuristic_RULE_2026-11-27.md and its failed check).

Unchanged: Indus side (sign set, entry by hand from the author's copy, exclusion
list, holdout rule), null (shuffled base labels within family, 1,000 draws, 95th
percentile), falsifier.

Status: written 27 Nov 2026 before any family comparison was run. The Indus side is
not yet entered, so the test has not been run.
