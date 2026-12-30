# P23c language-side coding rule (dated 2026-12-30, in force once hashed)

## Data
- data/numerals/numerals/cldf/languages.csv, column `Base`.
- Rows with an empty `Base` are excluded and reported as missing, not guessed.

## Rule
1. A language with a single non-empty `Base` value is coded as that base.
2. A language with a combined `Base` (for example "quinary AND decimal") is coded "mixed" and EXCLUDED from the family-match test.
3. Families tested: Indo-European, Dravidian, Basque (the families present in the data).
4. Munda, Elamite, Sumerian, Aramaic and Hebrew are NOT in the numeral data. They are reported as untested. No base is assigned to them.
5. The Indus base is coded under amendments 4 and 5. Stroke numerals only go up to 7, and the registered falsifier applies.

## Unchanged
- Statistic, null (1,000 shuffles within family), 95th-percentile rule, falsifier.
