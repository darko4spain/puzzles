# ROUND-45 — The complete paired representation (2026-12-02)

Written BEFORE running tools/round45_paired.py. Historical Bifid config frozen. No AES, no
passwords, no key search. Fresh decoder; pinned hashes re-verified.

## Framing (accepted from the prompt)
Output = 285 coupled records, record k = (E_k, O_k):
  E_k = restricted channel = square[row(MID[k])][row(MID[285+k])]  (corner letter; the two ROW bits)
  O_k = unrestricted channel = square[col(MID[k])][col(MID[285+k])] (the two COLUMN coords)
So each record losslessly carries (row,col) of MID[k] AND MID[285+k]; the whole FAED is recoverable
from the pair of channels. The header spans records 0..3: E=BCED (restricted), O=TSE_ (unrestricted),
so TSE sits in the UNrestricted channel — "strip 7, keep 256" double counts (253 ≠ 256). Correct.

## Pre-registered hypotheses + predictions (falsify BEFORE looking)

- H1 (restricted channel = row-partition bitstring). Map each FAED letter to its row bit under the
  square (row0 vs row1). True square: row0={D,B,I,F,H}, row1={C,E,G,A}. This is a 570-bit object
  (one bit/letter) OR 285 record-pairs. PREDICTION P1a: its run/autocorrelation/blockentropy
  profile is NOT distinguishable from a Bernoulli(p) string matched to the letter-class marginal
  (i.e. the partition injects no structure) UNLESS the historical row-partition is special. P1b:
  the 285 restricted SYMBOLS {B,C,D,E} (the joint row-pair of the two halves) have a joint
  distribution; test independence of row_k vs row_{285+k} (chi-square). Creator-intent signature
  would be a significant dependence NOT shared by matched random squares.

- H2 (matrixsumlist = index-sum of the two coupled cells). s_k = idx(MID[k]) + idx(MID[285+k]),
  idx in 0..8 (square cell index). PREDICTION P2: the list {s_k} total and histogram. Falsifiable
  targets = logged checkpoints {253, 256, 237, 285, 479, 484, 490, 497, 570, 3079}. Report plainly
  if total/any-partial-sum hits a checkpoint AND whether that hit survives vs 200 random squares.
  Also the coordinate-sum variant (row_k+row_{285+k}, col_k+col_{285+k}).

- H3 (zeroing, not deletion — count reconciliation). Count the 4 restricted classes B/C/D/E.
  PREDICTION P3: "zeroing" one or two classes (setting those records aside, keeping positions)
  leaves a residual record-count equal to a logged checkpoint. Specifically test whether any
  single-class or class-pair removal yields 256 or 253; report the exact class census.

- H4 (one channel informs the other — conditional structure). I(E_k; O_k) and the conditional
  distribution O | E. PREDICTION P4: if E is a genuine selector, O|E=x is degenerate / low-entropy
  for some class x, beyond what the construction forces. Control: the SAME statistic on ECGAHBDIF,
  the other 6 header squares, the 4 grammar-reachable squares (fo/fo-rev/freq/fo-of-rev-head), and
  200 random a-i squares. A value shared by all equivalents is construction-level, not creator-level.

## Controls (mandatory)
true DBIFHCEGA vs {7 other header squares} vs {4 grammar squares} vs 200 random squares. For H1/H2
also 200 shuffled-FAED decoys under the true square (preserve letter frequencies). Report which
findings are historical-specific, which header-equivalent-shared (need independent validation),
which construction-inevitable. Do not force 16x16, do not privilege 23/16/7, do not assume unused
info is meaningful.
