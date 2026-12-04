# ROUND-43 — Encoder-side study of the full-period a–i Bifid construction (2026-12-02)

Written BEFORE running the study script. Entirely synthetic: the script reads NO GSMG data
(only /usr/share/dict/words and the fixed 58-term crypto lexicon from ROUND-42). No decoding
of the 563-letter remainder, no AES/passwords/keys, no fitting synthetics to GSMG output.

Construction under study (the provisionally frozen historical configuration):
input = n-letter stream over {a..i} (n even, canonical n=570); square = permutation of the 9
symbols in cells 0..8 of a 5x5 Polybius square, fixed fill K..Z (no J); full-period Bifid
DECRYPT: D = interleaved (row,col) of the input letters; out[i] = square[D[i]][D[n+i]].

## Registered claims to verify (derived on paper first)

- C1 (decomposition): full-period decrypt == 285 INDEPENDENT digraph substitutions on input
  pairs (k, n/2+k): out[2k] = sq[r_k][r_{n/2+k}], out[2k+1] = sq[c_k][c_{n/2+k}].
- C2 (inevitable fingerprints, any square, any input): even outputs confined to the 2x2
  corner {sq[0],sq[1],sq[5],sq[6]}; fill letters K..Z odd-positions-only; J never occurs.
  Parity nuance: the fingerprint requires an EVEN period; odd periods destroy it.
- C3 (image): exactly 81 of the 4x25 (even,odd) digraphs are representable; the 19 forbidden
  ones are {even row-part=1 & odd row-part=4} ∪ {even col-part=1 & odd col-part=4}.
- C4 (capacity): bijection; log2(81)≈6.34 bits/pair; 570-stream total 570·log2(9)≈1806.9 bits
  ≈225.9 B. Even channel exactly 2 bits/pair designer-free. Compute H(E),H(O),I(E;O) under
  uniform input; inevitable even-letter skew {25,20,20,16}/81; fill fraction at odds.
- C5 (header locality + global ripple): a length-7 header constrains ONLY input positions
  0..3 and n/2..n/2+3 (row-only for the last pair); but spelling it forces the square's corner
  set = the header's even letters, hence ALL even outputs of the whole stream are confined to
  that 4-set — long natural-language output is impossible by construction.
- C6 (designer workflow): header + payload is one deterministic ENCRYPT pass, no search:
  pick square placing the header's even letters in the corner, write output = header + base-81
  payload digraphs, invert. Demo: header DECODED + 200 random payload bytes, exact round-trip.
- C7 (header class statistics): fraction of dictionary words (len 5–8) and of the 58 crypto
  terms that are representable headers (no J; even-indexed letters ⊆ {A..I}, ≤4 distinct;
  then full placement satisfiability).
- C8 (planted-header square multiplicity): for synthetic streams with a planted 7-letter
  header (4 distinct evens, analog class to the ROUND-42 finding), count how many of the
  9! = 362,880 squares spell the header. Registered question: is the multiplicity ~8?

Outputs: mathematical properties reported separately from design interpretation.
