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

**ROUND-65 HISTORICAL FORENSICS UPDATE (2026-12-07 — see [round65-historical-artifact-recovery.md](round65-historical-artifact-recovery.md)):**
- **CLOSED (with legacy-server boundary): Decentraland earlier-scene hunt.** Estate `#955` (`(-41,-17)`, `(-41,-16)`) was purchased `2019-05-28` (45 days post-BTC funding), labeled `2019-05-29` with empty `ipns`, had its `2019-06-07` Atlas/Marketplace `updatedAt` fully explained by an unrelated third-party `ERC721Bid.cancelBid` in block `7914053`, and has strictly 1 Catalyst deployment (`2020-02-20T15:12:16Z`, compiled with `decentraland-ecs@6.4.4` published `2020-01-14`, byte-identical to local baseline). Legacy 2019 `content.decentraland.org` is offline/unarchived.
- **EPISTEMIC DOWNGRADE / CORRECTION:** Do **not** treat "Yin Yang is inside Cosmic Duality" as verified fact — solver `#39233` (*"after decoding an AES ciphertext?"*) was edited 4 months after Jrk's `#39237` reply (`2025-08-26`), and `#10769` is a solver message quoting `#9599` (not a creator message). Also `PT #5960` explicitly disclaims `"fourty"` as a spelling typo (*"Ancient spelling 😅. One of the many many typos."*), closing `104/FEFEFE` typo-numerology.
- **REINFORCED STANDING LEAD (`p32_trailing` under April 2019 closed-world materials):** `PT #881` (`2019-05-18`, 10 days before Decentraland Estate purchase) asserts full solvability without 2020 hints, and `PT #8569` (`2023-06-10`) confirms `p32_trailing` is genuinely unfinished and is **not** the hint for `SalPhaseIon`. Furthermore, Wayback `2019-04-28` `app.js` confirms `#FEFEFE` at `(7,4)` was already present in the raw `350×350` `follow_the_white_rabbit.png` hosted on `gsmg.io/puzzle` (while the `SalPhaseIon` entry text existed only on the Telegram poster `puzzle.png`). Priority remains genuinely unconsumed April 2019 objects (`p32_trailing`, `#FEFEFE`, yellow/blue cells, speech `23/16/7` / `source codes` / `prime basics`).

**ROUND-66 CREATOR GRAMMAR & `p32_trailing` DIAGNOSIS (2026-12-07 — see [round66-creator-grammar.md](round66-creator-grammar.md), [creator-conventions.tsv](creator-conventions.tsv), [original-representations.tsv](original-representations.tsv), [creator-evidence-integrity.tsv](creator-evidence-integrity.tsv)):**
- **KEY GRAMMAR DISCOVERY (LOSO):** Every solved OpenSSL container (`ENV-phase2/3/32`) has explicit inline format, assembly, and cipher tags (`/(aaa, connected enf)`, `--> parts 1..7`, `"ciphered with..."`), whereas **`p32_trailing` has ZERO inline tags**. Non-AES encodings are one-off per stage (unpredictable under LOSO). This strongly favors **H1 (Cross-Branch / Endgame Vault)** — `p32_trailing` takes a pre-formatted/exact key produced elsewhere (noting its identical `96 B` / `80 B` ct geometry to `salph_inner`) — ahead of **H2 (April 2019 closed-world delayed-consumption key)** and **H3 (non-standard KDF/split-key pairing)**.
- **CLOSED / DOWNGRADED SUB-LEADS:** (a) Raw 2019 HTML pages (`theseedisplanted`, `choiceisanillusion`) carried dynamic Laravel CSRF tokens and cannot be deterministic hash inputs; (b) `"source codes"` has 0 external creator definitions in `PT`/`CG`; (c) VIC `"half and better half"` is strongly explained as Jrk's spouse/halving reward commentary (`CG #42353`, `PT #3902`, `#39241`, `#60324`), not a direct cipher instruction for `p32_trailing`.
- **VERIFIED ANCHOR + CAVEAT:** `PT #881` is 100% pre-edit verified via unedited twin `CG #32044` (`2019-05-18T16:31:49Z`); however, `p32_trailing`'s April 2019 presence is retrospectively reconstructed (earliest verbatim quote `2020-05-09` `PT #3806`, earliest Wayback `ENV-phase3` `2020-11-12`). Zero speculative experiments executed per Track E.

**ROUND-67 FRESCO SEMANTIC INTENT & ROUND-66 EPISTEMIC CORRECTIONS (2026-12-07 — see [round67-fresco-semantic-intent.md](round67-fresco-semantic-intent.md)):**
- **FRESCO REUSE CLASSIFICATION (CONTEXTUAL / STRUCTURAL, NOT SWEEP-BASED):** On primary-source textual, structural, and creator-testimony grounds (`PT-phase3` Riddle 1 `choice` vs. `future` fit; *The Best That Money Can't Buy* Ch. 1 monetary critique; absence of riddle/blank/format tags on `"wiseman above"` in `PT-phase32`; `PT #26875`; `CG #67741`), Fresco's second reference is classified primarily as **thematic/ideological commentary** linking Chapter 1's non-monetary thesis to GSMG's mission (`"help us build it"`), rather than a confirmed operational cipher key.
- **OPEN ANOMALY (`"worth hundred fourty of the investment"`):** Jrk dismissed only the spelling `fourty` (and `104`/`FEFEFE`) in `PT #5960`, **never** the number `140` itself. Note also that **0** prior local scripts tested page 140 of Fresco's book (`2002` ~164 pp. vs. `2018` 8th ed. 224 pp.) — all local `page140` scripts tested Witteveen's *The Heart of Sufism* (1999). However, without an edition-specific creator pointer, no book-page indexing is authorized.
- **ROUND-66 EPISTEMIC CORRECTIONS (TRACK E):** (1) Missing inline tags before `p32_trailing` also admit endgame escalation, default lowercase/no-space formatting, or `"brute forcing might be required"`, not solely cross-stage preformatted keys; (2) Laravel CSRF `_token` excludes hashing **raw dynamic HTML responses** only, **not** deterministic static website elements (HTML comments, routes, field names, static JS/CSS, static `<h1>` headings); (3) failed literal Fresco passphrase sweeps (`~29,360` work candidates) reject direct KDF passphrases only, not Fresco's structural or ideological role.

**ROUND-70 CONTROL CHANNEL, Z-FALSIFICATION, ASCII-127 RETIREMENT & COVERAGE UPDATE (2026-12-07 — see [round70-control-channel-and-selection.md](round70-control-channel-and-selection.md)):**
- **CLOSED / FALSIFIED (DO NOT RE-RUN):**
  1. **`{D,B,C,E}` 2-bit Control Channel:** `r0` (`159/285`) and `r1` (`123/285`) are independent ($\chi^2 = 0.008, p = 0.93$), runs `z ∈ [-1.36, +0.51]`, and removing the forced `c=4 ⇒ r=0` lock (`n = 228`) gives **`MI(even, odd | c0≠4, c1≠4) = 0.16372 bits` (`p = 0.4327`)**. Not an independent control stream.
  2. **Single `Z` at `BIFID[97]` (`FAED[48]='h'`, `FAED[333]='h'`):** Given `H1=19, H2=39`, `E[X] = 2.60–2.64` and **`P(X = 1) = 17.5%–18.0%`** across unconditional, header-fixed, and row-conditioned hypergeometric models, with zero pre/post-`Z` discontinuity (`O`, `I`, `IC`). Ordinary coordinate collision, **not** a delimiter.
  3. **`PT #32613` (`"ASCII 127"`) retired as a joke:** Full thread (`PT #32600 → #32613 → #32627 → #32644`) confirms Jrk joked (`#32644` directly endorsing `#32627`'s *"Jrk can't even say a joke without it being seen as a hint"*).
  4. **Track D OpenSSL/Binary Gaps Closed (`0` hits in `208,722` new trials via [round70_gap_check.py](../tools/round70_gap_check.py)):** `4,410` D1 trials (`Camellia-256/128`, `SEED`, `IDEA`, `PBKDF2-10k`, `sha256hex`/`sha256raw` on `AES-128/192`/`BF`/`3DES` × `30` core strings × `3` envelopes) + `204,312` D2 trials (`25,539` disjoint post-Dec-1-11:00 candidates × `pad==16`/magic/`secp256k1` binary validator on `p32_trailing` + `salph_inner`).
  5. **Track E Non-Ciphertext `FAED` Failures:** `rbits` speech selection, `FAED` digit speech-walks (`IC ≈ 0.066`, `0` keywords), `rbits`/raw/`35×35` 2D grid neighbor correlations (`z ∈ [-2.09, +1.48]`), and `3,079`-bit RLE (`printable = 0.1797`) all fail.
- **TRUE SURVIVING STRUCTURAL ANOMALY:** Only `FAED`'s gross composition/prefix invariants (`FAED[0:4]='faed'`, `FAED[285:289]='aied'`, `H1→H2` `row=1` shift **`z = +3.016, p = 0.0026`**, `p47` `d/h`-free zone, `570 = yellow+FE`, `1225 = 35²`) remain unexplained.

### Round 71 — Creator Construction Process Synthesis ([round71-creator-construction-process.md](round71-creator-construction-process.md))
- **Forward Bifid Engineering Confirmed:** Full-period `DBIFHCEGAKLMNOPQRSTUVWXYZ` Bifid admits only `81/625` plaintext pairs (`P_even ∈ {D,B,C,E}` + constrained `P_odd`), ruling out accidental `{a..i}` output (`10^-252.91` uniform / `10^-192.64` English). `H1_h = 19` vs `H2_h = 39` (`~1:2`) is naturally reproduced by odd-channel English Row-4 (`5.5%`) vs Col-4 (`11.6%`) frequencies (`W1b`).
- **Disambiguated Artifacts:** `570 = Yellow(497) + FE(73)` weights `10` poster cells by the first `25` primes; `655 = 1225 − 570` is strictly token-expansion overhead, not a complementary board.
- **Historical Constraint (`Track E`):** Jrk's `2023-01`..`2023-08` progress remarks (*"getting close"*, *"hardest part is done"*, *"ying yang"*) predate public `DBBI↔Yellow/Blue` (`2023-09-02`), `BTCSEED` (`2025-06-11`), and `1225 = 35²` (`2026-09-07`) — see Round 72 refinement.

### Round 72 — The 2023 Time Machine ([round72-2023-time-machine.md](round72-2023-time-machine.md))
- **Clean Historical Baseline Confirmed:** Before `PT #8352`/`#8446`/`#8796`/`#9599`, solvers already held `SalPhaseIon` (`DBBI`, `FAED`, `matrixsumlist`, `lastwordsbeforearchichoice`, `thispassword`) and `DBBI` `b`/`be` prime slots (`#7957`), and **did NOT hold** `DBBI↔Yellow/Blue` (`2023-09-02`), `BTCSEED`/Bifid (`2025-06-11`), or `1225 = 35²` (`2026-09-07`).
- **`BTCSEED` Unpatched Body Falsified as English Bifid:** Under [round72_btcseed_challenge.py](../tools/round72_btcseed_challenge.py) (`N=2000`, BH-FDR `q=0.05`), `M3`/`M4` English Bifid models are rejected (`7/11` metrics, `q=0.0022`), whereas `M1`/`M2` (random `{a..i}` permutations around an 8-char `faed`/`aied` patch) reproduce every Bifid odd-channel metric (`p=0.61..0.98`), leaving only `eg_tail = 32` (`q=0.0110`) and `z_half = +3.04` unexplained.
- **2023 Literal Operations Executed (`0/672` hits):** Closed the `W-06` `14×14` `rs_tot`/`cs_tot`/`primes25` indexing gap and `56` curated 2023 `matrixsumlist + lastwordsbeforearchichoice` oracle trials via [round72_historical_solve.py](../tools/round72_historical_solve.py) (`0` hits).
- **Updated Frontier Focus:** Since `BTCSEED` does NOT begin meaningful English Bifid plaintext (`M4` rejected `p=0.0010`), stop assuming English in `BIFID[8:570]`; the remaining intended step must operate on pre-2025 `SalPhaseIon` + poster `matrixsumlist` / `yinyang` structures (`DBBI`, `FAED[538:570]`/`z_half`, `lastwordsbeforearchichoice`) or a non-English/key payload in `FAED`.

### Round 73 — External Reconciliation & Joint Structural Model ([round73-external-reconciliation.md](round73-external-reconciliation.md))
- **Reconciled Structural Picture:**
  1. `DBIFHCEGA` uniquely produces both `BTCSEED` (`0..6`) and reversed `0`-based odd-index `SHAKMODEST` (`1..19` odd, `0` prior checks locally; [round73_track_ac.py](../tools/round73_track_ac.py)).
  2. External `even256` `16`-row homogeneity drift (`415.0 / 418.3 / 350.8`, Exp `076` cols `{4,9}` × `{B,D}`) **survives** `10`-pair `BTCSEED`+`SHAKMODEST` conditioning across `J1–J3` (`p = 0.0003–0.0155`, `q <= 0.034`), AND persists after excising `FAED[538:570]` (`eg_tail = 32`, `q <= 0.0033`) + `[63:112]` (`q <= 0.035`), while lag-`0` cross-half `MI(H1[10:], H2[10:]) = 0.1720` bits matches independent halves (`p = 0.660`; [round73_joint_null.py](../tools/round73_joint_null.py)).
  3. Imported external negatives (`Exps 070–080`): static `2^23` bit-maps, `{2,3,5,7}` dynamic selectors, `base25` `SHA256(KMODEST)`, `LEAD91/VIC91/479` bridge forms, `{4,9}×{B,D}` restricted decoders, odd-row stream, and repaired `shape/contrast` (`080` NONE) are all closed (`0` hits).
- **Untested Track E Candidates (Zero Overlap With Exhausted Sets):**
  1. **Antiparallel (`H1` vs `reversed H2`) `{a..i}` complement fold** (aligning `FAED[0:32]` with `e/g`-free `FAED[538:570]`, `p < 0.005` under `J2`).
  2. **`SHA256("kmodest")` running-key subtraction (`mod 9` / `mod 25`)** directly on intact `source472 = FAED[49:285]+FAED[334:570]` or `suffix472` (`IC > 0.065` / `>= 80%` printable).
  3. **`H2`-only (`FAED[295:570]`) lag `1..16` autoregressive / difference check** vs `H1` (`α = 0.003125` under `J2`).

### Round 74 — Instruction Language & `I/O` Deletion Audit ([round74-instruction-language-yinyang.md](round74-instruction-language-yinyang.md))
- **CLOSED / REJECTED:**
  1. **Antiparallel `H1 vs H2_rev` fold** ([round74_antiparallel.py](../tools/round74_antiparallel.py)): Rejected under `N_zone` (`p = 0.135..0.951, min q = 0.314`); Track E Mechanism 1 is **closed**.
  2. **`285 → 256` `I`/`O` deletion hypothesis** ([round74_track_cd.py](../tools/round74_track_cd.py)): Unsupported by clues, primes (`p=0.14..0.67`), or clustering (`p=0.073`), and **destroys `SHAKMODEST` at `k=4` (`BIFID[9] = 'O'`)**. Stop filtering `I/O` out of `BIFID[1::2]`.
  3. **`12` uncovered double-`SHA256` / concatenated `SHA256(firsthint)+SHA256(ans)` consequences:** `0/144` hits.
- **ACTIVE CONSTRAINTS & REMAINING UNTESTED MECHANISMS:**
  - `FAED[538:570]` (`tail32`) imposes `sel ∈ {B,E} ⇒ col(odd) ∉ {1,2}` (`0/8` vs `15/24`, `Fisher p = 0.00231`) over the bottom two `16×16` rows (`{14:13, 15:16}`); `FAED[63:112]` (`dh49`) strips Row `4` (`V..Z`) to `0/49`.
  - Priority next checks (preserved intact without `I/O` deletion): `SHA256("kmodest")` running-key subtraction (`mod 9` / `mod 25`) on `source472`/`suffix472`, and `H2` (`FAED[295:570]`) lag `1..16` autoregressive diagnostics vs `H1`.

### Round 75 — `matrixsumlist` Consumer Audit ([round75-matrixsumlist-consumer.md](round75-matrixsumlist-consumer.md))
- **CLOSED / FALSIFIED (Direct Non-Modulo Consumers via [round75_matrixsumlist_audit.py](../tools/round75_matrixsumlist_audit.py)):**
  1. **`24`-Element Square-Pyramidal Sum List (`ALL24`):** Matches zero artifact lengths; yields only gibberish on direct `0b`/`1b` indexing into `BIFID`/`FAED`/`SalPhaseIon`/`PT #8446`/`even256`/`Poster`; shows `r=+0.0175, ρ=-0.3265` (`0` overlaps) vs non-monotonic `URL_ASCII` (`H2_9` vs `9Y` `ρ=1.000` is pure monotonicity); and is statistically indistinguishable from random `k²`-block draws (`DBBI χ²=2.987, p=0.7437`; `FAED H1 χ²=9.672, p=0.2784`; `H2 χ²=7.595, p=0.4891`, `N=10,000`). Early `k=1..3` `DBBI` (`14/14`) and `k=1..2` `FAED` (`5/5`) entries are `100%` pre-locked by `DBIFHCEGA`/`BTCSEED`/`SHAKMODEST`.
  2. **`H75-1` (`rows25`/`cols25` `1060` Partition & `14×14` Self-Permutation):** `Architect[479:1539]` cuts (`228` word boundaries) yield `1–4/13` hits (`MC p=0.280–0.948`, `0/5` anchors); `14×14` binary self-permutation yields `max printable = 0.5833` (`p=0.296`).
- **SURVIVING ROLE & CORRECTIONS:** `matrixsumlist` shares the exact infix `a/b` command grammar with `enter` (`DBBI|matrixsumlist|FAED`), functioning as a stage/operation label echoed in `PT #8446` with no currently decoded consumer outside unopened vaults (`p32_trailing`/`salph_inner`/`cosmic`). Note explicitly: (a) post-read `I/O` removal after `SHAKMODEST` remains logically coherent; (b) `CG #28522` is not necessarily the intended referent of `ourfirsthint`.

### Round 76 — Creator Two-Day Construction & 2019 Independence Audit ([round76-creator-two-day-construction.md](round76-creator-two-day-construction.md))
- **EXTERNAL RECONCILIATION (ZERO SWEEPS RUN):** Reconciled HosterjackAGV commits `d922093dc` (152-pp. 1991 Time-Life *Cosmic Duality* book mined, 945 decrypt batches = `0` hits; visual cover theme not falsified) and `a9285800b` (`14×14` genesis board as 24 chess FENs + matrix invariants, 4,704+ batches = `0` hits; non-chess `10`-vs-`14`-wide `"sad board"` mismatch remains open).
- **TRACK A (FORENSIC 2019 TOOLCHAIN):** Confirmed ~10–14 hr two-day April 2019 build (`CG #67741`, `PT #70336`) using Windows GDI+ PNG editors (`96 DPI`, `70 px`-tall rebuses, `350×350` grid), Windows Notepad (`100%` CRLF, no trailing `\n`), stock **OpenSSL 1.1.x** (`EVP_BytesToKey` SHA-256), **`ciphertools.co.uk`** (24-button radio grid = `"over twenty-three ciphers"`, Beaufort & full-period Bifid), **CyberChef** (`IBM1141`, `To Binary`, `To Hex → To Base(10) → Substitute`), **`dcode.fr/vic-cipher`** (10×3 default checkerboard), and post-launch **Logic Pro X 10.4.1** (`puzzlepiece.mp3`, deployed `2020-02-20` via `decentraland-ecs@6.4.4`).
- **TRACK B & D (CLOSE FRIENDS & FRESCO):** Public pre-2019 references (Matrix, Mr. Robot / `MR. ROIbot`, Venus Project / `"Globally Supporting My Generation"`, Dutch idioms, typo filtering) explain `PT #66573–#66574` without assuming private surnames; cleared misread jokes (`#32613`, `#60312`, `#66903`, `#66962`, `#70307`). On Fresco, the viral free PDF (`3,368,769 B`) is a **126-page** reflowed Word file with no page 140 and `0` occurrences of `140`; exact visual inspection of printed p. 140 in the 2002 (164-pp., IA CDL-restricted) and 2018 (224-pp., commercial) print editions is `[UNAVAILABLE EVIDENCE]`, while 5 verified facts strongly favor a Dutch calque for *"honderdvoudige van de investering waard"* (`"worth hundredfold of the investment"`) + confirmed typo (`PT #5960`).
- **TRACK C & TOP NEXT PRIORITY:** `CG #32044` (`2019-05-18`, unedited) guarantees solvability **10 days before** Decentraland Estate `#955` and **9 months before** `HASHTHETEXT` (`SalPhaseIon` = `"second route"`, `PT #4696`). **Priority #1 next investigation:** Strict April 2019 **Route 1** audit of Phase 2's unused elements (`# X 2 S H 4 Y 0 Q B 15 #`, Norton's theorem — which Jrk refused to dismiss in `PT #8569`: *"Can't say anything about this"*) + Phase 3.2's unanswered Architect edits (`"you haven't answered my question"`, `"One for one, four for one"`, `"sad board"` `10`-vs-`14` width) targeting `p32_trailing`.
