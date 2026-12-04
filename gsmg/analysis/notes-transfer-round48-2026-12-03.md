# ROUND-48 — Rickroll-convention transfer to GSMG (2026-12-03)

Written BEFORE running tools/round48_transfer.py. No AES, no passwords, no key searches.
Reference implementation: the recovered April-1-2019 puzzle (notes-rickroll-recovery-2026-12-03.md),
authenticated creator material.

## Part A — exact Rickroll data-flow (reconstruction, no hypothesis)
Account for every character of both blobs: fragment boundaries (by index), how boundaries are
recognizable (charset-class transitions / explicit delimiters), removal vs zeroing, join order,
length validation, and the dual role of the BASE64 tag. Pure computation on pinned blobs.

## Part B — pre-registered transfer predictions (bar p <= 0.01, controls stated)

- P1 (charset-class delimiters): in Rickroll, payload/hint boundaries are charset transitions.
  GSMG analogue: in bifid_full (570), fill letters K–Z are a distinct charset class (odd positions
  only, inevitable). PREDICTION: if fills are delimiters, the lengths of pure a–i runs between
  them hit authenticated checkpoint constants above chance. Statistic: count of segment lengths in
  T = {7,15,16,23,25,60,73,83,84,91,169,253,256,285,479,484,490,497} (R47 set + 253/256/285,
  frozen now). Controls: 200 shuffles of FAED's 562 free letters (8 pins fixed) decoded under the
  true square. Also report fill-position stability across the 8 header squares (shared vs
  representation-specific).
- P2 (binary payload channel): Rickroll payloads were binary→ASCII; GSMG's 'enter' token (a/b=0/1,
  certified R13) proves the creator reused bit-embedding in GSMG proper. The restricted channel
  E-stream (285 symbols over B/C/D/E = 2 bits each, designer-free capacity per R43) is the only
  GSMG channel shaped like that. PREDICTION: if it carries ASCII, some symbol→2-bit map yields
  printable text. Test: all 24 bijections BCDE→{00,01,10,11}, bit offsets 0..7, statistic = longest
  printable-ASCII run (bytes) anywhere; controls: 200 E-stream shuffles, same max over maps/offsets.
- P3 (instruction word at the bottom): Rickroll placed an encoded operation word ('esrever') at
  the END of a fragment. PREDICTION: an a–i-spellable word (forward or reversed) sits at the tail
  of HEAD(dbbi91), payload60, FAED, or bifid_full's a–i projection. Test: dictionary of
  /usr/share/dict/words filtered to a–i-only, len>=4, full scan + tails verbatim; null: 200
  shuffles, count of len>=5 hits (len-4 words are common by chance in 9-letter alphabet).
- P4 (marker-choice side channel, descriptive): the b/be choice at the 23 prime slots of the
  certified DBBI parse is a free 23-bit channel (Rickroll: instruction markers embedded in data).
  Compute both polarities as integers and as bit patterns; report ONLY exact checkpoint matches;
  no significance claim without a null (the prime-pattern null already failed at p=0.082, R44).

## Part C — positional inventory (no hypothesis)
payload60 extracted with exact dbbi.txt indices from the certified 83-cell parse; token offsets
(matrixsumlist, lastwordsbeforearchichoice, thispassword, enter context) in phase32_speech.txt;
BTCSEED-as-tag reading restated against the Rickroll tag convention (tag fragment = head).

Deletion vs zeroing: Rickroll demonstrably DELETES contiguous hint segments (fragments survive
and are concatenated); C-25 says "zeroed out". Both recorded; no rule invented beyond evidence.

## RESULTS (run 2026-12-03, tools/round48_transfer.py)

### Part A — exact data-flow (constructive, final)
blob1 (4096b→512 ASCII, read REVERSED): [0,376) payload bits | [376,419) caesar+3 hint (43c) |
[419,512) plain hint, '|'-delimited (93c). blob2 (1272b→159 ASCII): [0,152) payload bits |
[152,159) instruction 'hvuhyhu'→'esrever'. Deletion of contiguous hint segments (nothing zeroed);
join = blob2-frag REVERSED + blob1-frag forward = reverse of posting order, anchored by the tag.
Q1: boundaries = charset-class transitions + one explicit '|'. Q2: hints removed after container
decode, before payload decode. Q3: surviving fragments are exactly the mod-8==0 segments (376,152);
joined b64 len 60 valid → 43-byte URL. Q4: join order fixed by tag, not physical order; one
fragment carries its own pre-instruction (reverse). Q5: BASE64 = instruction + verification marker
+ order anchor simultaneously.

### Transfer predictions — ALL NEGATIVE
- P1 fill-letter delimiters: 183 fills (true square), positions NOT invariant across the 8 header
  squares (174 shared / 203 union → representation-dependent, fails the R44 invariance bar);
  segment lengths hit checkpoints 8× (all len-7), controls P(M>=8)=0.175. DEAD.
- P2 E-stream as binary→ASCII: best printable run 7 bytes over all 24 maps × offsets × both
  directions; controls P(>=7)=0.990 — the real stream is at the BOTTOM of the null. DEAD
  (restricted channel is not ASCII under any BCDE↔2-bit map).
- P3 instruction-word-at-the-bottom: a–i dictionary (325 words ≥4). Tails of HEAD/payload60/FAED/
  output-projection contain nothing word-like; whole-object ≥5 hits = 5 junk words (bahai, ahead,
  heidi, bedad, beice), null 8/200 ≥ that on a single 570-char string (real had 1308 chars of
  opportunity → weaker than null). DEAD.
- P4 b/be 23-bit side channel: 00001000110000100110011; be=1 → 287027, be=0 → 8101580; no
  checkpoint hits. Nothing.

### Constructive objects that DO stand
- payload60, exact and positional (unique parse — the 83-cell parse is UNIQUE, 1/1, sharper than
  the earlier "2 parses incl. 84-cell" phrasing):
  difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeea
  at dbbi indices [0,3,5,7,8,9,12,14,15,16,18,20,21,22,25,26,27,28,29,32,34,35,36,37,38,40,41,42,
  44,46,47,48,51,52,53,54,55,57,58,59,60,61,63,66,67,68,69,70,73,74,75,77,79,80,81,82,83,86,87,88].
- The ONLY structural Rickroll analogue in GSMG with certified status remains: b/be marker
  skeleton = removable hint class, payload60 = surviving fragment ("remove the correct hint to
  proceed"); 'enter' a/b binary (R13) = bit-embedding precedent; BTCSEED = in-band tag (R46).
  Both HEAD and MID are charset-UNIFORM (pure a–i): the charset-transition boundary mechanism
  that defines Rickroll fragments has no carrier in GSMG except the b/be grammar itself.
- Deletion vs zeroing: the reference implementation DELETES hints; C-25 says "zeroed out" —
  recorded as a sharpened tension (possibly different doors/mechanisms), still unresolved.
- Token inventory: phase32_speech contains returntothesourcecodes@1010, privatekey@479/1238 only;
  matrixsumlist / lastwordsbeforearchichoice / thispassword / enter are NOT in the speech (they
  live in the SalPhaseIon page/CLUES corpus).
NET: the interspersed-fragments architecture (HEAD/MID as complementary payload + hints beyond
the certified b/be skeleton) is tested and unsupported; payload60 stays the sole unconsumed
fragment, now with exact coordinates.
