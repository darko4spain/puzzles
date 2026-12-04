# Pre-registration — structural architecture classification of HEAD/MID (2026-12-02)

Written BEFORE any registered statistic was computed on real objects. Methodology validated
2026-12-02 on blind synthetic ground truth (18/18, 0 FP; see
`/Users/darko/Work/Once/methodology/blind-synthetic-2026-12-02/`).

## Objects (authenticated only; token-chain descendants excluded per ROUND-30)

| id | object | source (pinned) | N | alphabet |
|---|---|---|---|---|
| H | HEAD/DBBI | data/testnetbtc/reproduction/results/dbbi.txt, sha256 71fe4625… | 91 | a–i (1–9) |
| M | MID/FAED | data/testnetbtc/reproduction/results/faed.txt, sha256 066191b4… | 570 | a–i (1–9) |
| G | 14×14 grid classes | work/grid14_klass.txt (row-major) | 196 | {black,white,blue,yellow,fefe} |
| B1/B2/B3 | ciphertext bytes (Salted__ header stripped) | work/salphaseion-blob.txt, cosmic-duality.txt, phase32-trailing-blob.txt | var | bytes |

Excluded: chain1/chain2/chain4/cosmic_output/103×103 outputs and all K_*/E_* values
(ROUND-30 downgrade). B1–B3 are included only as ciphertext byte streams (creator containers).

## Candidate architectures and verdict set

A (metadata+payload), B (complementary representations), C (incomplete + positional info),
D (distinct representations of a common underlying object), R (no detected architecture),
**UNKNOWN** (order-structure detected but architecture not identifiable). Objects are not
forced into A–D.

## Prior knowledge used in design (disclosed)

Published marginals (letter counts, IC — marginal-only), lengths/factorizations, and all
ledger-established results. No registered test's outcome is determined by marginals alone:
every statistic is order-sensitive or cross-object. Established positives NOT claimable as
new: BTCSEED full-period Bifid; be-split prime segmentation of tail74 (p=0.0074 family);
round-10 prime partition and FAED boundaries; half-pair MI null (158/281); non-substitution /
non-additive-key exclusions vs speech; square-margin flatness.

## Null models and decoys

- **NullP** (primary): uniform random permutation of the object's own symbols — preserves
  length, exact symbol frequencies, multiset repetition structure. 20,000 decoys per test
  (screen); any survivor re-run at 200,000.
- **NullB** (secondary, survivors only): bigram-multiset-preserving resample (Kandel swap
  walk) — decides whether a positive exceeds bigram-level structure.
- Pair/key tests: null = statistic recomputed with 20,000 NullP copies of the KEY object
  (H), max-calibrated for scans (null of the maximum, never per-cell).
- Limitation (declared): decoys do not preserve the BTCSEED-prefix constraint, which lives in
  the joint Bifid transform; no registered statistic involves the Bifid decode, so this does
  not bias the battery. G decoys preserve the 86/85/15/9/1 class counts.

## Decision rule (identical bars to the validated synthetic experiment)

- **N_total = 54 hypotheses** (enumerated below). Global α = 0.05, Bonferroni → per-test
  **p\* = 9.26e-4**. Scans count as ONE hypothesis each via max-statistic calibration.
- A positive requires: an exact whole-vector / multi-field match (chance ≤ ~2^-16), OR a
  null-calibrated statistic with p < p\* that survives NullB where applicable.
- NOT positives (recorded only): dimension/length matches, isolated sums, short substrings,
  single-field or single-position coincidences. Expected pareidolia base rate from the
  synthetic experiment: ~6.5 suggestive-but-false relations per random object.

## Registered tests (54)

### Single-object order structure (18)
- T1 max match-autocorrelation over lags 1..N/2 — H, M, G (3)
- T2 max mean column-IC over widths 2..40 — H, M, G (3)
- T3 total |Δdigit| smoothness, two-sided — H, M (2)
- T4 repeated-trigram excess — H, M, G (3)
- T5 longest repeated substring — H, M, G (3)
- T6 prime-index (1-based) substream χ² vs own marginal — H, M (2)
- T7 modal-symbol gap-variance, two-sided (H:b, M:g) — (2)

### Pair H↔M (26)
- T8 cumsum(H)-pointer selection into M: χ² of selected letters vs M marginal (1)
- T8b pointer selection equals H exactly (1)
- T9 exact whole-vector transforms H vs W ∈ {M[0:91], M[239:330], M[479:570]} ×
  {identity, +c mod9 (any c), 10−x reflection, reversal, reversal∘(+c)} — exact only (15)
- T10 keyed columnar transposition of M, key = ranks of H[0:w], w ∈ {10,15,19,30,38,57};
  statistic = bigram-IC gain vs random-key nulls (6)
- T11 H-digit cyclic skip-walk through M (570 steps); bigram-IC vs random-key nulls (1)
- T12 max MI(H, M[o:o+91]) over all 480 alignments, max-calibrated (1)
- T13 Spearman rank correlation of frequency vectors (marginal-only; completeness) (1)

### Cross-object (10)
- T14 MI(G, M[0:196]); MI(G[0:91], H) (2)
- T15 letters of M / H at the 25 marked-cell indices (blue∪yellow∪fefe), χ² vs marginal
  (H: only indices <91) (2)
- T16 MI(bytes mod 9 of B1/B2/B3, aligned prefix of M and of H) (6)

## Outcome mapping

- A: a multi-field predictive relation (≥3 simultaneous independent field equalities).
- B: any T9/T8b-class exact whole-vector transform.
- C: T10/T11-class reconstruction gain at p<p\* (key genuinely required).
- D: T12/T14/T16-class dependence at p<p\* without an exact transform.
- R: nothing below p\*; UNKNOWN: single-object structure (T1–T7) below p\* with no
  architecture-level relation.

No AES sweeps, no password generation, no key searches in this round.
