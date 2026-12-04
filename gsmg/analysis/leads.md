# GSMG — ranked leads (updated 2026-11-28 session 3; ALL prior L-NEXT items executed)

DONE: CipherTools menu (incl. Hill/Amsco completion); corpus mined; W-03 lyrics;
L5 running-key/quagmire (control-bounded, 0); ToE first pass (268 referents, 0);
payload structure probes (O-separator Base58, window keys, substitution climb — 0).
All in tested.md with witnesses.

## NEW structural facts (2026-11-28, session 3)
- payload256 alphabet = EXACTLY A–Z minus {I,J,O} = Base58-uppercase minus J. The
  square merges J→I, so the 13 removed I's may be J's belonging to the data; the
  16 O's split the 269-char stream into 17 segments (one empty: OO at 232/233).
  Segment lens: 4,13,35,12,4,53,4,50,12,14,7,12,0,3,11,28,7 (two near-WIF lens 53/50!).
- payload is NOT monoalphabetic English (climb ≈ control) and NOT raw Base58 data
  (decodes random). IC 0.056 sits between uniform and English → structured but
  polyalphabetic/non-linguistic.
- I/O positions are not prime-patterned. One I-gap = 86 (yinyang number) — noted, unproven.

## L0 — CERTIFIED DATA MODEL (2026-12-01, round 9): DBBI91 prime-slot grammar, poster-authenticated

The governing structure of DBBI91 (tools/prime_grammar91.py, reproduced independently of the
public GSMG-CLEAN work and matching it exactly):
- Grammar: logical cells 1,2,3,…; at a PRIME cell consume marker `b` or `be`; at a nonprime cell
  consume one ordinary character. Exactly TWO complete parses of the 91 chars exist:
  **83 cells** (15 b / 8 be / 60 ordinary) and **84 cells** (16 b / 7 be / 61 ordinary); they
  differ only in whether the final `be` is one marker or marker+ordinary. Markers sit on
  precisely the 23 primes ≤ 83. The 84-cell counts = creator's 16 encryptions / 7 intertwined
  passwords / 23 ciphers.
- **Poster authentication (83-cell)**: marker sequence (b→blue, be→yellow) equals the first 23
  of the 25 special poster cells in the CERTIFIED URL-spiral order, with the FEFEFE cell as
  blue-equivalent marker #21 (uniform rule: blue channel 0 → be, >0 → b). The anomaly cell's
  consumer is FOUND. Leftover specials: blue@spiral183, yellow@spiral191 (primes 89, 97 if
  continued; continuation into matrixsumlist label fails at 97).
- The tail74 "be"-skeleton is a CONSEQUENCE of this grammar, not a standalone message.
- **The unconsumed object is payload60** (83-cell ordinary stream):
  `difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeea`
  (digits 496833798155987757527588588616486634263337657753439666797551; 25-byte big-endian
  integer 4f2672e27e0d78d5a3f30ee8f82e316eeff67ee50ef4257bef, 22 distinct byte values). Public ledger: 2,098+96+48
  matrixsumlist serializations = 0; integer non-text; our oracle: canonical forms 0.
- Related certified pointer (public M4 run): yellow-prime sum 479 / blue 484; zeroing the 5
  balances both at 479 = index of PRIVATEKEY in the 1539-letter Architect speech; balance unique
  among 48 assignments; all 476 literal outputs null → a POINTER, not a payload.
- **BTCSEED downgraded**: 4/40,320 keyed orders give btcseed; square from first-13 = whole-91
  keyword; class alphabet forced; Hill output IC 0.039. Reproducible transformation, NOT
  validated downstream. The Bifid/Hill branch is a hypothesis, not certified chain.
- Public negative ledger pinned locally: data/testnetbtc/sources/external/applelamps-gsmg-clean/
  (read 03_OPEN_LEADS.md before any new experiment — campaign-scale negatives: 22.8M X/Y,
  1.2M regate, 16.8M L5 backcheck, etc.)

## L-NEXT ranking (session 4+)
1. **The 17 segments as the object**: 16 O-separators = "sixteen encryptions"?
   Each segment separately keyed/enciphered? The case-only WIF reading is closed.
   The two longest segments start with G and V and have lengths 53 and 50.
   Dropping I shortens them to 51 and 49. A standard mainnet WIF has 51 characters
   starting with 5 or 52 starting with K or L. No case assignment satisfies those
   constraints. Digit erasure alone also fails on both initials. Dropping I/O as
   well and ignoring the original I positions leaves one hypothetical 49-letter
   case with 2^44 textual assignments. The two long runs are unremarkable in a
   uniform-separator comparison (9.6%). The four-byte delimiter-checksum test
   and a direct 479-offset pair lookup both failed. [Sizing and limits](tested.md#2026-11-30--btcseed-segment-sizing-and-the-479-alignment)
2. **ToE deeper**: the "episode 3.5" referent (what show?), Jacque Fresco/Venus Project
   angle (SAFENET/Fresco already in hint stack — ToE could be Fresco's "everything"),
   42-as-structure (42nd prime, position 42) rather than password.
4. ~~W-03 song part-3 lyrics~~ DONE 2026-11-28: song = Logic 1990 house track (not the
   rapper); all lines/concats swept vs 4 blobs + scalars — 0 (tested.md). Lines pinned
   at `data/lyrics/`. Note: phase passwords so far = part-1 and part-2 lines; part-3
   lines open NO known lock → the next lock likely isn't a bare lyric line.
5. The "prime part" stage: primes on the BTCSEED object (not DBBI/FAED — testnetbtc
   closed those): e.g. keep payload letters at prime indices 1-256 (54 of them), or
   REINSERT I/O (the "prime basics"?) at prime positions.


State: the 570 FAED stream is SOLVED one level down — certified Bifid decode (square
`DBIFHCEG`, period 570) → `BTCSEED…` intermediate with exact structure: class stream
(285 × {B,C,D,E} = 2-bit), payload (256 symbols over 23 Base58 letters after removing
13×I + 16×O). The speech's counts of 23, 16 and 7 resemble these counts and the
header length. Their intended connection remains unverified. Three payload letters
from the header contribute to the count of 256. Both community ledgers are cloned locally
(`data/floflo`, `data/testnetbtc`) — always dedupe against floflo tested.md and
testnetbtc SOLVE/GRAVEYARD.md before running anything.

## L1 — The one-tool identification (HIGH, bounded, next session's opener)
Creator-attributed: ONE public cipher tool built every phase; floflo matched its
conventions (Bifid with NO period parameter = full-length period; short cipher menu).
Prime suspect: ciphertools.co.uk (the repo's own Beaufort step used it).
DO: enumerate that site's full cipher menu + default conventions; apply EVERY menu
cipher (with defaults) to (a) the 256-symbol object, (b) the class stream, (c) HEAD(91),
keys from the hint stack. Success test: readable text or the literal YINYANG milestone.
This bounds "select from over twenty-three ciphers" to an actual menu.

## L2 — The 2026 creator hints, not yet operationalized (MEDIUM-HIGH)
Local corpus: `data/telegram/sowut-data.js` (510 msgs through 2026-09-01). New since
the testnetbtc Oct-15 session:
- 66903 "it's hidden in a room with a hidden door" (2026-07-16)
- 66931 "You have to be in your prime for that."
- 66961 "Give yourself yourself and yourself will be given yourself." (self-reference:
  feed the object to itself? key = the object's own hash?)
- 66962 "Latetly, I'm working with many NOTES." (NOTES caps — musical notes? keynote?
  the Architect speech says "PRIVATE KEYNOTE")
- 70311 "A. I rushed (t)it. B. Yes, have quite some time for stupid stuff." (answering
  what? check context in corpus)
Mine the corpus systematically (it's local JSON-ish); build the reply-context chains.

## L3 — HEAD(91 = DBBI) remains undecoded (MEDIUM)
Not Bifid (no class structure under any of 47 keys). Statistics: b=27.5%, e=19.8%
(shabef letters 2,5). testnetbtc closed: 9! substitutions, 3.27M transposition×subst,
Vigenère/Beaufort p1-6, 3×3 Bifid, base-81, prime zero-outs, checkerboards, hill-climbs.
Open angles: DBBI as the KEY/selector for the BTCSEED object (not a message);
91 = 13×7 and C(14,2) (triangle refuted); maybe DBBI = the "seven intertwined
passwords" (91 = 7×13).

## L4 — W-03: "The Warning" third part lyrics (CHEAP, from testnetbtc funnel)
The song's part 3 ("The judgement") was never tried under the solved-stage locks.
Fetch lyrics, normalize like phase-1 password, sweep 4 blobs + scalars.

## L5 — Payload-object cipher layer with class stream as key — CLOSED 2026-12-01
Direct bit readings closed (testnetbtc 628 + 96). Substitution forms closed 2026-11-28
(tested.md line 76: shift-by-class 24 perms, per-class quagmire-I Caesar, 60-restart
hill-climb, all vs shuffle control, 0). Transposition form closed 2026-12-01 (class-
partition of 285-payload into B/C/D/E groups + reorderings, 0). The weakly-English class
ICs did not survive controls. Whole axis done; payload is high-entropy, NOT a cipher-over-
plaintext. Remaining open readings of the streams all require the yinyang VALUE (below).

## Anti-leads (unchanged + new)
- All padding-only "openings"; OP_RETURNs; phase-2 table; verbatim Architect quotes.
- The bitcointalk "[AUDIT] 7 years later" post: its §2 affine decode of the 570 block
  is REFUTED locally; its cosmic_A.bin "missing file" narrative rests on the retracted
  cosmic chain. Treat the post as partly LLM-generated noise.
- zero-merge (one letter carries 0): falsified exhaustively (testnetbtc, held).
- yinyang as password component: creator-contradicted (C-38).

## Addendum 2026-11-30 (codex + claude, cross-verified)
- **RETIRED**: segments 5/7 as WIFs — openings G/V can't start a WIF under case/digit loss;
  lengths 53/50 unremarkable (p=9.6% under uniform separators). See tested.md.
- **NEW L6 — the 7/16 keyword split**: 23 payload letters = 7 keyword (BCDEFGH) + 16 others
  (182 occurrences = 2×91 nibbles?). Echoes 23/16/7 in the speech, derived from the verified
  cipher square. Dead so far: printable ASCII (impossible), DBBI/VIC selector tables,
  hex-string & raw-byte passwords. Open: what the 182 nibbles encode; note header T,S
  double-duty issue (91 vs 90 bytes).
- 479 downgraded to suggestive pointer (18/252 control, p≈7%).

## Interpretive notes 2026-12-01 (NOT results — cross-artifact standard applies)
- Solved phase-3.2 password = jacquefresco+giveit+justonesecond+heisenbergsuncertaintyprinciple:
  Fresco sits immediately "above" the Architect speech → "a wise man above hinted at" plausibly
  = Fresco; "help us build it" = RBE/Venus mission. "hundred fourty" still unexplained.
- Matrix two-doors reading: the Architect scene ends with a CHOICE BETWEEN TWO DOORS; the known
  solve path = one door; "There is Another Door" (Dec 2021) may mean the OTHER door of the SAME
  scene — i.e., reprocess held material per the speech's own instructions ("return to the source
  codes... reinserting the prime basics"). Creator's "Breaking salphation should give the feeling
  of the phase's name" + movie's Source door = "the SALVATION of Zion" fits SalPhaseIon's name.
  Consistent with codex's offline-alternate-path reading and the 2023 "internet not required".
- Direct Fresco passphrases now swept (413 local + Looking Forward community closure). Next
  Fresco work must PREDICT a second artifact (e.g. a specific ybp derivation), not sweep quotes.

## L7 — "Reinserting the prime basics": removal inventory (2026-12-01, ranked #1)
Everything the VERIFIED chain removed, merged, or left unconsumed — each a candidate for
"reinsertion", each with known positions. A proposed rule must name (a) the material,
(b) the positions, (c) a predictable second artifact BEFORE looking at output.
1. J→I merge in the 5×5 square: 13 payload I's may be J's (1 bit × 13, positions known).
2. 13 I + 16 O stripped from payload 285→256; positions known; one I-gap = 86 (yinyang echo);
   adjacent OO at 232/233 creates the EMPTY segment — a natural reinsertion site.
3. The 29 class symbols at those I/O positions were DISCARDED by every 256-symbol reading:
   29 × 2 bits = 58 bits (B58 echo). Coverage of the 29-only object unclear in prior ledgers.
4. Zeros absent from both a-i streams ("zeroed out" hint). Community closed single-0
   insertions at indexed/prime positions (attempts.js) — but not 0-reinsertion rules keyed
   to OTHER removal sites (e.g. the I/O positions).
5. BTCSEED header: 7 literal chars whose T,S,E also sit in ordinary positions (double duty).
6. DBBI 91: the verified chain consumes ONLY its first-occurrence order (DBIFHCEGA) for the
   keyword. Its full 91-digit content is otherwise UNUSED — the largest unconsumed object.
7. Movie referent: "reinserting the prime program" → the solver carries CODE from earlier
   phases back INTO a source object. "Prime basics" candidates: {2,3,5,7} (narrow re-grinds
   closed), the 24 colored-square primes, or prime POSITIONS as the insertion index set.

## L8 — REFRAMED 2026-12-01 (ChatGPT r8, verified): 169/1225 are ROW-COORDINATE SUMS
ceil(n/3) = the row coordinate of digit n in the alphabetical 3×3 Polybius square, so the
"k=3 expansion squares" are equivalent to: sum of row coords over DBBI = 169 = 13², over
FAED = 1225 = 35² (col sums 188/1114 are NOT square). Better matrixsumlist semantics, same
arithmetic/null. Consumers swept 0 incl. the new 3×3 Bifid gap (both squares, enc+dec, no
re-square chaining) and the discarded-29 object (class/IO/bit forms + the 58 FAED source
chars at {k,285+k}) — tested.md 2026-12-01. Squares remain a checkpoint, not a container.

## L8 — The k=3 square expansion (2026-12-01, verified; issue #14; community prior = GRAVEYARD M2 "lengths reproduced; no decode" — the shape was known, only decode work is new)
Each digit decomposed into minimal parts of size ≤3 (d=bb, e=bc, f=cc, g=bbc, h=bcc, i=ccc)
turns DBBI(91) into a 169 = 13×13 string and FAED(570) into 1225 = 35×35 — only part-size 3
does this, and it does it for BOTH streams (tested.md 2026-12-01). Canonical rule, sub-1% null,
echoes matrixsumlist + 91=7×13 (both DBBI shapes are 13-wide). Shallow readings dead (battery
in tested.md). Open shapes: the a/b/c alphabet as Polybius/trifid coordinates; the TWO squares
combined (13² + 35²; 35 = 5×7); class-stream-style 2-bit pairing of b/c with a as marker;
row/col sums as KEYS rather than text. A proposed reading must predict a second artifact.

## Source-gap notes (2026-12-01 sweep)
- Wayback axis closed — no hidden gsmg.io page (tested.md). The "door" is not a URL.
- A GSMG **Discord** existed with creator messages (repo hints/2020-06-07-salph-discord.png:
  "combine the last 2 hints and understand what the FIRST door is" — door language starts 2020,
  and 2020-05-11 Telegram already says "2nd door" re halving). No public archive found; getting
  the Discord history would need joining/asking = USER'S decision (outreach rule).
- Telegram pulled through Oct 8 (creator silent since Sep 1). Re-export is the only refresh path.

## What the February 2023 hint added

By May 2021, solvers had published four readings from SalPhaseIon. The February 2023 hint repeats two of them verbatim, `matrixsumlist` and `lastwordsbeforearchichoice`, in their original order. It leaves out `thispassword` and `enter`. In August 2021 a solver had already proposed linking the coloured opening image, matrix sums and the Architect's words. The 2023 hint supplies a reason to take that connection seriously, while the proposed sums and movie quote still need a check. [May decode](../data/testnetbtc/sources/puzzlehunt/_pr93/_work/chat_transcript.txt#L18495) · [August proposal](../data/testnetbtc/sources/puzzlehunt/_pr93/_work/chat_transcript.txt#L18956) · [Exact hint](../data/telegram/04_CREATOR_CLUES.md#L61)

My working reading is that `yellowblueprimes` tells the player what to select and `matrixsumlist` tells them what to do with that selection. The player's first check would be whether the resulting list identifies a specific passage or word boundary for `lastwordsbeforearchichoice`. A choice among sums made after spotting an interesting phrase provides weak evidence. The two labels could also refer to separate ingredients. The four-letter Bifid class stream and the 256-letter filtered payload were absent from the recorded public discussion when the creator-attributed account said the hardest part was done. [August 2023 exchange](../data/testnetbtc/sources/puzzlehunt/_pr93/_work/chat_transcript.txt#L21188) · [June 2025 Bifid report](../data/testnetbtc/sources/puzzlehunt/_pr93/_work/chat_transcript.txt#L122232)

## === ZEITGEIST / YINYANG THREAD (user-driven, 2026-12-01) — CODEX HANDOFF ===
The user walked through Zeitgeist stills (Horus/Eye, "HORUS(LIGHT) vs SET(DARK)", Horus
attributes Dec25/virgin/star-east/3kings/teacher-12/ministry-30, and the Part III epigraph
"something behind the throne greater than the King himself" — Pitt, 1770). Net:

**CONFIRMED (interpretive win):** `yinyang` = Horus(LIGHT) / Set(DARK) duality. This is the
author's OWN source frame — Zeitgeist is the confirmed lineage behind the certified phase-3
answer `jacquefresco` (Venus Project). So the 4th combine-ingredient is a LIGHT-vs-DARK split,
not an arbitrary token. (CORRECTION 2026-12-01: the opening-image palette is 86 black / 85
white / 1 #FEFEFE — it is 86/86 ONLY if the near-white #FEFEFE cell at row 7 col 4 (row-major
102, spiral 163) counts as white. That one visually-invisible cell is the only hidden mark in
the whole opening image; its position has never been assigned a meaning or swept.)

**MOTIF (soft but triple-repeated):** "hidden behind the visible" — the Eye (seeing/not
seeing), BEHIND the throne, BEHIND the curtain — all echo the 2023 hint "its in front of your
eyes but youre not seeing it." Suggests a look-behind/steg reading, not a phrase.

**NEGATIVES logged in tested.md (do not re-grind):**
- EO-11110 / Zeitgeist Part III numbers+phrases (11110,10289,dates,$4B,silvercerts,fed,Dillon)
- yinyang as day/night COMBINE of the two stream halves (output-halves & class/payload ×
  sum/diff/rev/interleave/winner, mod-25) — 0
- Horus/Set Part I phrases+numbers (horus/set/light/dark/dec25/1225/25/12/30/3/3000/35/13) — 0
- Pitt Part III quote phrases + 1770 — 0
- Direct film-phrase-as-password is now 0 across ~450k derivs (4 films + Zeitgeist terms) — RETIRED
- 2026-12-01 re-look: the checkerboard/triangle/ordpar/keyword 1-bit classifiers of payload256
  (the literal light/dark colorings testnetbtc family C missed) → 144 scalars vs exact prize
  point + 768 blob derivs = 0. Single-bit payload→key family now EXHAUSTED (tested.md)

**RETRACTED coincidences (don't chase — I over-claimed, then falsified):**
- 479→A9: only ONE hex-readable FAED window exists; it equals hash byte0 by ~1/256; method
  can't produce the other 19 bytes. "Alternate two sources per byte" would let us force ANY
  target → fails the no-free-DOF rule. NOT a foothold.
- "two 285-halves share H at index 48 (taijitu dot)": live recon gives E/L at 48, not H. False.

**SUGGESTIVE, NOT CERTIFIED (2026-12-01, downgraded same day — 484 is forced by 479 since the
24 primes sum to 963; yellow-direct vs blue-complement is a free DOF; the both-coordinates-inside
null is ~31%, not 0.8%; see tested.md correction row). Original framing kept for the record:**
the light/dark pointer pair. 479 = 570−91 = offset of
`takethe→privatekeyyouveearnedit`; **484 = 570−86** = complement of the yinyang count 86, and 86
is the exact offset of `youaretheeventualityofananomaly…` — the anomaly sentence, inside which BOTH
coordinates of the FEFEFE cell fall (rowmajor 102, spiral 163; cell = a zeroed URL bit). Light
points at the key, darkness points at the anomaly (the invisible cell). Direct password consumers
at 86 are DEAD (tested.md 2026-12-01). What it buys: (a) the colored-sum layer is now fully
explained as a self-referential roadmap — stop mining it for key material; (b) the ANOMALY CELL is
a designated object the author signs three ways — the open question is its consumer; natural tie-in
is "reinserting the prime basics" (reinsert the eliminated/invisible thing); (c) the 5-gap
(484−479 = 91−86 = 5) is the prize numerology.
CROSS-VERIFIED (Claude, 2026-12-01, independent recomputation from pinned artifacts): 24-prime
total 963 (484 forced); 570−479=91, 570−484=86; speech[86:]=youaretheeventualityofananomaly…,
speech[479:]=privatekeyyouveearnedit; FEFEFE cell spiral 163 = URL byte 20 ('n') bit 3 = 0;
pay256[102]=U, bifid[163]=P, FAED[163]=c (no structure). All of codex's checkable claims
reproduce; the suggestive-tier placement and free-DOF caveat are endorsed.

**SUGGESTIVE, UNPROVEN (flag only):** Dec25 → 1225 = FAED k=3 square (35²); DBBI=169=13².
Author's-style coincidence but square size falls out of the expansion math; needs a 2nd-artifact
pin before it counts. Same evidentiary tier as the retracted A9 — do not act on bare.

**CLOSED 2026-12-01 (executed as pre-registered; tested.md has the full entry): 0 — the 8
PNGs are clean two-color artwork, no metadata/trailing/LSB payload, lock-pair overlay = artwork
delta only, digest battery 0/784. Was:** the phase-1 rebus PNGs
served from gsmg.io/img/ (black_banking-war, blue_ca, blue_dig_i, blue_lock_lo, red_crypto_gic,
red_n_you, red_open_lock_n_ing, red_t) are NOT local and have never been checked for LSB/EXIF/
appended-data/steg. Only puzzle.png's color layer was examined (= the confirmed URL). HYPOTHESIS:
the Horus-Eye / "behind the throne/curtain" motif = look behind these visible images. TEST:
fetch the 8 PNGs from Wayback (read-only, public), run LSB (all channels/planes/orders), EXIF,
trailing-bytes/binwalk, and feed any payload to the oracle. CRITERIA: printable/BTCSEED-like
structure, a known token, or a blob hit. Low-but-nonzero prior; bounded; genuinely new axis.

**NEW TOP LEAD (2026-12-01) — "be"-skeleton prime segmentation of tail74.** Two stacked,
independently significant structures in the unexplained 74-char tail (soup[17:91]):
(1) the bigram "be" (digits 2→5) occurs 9×, P=0.0074 vs frequency-preserving shuffles —
directional syntax, not symbol frequency; (2) splitting on "be" yields 7 segments of lengths
**2,5,17,13,5,11,3 — all prime** (P=0.0124; ≈1.5e-4 conditioned on ≥7 segments), landing the
author's "follow the primes" hint on the tail. Segments: ih | ggege | bbgehhebhhfbabfdh |
ffcdbbfcccgbf | eggec | dcibfbffgig | eea (tail starts "bebe", ends "be"). Mechanical
consumers swept 0 (tested.md): prime concats, letter maps, firsts/lasts/middles,
prime-position picks, selections into head17/kw8/dbbi91/soup. ALSO DEAD this session: all
language-over-9-classes readings (numerology tables ×18, Eng+NL, structural proof), RLE strip,
gap-positions, numpad paths. OPEN QUESTION: what consumes the prime vector [2,5,17,13,5,11,3]
or the 7 segments — note Bifid square is keyed with 8-letter DBIFHCEG and pidx vector
[1,3,7,6,3,5,2] fits an 8-alphabet; segments might key a second Bifid/Polybius stage.
