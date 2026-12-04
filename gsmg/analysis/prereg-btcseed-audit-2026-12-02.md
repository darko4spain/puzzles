# Pre-registration — BTCSEED significance audit (2026-12-02)

Written BEFORE any scoring was computed. Scope: significance of the BTCSEED prefix under a
reconstruction of the discovery process. NO AES, no passwords, no key searches, no decoding
attempts on the 563-letter remainder, no new interpretation schemes.

## Part 0 — constraint reconciliation (documentation, not a test)

Document the exact index arithmetic of the certified full-period Bifid decrypt
(plaintext[i] = square[digits[i]][digits[570+i]], digits = interleaved row,col coordinates of
MID's 570 letters) and verify letter-by-letter that BTCSEED (positions 0–6, 0-based) satisfies
the forced even-position class constraint {B,C,D,E}, naming which MID letters feed each
output letter.

## Scoring system (fixed before any control is scored; BTCSEED NOT privileged)

- LEX-DICT: /usr/share/dict/words, A–Z only, uppercased, lengths 3–12, deduplicated.
- LEX-CRYPTO (fixed list, the compound token "BTCSEED" itself deliberately EXCLUDED;
  its parts are included so decoys can win with equal compounds):
  BTC XBT BITCOIN SEED SEEDS KEY KEYS PRIVATE PRIVATEKEY PUBLIC WALLET SATOSHI NAKAMOTO
  HASH SHA COIN COINS CRYPTO BLOCK CHAIN BLOCKCHAIN ADDRESS WIF PASS PASSWORD PHRASE
  PASSPHRASE MNEMONIC PRIZE WIN WON YINYANG YIN YANG PRIME PRIMES MATRIX GSMG SALPHASEION
  CAUSALITY ARCHITECT NEO TRINITY MORPHEUS ZION ORACLE CIPHER CODE DOOR ENTER FLOWER
  PLANTED HALVING LEDGER SECRET PUZZLE SOLVE REWARD
- **S1 (primary, "semantic prefix")**: length L of the longest prefix (L ≤ 24) of the output
  that segments COMPLETELY into tokens from LEX-DICT ∪ LEX-CRYPTO (DP, token length ≥ 3).
  True output expected: BTC+SEED → S1 = 7 (declared expectation, verified in run).
- **S2 (secondary, "anywhere salience")**: length of the longest LEX-CRYPTO term (length ≥ 4)
  appearing anywhere in the 570-letter output; 0 if none.
- **S3 (secondary, dict-anywhere)**: longest LEX-DICT word (length ≥ 7) anywhere; run only on
  the configuration-search families and a 50,000 subsample of family A1 (cost).

## Control families

- **A1 — square-order look-elsewhere (fixed configuration)**: the square depends ONLY on the
  9-symbol first-occurrence order π (fill K..Z, no J, is constant). Enumerate ALL 9! = 362,880
  orders on the TRUE MID under the TRUE configuration (full-period decrypt). S1 for all; S2 on
  a 50,000 random subsample + the true π. This exactly preserves "HEAD first-occurrence
  grammar" by enumerating its entire space.
- **A2 — MID decoys (fixed configuration)**: 2,000 multiset permutations of MID (preserves
  length + exact symbol frequencies; ROUND-41 found no order structure beyond marginals, so
  this is the matched null) × the TRUE square. S1, S2.
- **B — configuration search**: family C = {decrypt, encrypt} × periods {2,3,5,7,13,19,91,570}
  × square rules {HEAD first-occurrence, reversed first-occurrence, alphabetical a–i,
  HEAD frequency order (desc, ties alphabetical)} = 64 configs/object. Applied EQUALLY to the
  true MID and to 300 MID decoys. Per-object score = max S1 (and max S2) over the 64 configs.
  Significance under search = rank of true object's max among decoys' maxes.
- **F2 — unrelated authenticated material**: speech letters (phase32_speech.txt A–Z →
  (ord−65) mod 9 → a–i, first 570) and cosmic ciphertext bytes (mod 9 → a–i, first 570).
  Each scored under: (i) the 64-config family with its OWN first-occurrence square rule and
  HEAD's square; (ii) 1,000 sampled π squares at the true configuration. Purpose: does real
  non-MID material yield comparable semantic prefixes under the same procedures?

## Reported quantities

1. Fixed-configuration significance: P(S1 ≥ 7) and P(S2 ≥ 7) under A1 (exact, exhaustive)
   and A2 (empirical). Also where BTC+SEED-equivalent compounds rank.
2. Configuration-search significance: P(max-S1 over 64 configs ≥ 7) across the 300 B-decoys,
   and the true object's rank.
3. F2 comparison distributions.
4. Verdict statement distinguishing: mechanical reproducibility (already established),
   significance under fixed configuration, significance under configuration search. The
   look-elsewhere correction is LIMITED to the registered family; the true historical search
   (undocumented) may have been larger — stated as an explicit caveat, not estimated.

Decision language (registered): BTCSEED counts as "genuine evidence of an intended
intermediate" only if BOTH fixed-configuration probabilities are ≤ 1e-3 AND the
configuration-search exceedance across decoys is ≤ 1e-2 (rank 1 of ≥100 with margin);
otherwise "not statistically exceptional under the reconstructed discovery process" is the
reported verdict, with no alternative decoding scheme proposed.
