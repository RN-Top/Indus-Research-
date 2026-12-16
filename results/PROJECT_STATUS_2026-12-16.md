# Indus project status, 16 December 2026

A sorting index only. No files were moved, deleted or edited in place. Nothing here is committed or pushed. Items marked *unverified* were not checked against the full git history or the full data.

## 1. Solid (registered before running, and run once)

- **Copper-tablet image test** (`copper_image_test.md`, registered 20 Oct 2026, `baa600e` per the write-up, *unverified in this clone*). 16 of 18 matched copper objects carried the predicted image; p = 0.0002 one-sided. Duplicates kept by design. An independent review (Dec 2026) reports a grouped permutation p = 0.00124 and says the unseen-type prediction does not beat the majority baseline. Status: **narrow association supported; semantic decipherment not established.**
- **G407/G617 closer test** (`copper_closer_test.md`, registered 15 Oct 2026). Supported on a small holdout (3 of 20 texts containing either sign are copper). Status: **supported, fragile.**
- **G740 as a generic closer** (`closer_category_test.md`, `confirmatory_2026-10-14.md`). G740 ends texts; the repo's reading-order convention confirms this (837 of 2,543 texts in reading order). *Checked this session.*

## 2. Waiting on the full data

- **Numeral-base test P23c** (`predictions/numeral_base_P23c_fuls_2026-11-27.json`, hash in `results/numeral_base_P23c_hash_2026-11-27.txt`). Registered; amendments 1 and 2 written and hashed. **Not run.** Needs the full ICIT list. The holdout list (14 texts, S34 to S5419) covers only book pages 28 to 81 and 453; pages 82 to 452 were never scanned.
- **Amendment 3 draft** (`results/numeral_base_P23c_amendment3_DRAFT_2026-11-27.md`). Committed and pushed as `280346f8`. **Not in force.** Placeholders for ICIT access date, ticket type, rows copied and count.
- **ICIT access.** Not yet bought. Fuls's written permission covers training on sign codes, for internal use, and no publication of codes or model without asking him.

## 3. Exploratory, not registered (do not cite as results)

- **Rare-sign rarity ranking** (`scripts/` not committed; output in the scratch folder). Top texts are mostly Mohenjo-daro and Harappa, roughly in proportion to corpus share. 199 sign codes occur once. G999 looks like a placeholder (S3935).
- **Initial-sign count** (reading order via `indus_workbench.data.orient`). No sign dominates the start of texts; the top three (G817, G820, G861) each start about 5% of texts.
- **Sign-to-initial place-name claim** (Mahadevan & Bhaskar 2018, sign 267 "most frequent initial"). *Cannot be tested:* no crosswalk from Mahadevan's numbering to the G-codes in the repo.
- **Prior-work checks** (`prior_work_check_2026-10-20.md`). Pseudo-ender and copper pair results are anticipated in the literature. The rare-initial-sign names idea is only partly anticipated. Mukhopadhyay (2023) argues against personal names.

## 4. Dropped or failed

- **String-matching base heuristic** (`results/numeral_base_heuristic_RULE_2026-11-27.md`). Failed the known-case check (Japanese comes out as vigesimal). Kept as a failure record; not used.
- **Copper minimal pairs** (`copper_minimal_pairs*.md`). Too thin to test; the copper route is closed by the data itself, per the notes.
- **Sign-level fish-link** (`copper_anchors.md`). Fails the sign-level check.

## 5. Open questions

- Full git history: the commits cited in the Dec 2026 review (`baa600ecb…`, `945723afd…`) and the `baa600e` in the copper write-up are not in this clone. Check the full history before citing registration timing.
- Read Wells (1998), Fig. 4.6, p. 104, before any novelty claim about the slot structure.
- Mahadevan & Bhaskar (2018) sign table: find the G-code for their sign 267.
- Bhaskar & Vahia paper: not in the repo or uploads.
