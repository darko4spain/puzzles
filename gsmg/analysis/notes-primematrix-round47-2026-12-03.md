# ROUND-47 — Constructive prime-matrix execution (2026-12-03)

Written BEFORE running tools/round47_primematrix.py. No passwords, no containers, no keys.
Stop at numerical intermediates. Ledger reviewed: ROUND-10 computed block digit sums only;
input-matrix forms on OTHER objects exhausted (R13); the prime-ragged FAED matrix itself is new.

## Fixed inputs (no alternatives permitted)
- Digit map: soup convention a..i = 1..9 (o=0; FAED contains no o, hence no zeros yet).
- Partition: ROUND-10 zero-class (yellow+FE) prime blocks, in schedule order:
  lengths [11,23,29,47,61,67,73,79,83,97], boundaries [0,11,34,63,110,171,238,311,390,473,570].
  Re-verify sum=570 and that lengths are primes from the certified 25-prime colour schedule.
- Traversal: sequential FAED order (as in ROUND-10's tiling).

## Registered readings of "matrixsumlist" (all computed; none preferred post hoc)
- R1: ragged 10-row matrix, rows = prime blocks. Sum lists: (a) row sums (=R10's digit
  sums, re-derived); (b) column sums LEFT-aligned (97 columns); (c) column sums
  RIGHT-aligned (97 columns). Totals must equal 3079 (consistency).
- R2: transcript-literal 2x285 half matrix ("matrix sum of 2 halves, list of 2"):
  (a) column sums s_k = d(MID[k]) + d(MID[285+k]), k=0..284; (b) row sums (2 values).
- R3: 10x10 summary: for each block, (len, rowsum) — and the rowsum list differences.

## Zeroing audit (no invention)
List every creator instruction touching zeroing ("zeroed out" C-25; primes; o=0; Roses
numbers; yellowblueprimes). Decide ONLY whether any of them independently specifies which
FAED values/positions to zero. If none does, record UNRESOLVED and do not apply any rule.

## Prediction test (the only evidence channel)
Frozen target set T (independently authenticated constants, none used in construction):
  {7, 15, 16, 23, 25, 60, 73, 83, 84, 91, 169, 479, 484, 490, 497, 963, 1060, 1225}
  (570 and 3079 EXCLUDED: 570 is built in; 3079 is forced by the histogram. 2457 excluded: ours.)
Statistic: M = total count of elements of T appearing in {row-sum list R1a, column-sum
lists R1b/R1c, R2a values, R2b, R3 diffs, and their totals}. Controls: 2,000 shuffles of
FAED's 562 free letters (8 BTCSEED-pinned positions FIXED, histogram preserved, same
partition). Significance: P(M_ctrl >= M_real); bar p <= 0.01. Also report max per-list.
Secondary (descriptive only, no evidence weight): prime counts within sum lists, repeated
values, any block-level pattern. Report computed objects verbatim.
