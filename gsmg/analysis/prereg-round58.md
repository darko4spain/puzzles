# ROUND-58 pre-registration — three conceptual models and their discriminators (2026-12-04)

Assignment: independent conceptual reassessment; no large sweeps; at most three models,
each with one discriminating experiment. All three experiments below are bounded and use
only certified constants (no fitted parameters). Criteria fixed before running.

## M1 — Transcript model (FAED is an OUTPUT, not an input)

Claim: FAED is a deterministic re-transcription of already-solved material under a certified
house encoder; the Round-10 partition pairs FAED's 10 blocks with the 6 zero-class speech
spans of speech[479:1539] (570 letters each side). "Zeroed out" = the digit 0 is absent from
the a–i alphabet.

Experiment E1: per-span and whole-object, both directions, VIC straddling checkerboard
(certified board FUBCDORA.LETHINGKYMVPS.JQZXW, digits 1,4):
 (a) speech-span letters → VIC digits (full, and with 0s deleted) vs FAED block digits (a=1..i=9);
 (b) FAED block digits → VIC letters vs speech-span letters.
Success = exact string equality of any full span or the whole 570-object. Anything less is a
negative (report agreement stats for the record, no fuzzy acceptance).

## M2 — Representation model (BTCSEED labels key material; consumer = exposed pubkey)

Claim: the Bifid image of FAED is key material, named by its 7-letter header; the intended
verifier is the exposed prize pubkey, optionally through the certified EC-neighbor layer
(half / double / ±G).

Experiment E2: base scalars (big-endian integers, mod n, plus byte/digit reversal):
 - payload256 (23-letter stream) as base-23 int, alphabet in (i) alphabetical and (ii) square
   (DBIFHCEG..) first-occurrence order; fwd+rev → 4
 - payload269 (with I/O) base-25 alphabetical fwd+rev → 2
 - class285 base-4, orders BCDE (alphabetical) and DBCE (square position); fwd+rev → 4
 - payload60 int10, DBBI91 int10, FAED570 int10, bifid570-as-A1Z26 concat int → 4
For each scalar k test addresses (compressed+uncompressed) of {k, k+1, k−1, 2k, k·inv2, n−k}
against the prize address 1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe (and SECOND
17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa). ≈14 scalars × 6 relations × 2 encodings.
Success = exact address match. Disjointness: prior class-stream run tested truncated 256-bit
windows, exact k only (tested.md 2026-11-28); full-width ints and neighbor relations are new.

## M3 — Roadmap-as-recipe model (creator-ordered 2023 list is the literal solve sequence)

Claim: after yellowblueprimes (certified DBBI structure), the next act is literally
matrixsumlist on the certified Round-10 partition of FAED; its sum list is password material
for the next container ("lastwordsbeforearchichoice" slot).

Experiment E3: the certified Round-10 lists, never before hashed (Rounds 10/47 ran under
no-password protocols; grep witnesses no prior candidate files contain them):
 - zero-class digit sums [53,111,144,231,321,364,411,464,468,512] (fwd, rev)
 - zero-class block lengths [11,23,29,47,61,67,73,79,83,97] (fwd, rev)
 - FAED boundaries [0,11,34,63,110,171,238,311,390,473,570]
 - blue-class sums list (as computed by prime_partition_1060.py), fwd, rev
 - scalar milestones: 490497 73 joins, 1060, 3079 combinations (bounded, listed in runner)
Serializations: digits concatenated bare, comma-joined, space-joined (house convention is
bare concat; the two separator forms guard a cheap miss). Oracle `--sweep` derivations (raw +
sha256-hex × md5/sha256) against the 4 containers (salph joined, salph line1, cosmic duality,
p32 trailing). Success = oracle hit (valid padding + printable). Expected ≤ ~60 candidates.

Stop rule: these three experiments only; negatives close the discriminators, not the models'
conceptual content; no parameter escalation in this round.
