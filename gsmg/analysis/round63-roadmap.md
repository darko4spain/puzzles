# ROUND-63 — The creator's 2023 roadmap and the first missing transformation (2026-12-04)

Reading and arithmetic only. No passwords, no AES calls, no decodes of DBBI or FAED.
Every number below is printed by `tools/round63_roadmap.py` (output in `round63_output.txt`, summary in
`round63_summary.json`). Telegram authors appear only as CREATOR (`user9815232`) or solver.

Reproduce from the workspace root:

```
.venv/bin/python -I -W ignore puzzles/gsmg/tools/round63_roadmap.py puzzles/gsmg/analysis/round63_summary.json
```

## 0. Answer in brief

1. **The roadmap** is creator message #8446 (2023-02-23 23:20:03 UTC): 161 bytes of binary that decode, once the
   whole bitstream is reversed, to a single unseparated string. Its first two items are "yellow blue primes" and
   "matrix sum list".
2. **Where we diverge.** Our verified chain reaches item 1 and stops there. What we hold for item 1 is a
   consistency check: the DBBI prime slots repeat the poster's marker colours. Those colours are already fixed by
   the URL, so item 1 yields a labelling and nothing new. No verified object takes that labelling into item 2.
   The community frontier (BTCSEED Bifid) leaves the roadmap even earlier: it uses DBBI only as a keyword and
   decodes FAED, a field the roadmap never names.
3. **First missing transformation: item 2, "matrix sum list".** Its input has creator support: the poster matrix
   with yellow and blue cells numbered by primes (#6509 → #5966/#5969, the roadmap adjacency, #1710). What has no
   creator-supported, reproducible interpretation is its output and where that output goes.
4. **Strongest constructive insight.** The creator's own encoding of item 1 (the DBBI prime slots) fixes how the
   off-white cell is classified: FE counts as **blue**. Only the two FE-as-blue classifications reproduce a DBBI
   parse. Their yellow/blue prime sums are 497/563 (serial) and 406/557 (per byte). Every historical
   colour-prime number (479, 484, 490, 570, and the Round 10/47 tiling of FAED by zero-class primes) needs FE
   counted as yellow, zero or absent, and DBBI contradicts that at slot 21. Those constructions are
   stage-inconsistent.
5. **No decryption was run.** No consumer for the list has been established, so no candidate meets the
   authorization ("directly derived from a newly established interpretation of the creator's instructions").

## 1. The source message, exactly

| field | value |
|---|---|
| id | #8446 |
| author | CREATOR |
| time | 2023-02-23 23:20:03 UTC (export-local 18:20:03) |
| reply_to | none; the message has no other text |
| body | 161 tokens, each exactly 8 binary digits, single spaces, one line |
| edited flag | 2023-12-02T17:47:40, identical to a reaction timestamp on the message |

The edit flag is very likely an export artifact. For 134 of 231 creator messages with an edit flag, the flag
equals a reaction time, and 5,238 of 9,539 flags across the whole export do the same. So the flag records
reactions, not text edits (**STRONGLY SUPPORTED**; an edit cannot be excluded outright).

**Decode** (**VERIFIED**): reverse the entire bitstream. That is the same as reversing each byte's bits and then
reversing the byte order. The other three combinations give garbled text.

```
yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyangwewontgiveawaythepassworditsinfrontofyoureyesbutyourenotseeingitverylaststepisatruegiveawaypromised
```

The segmentation below is ours; the message has no separators:
`yellow blue primes | matrix sum list | last words before archi choice | yin yang | we wont give away the password |
its in front of your eyes but youre not seeing it | very last step is a true giveaway | promised`

**Surrounding conversation** (exact text):

- #8440 2023-02-14, solver: 'Any hints?'
- #8446 2023-02-23, CREATOR: the binary above
- #8447 2023-02-24, solver: '... in front of your eyes ... hmm...'
- #8448 2023-02-25 03:58, solver: 'reversed binary: yellowblueprimes…promised'. This is the same account that asked
  for a matrixsumlist hint in 2021 (#6508).
- #8449 / #8450, the same solver: "I honestly don't remember any of the steps in this puzzle 😂 …" and 'if I recall
  the biggest problem is still "matrix sum list" so this hint doesn't help much'
- **#8483 2023-04-08, CREATOR, reply to #8448: '👆🤷‍♂'**. This reply was not in the ledger. The creator points at
  the posted decode and shrugs. It acknowledges the decoded text; it endorses no segmentation and no order.

**Correction to `audit-model-dependency-2026-12-03.md` §3.** That audit said the message had "no framing" and
that "steps" was solver vocabulary. Two parts of that are wrong:

- The decoded text itself says "very last **step**". The creator's message presupposes a sequence of steps with
  a last one.
- The creator did respond to the decode (#8483).

What still holds: nothing makes items 1–4 an execution order beyond reading order, and items 5–7 read as one
sentence of commentary.

## 2. The roadmap, step by step

"Confirmed" means the creator confirmed an *interpretation*, not just used the words.

| # | item (creator's words) | anchor | expected input | expected output | solved? | creator-confirmed? | feeds next? |
|---|---|---|---|---|---|---|---|
| 1 | yellow blue primes | Poster markers. DBBI prime slots hold b/be, matching blue/yellow 23/23 (**VERIFIED**). #1710: "Yellow has a number and so does Blue." | The 25 markers in spiral order, numbered 2, 3, 5, …, 97 | A colour-labelled prime assignment (k-th marker ↔ k-th prime), plus DBBI's 60/61 ordinary letters once the slots are removed | Recognition: yes. Output: no use established | Partly. #8000 says primes are "definitely an aspect which is required to proceed"; the only prime discussion in #7900–#7999 is the DBBI prime-pattern thread (#7957–#7981). #8330 says the same. No operation confirmed | Yes, **STRONGLY SUPPORTED**: asked for a matrixsumlist hint (#6508), the creator answered "I gave an unforseen hint already" (#6509). The only self-described accidental hint before that is the prime-part slip (#5966/#5969) |
| 2 | matrix sum list | Page field 2: a label and nothing else (§4) | The prime-labelled matrix from item 1 (**STRONGLY SUPPORTED**) | "A list" of sums; axis, colour split and form all unknown | **No** | No. The only matrixsumlist-specific reply (#6509) points back to the prime slip | **Unknown** |
| 3 | last words before archi choice | Page field 5, in the z-decimal register (R59: password phrases) | The Matrix Reloaded Architect scene | A phrase | No. Plain readings and community film windows are negative | No | **CONDITIONAL**: R59 pairs fields 5 and 7 ("thispassword"), which points to a password for an envelope |
| 4 | yin yang | Nothing on the page | Plaintext of an AES envelope: #39233 asked "is yinyang found after decoding an AES ciphertext?" and #39237 answered "It's the next phase…" | "The next phase" | No. The creator says it is unreached (#39224, 2025; #60314, 2026-03-04) | As a stage name only | Yes: "able to solve it the same day" (#9599), "2 hours max" (#39224) |
| 5–7 | we wont give away the password / its in front of your eyes but youre not seeing it / very last step is a true giveaway / promised | — | After yinyang | A password, then the key | — | — | Grammatically one sentence about a password and the final step |

**Not named by the roadmap:** FAED (570 letters), "thispassword", "shabefourfirsthintisyourlastcommand", "enter",
"shabefanstoo", and the two base64 halves.

## 3. Where our verified solution diverges

**What we hold as verified:**

- The spine: poster → URL → phases 1–3.2 → SalPhaseIon.
- The page's field grammar (R59).
- DBBI's prime-slot grammar (item 1, recognition).
- FE as a two-projection cell (R62).
- A reproduced Bifid output starting BTCSEED, which the creator has not authenticated.

**Divergence point: between items 1 and 2.**

- **Item 1 produces nothing new (VERIFIED).** All 24 regular marker colours equal the LSBs of the URL bytes, and
  the marker positions are the fixed schedule s = 8k+7. DBBI's prime-slot letters repeat that same sequence.
  Beyond the URL, the only creator choice in the item-1 object is FE: its position, and the fact that it reads
  as 0 in brightness but as blue in the blue channel. Item 1's content is therefore an *instruction*: number the
  yellow and blue cells by primes. It is not data. Nothing we have verified takes the resulting labelling and
  produces a list that another stage consumes.
- **The community frontier is a bypass, not a continuation.** The BTCSEED Bifid takes DBBI only through its
  first-occurrence letters (keyword `dbifhceg`) and decodes FAED. It does not use the prime slots, produces no sum
  list, and works on a field the roadmap does not name. The creator left "what about btcseed…?" unanswered twice.
  If the Bifid is intended, three intended operations are still unknown:
  1. the role of DBBI's prime slots (item 1);
  2. what "matrix sum list" does (item 2);
  3. how the 285-letter payload (256 after the 13 I and 16 O are removed) becomes a password or key.
  If the Bifid is not intended, the bypass simply starts before item 1.

## 4. matrixsumlist: provenance and what it is

### Provenance

| date | id | who | content |
|---|---|---|---|
| with the page | field 2 | page | 104 a/b characters at offset 91, read MSB-first with a=0. They decode to `matrixsumlist`, with **0 bits beyond the label**. The field sits right after DBBI (91) and right before FAED's first letter `f` (**VERIFIED**, re-derived without assuming 91 or 104) |
| 2021-03-01 | #5963 → #5966, #5969 | solver → CREATOR | "just say which primes 2,3,5,7 we need use" → "You are at the prime part already???" and "Oh wait, shouldn't have said that. That might have been a hint 🤔." |
| 2021-03-14 | #6508 → #6509 | solver → CREATOR | "So don't you think it's time for a hint on matrixsumlist?" → "I gave an unforseen hint already 🤷‍♂". Between #5969 and #6509 the creator's only other "hint" message is #6252 "No hints 🤡". This is the first "matrixsumlist" mention in the export, which starts 2019-04-20 |
| 2021-05-14 | #7646 | solver | "im told 'bout second part. not a delimiter matrixsumlist." (hearsay) |
| 2021-12-26 | #8000 | CREATOR | primes "definitely … required to proceed"; "some characters need to be 'zeroed out'" |
| 2023-02-02 | #8434 | solver | "…room is fefefe and you will have sumlist… 40585734329412479690520338541901772425587069158131163878976…". That number is int(URL bits) × 16, i.e. the 196-cell grid read as one integer (**VERIFIED**). The creator's "I'm staying out of this one 😅" (#8438) replies to a different, off-topic message (#8436), not to this one |
| 2023-02-23 | #8446 | CREATOR | the roadmap: "yellowblueprimes" directly before "matrixsumlist" |
| 2023-02-25 | #8450 | solver | "the biggest problem is still 'matrix sum list'" |
| 2023-08-05 | #9440 | solver | "there is matrixsumlist in between dbbi/faed strings" |

The #6509 → #5969 link is already in the ledger. It is reproduced here, and the window check (no other hint
messages) is new.

### One matrix, several, or a historical misreading?

| object | what it is | relation to the instruction | class |
|---|---|---|---|
| creator instruction | A step name: page field 2 and roadmap item 2 | — | VERIFIED |
| "104-bit object" | **Not an object.** 104 = 8 × 13, the ASCII length of `matrixsumlist`, with nothing left over | The only operational meaning of "104" is the label's length | VERIFIED |
| row-7 prime sum 104 | A property of the 25-prime poster matrix; holds at 3 of 86 possible FE cells (R62) | No operation links it to the label's length | Equating them: **unsupported**; a "creator commitment" reading is SPECULATIVE |
| 14×14 poster | The only object a creator hint gives yellow and blue numbers (#1710); the matrix behind the prime slip that #6509 cites | The input of item 2 | STRONGLY SUPPORTED |
| DBBI as 13×7 | 91 = 7 × 13 is just a factorization. The page shows DBBI as one unbroken run, and no creator text calls it a matrix | None stated | SPECULATIVE; its row and column sums were tested earlier (no English) |
| prime-weighted row/column sums | The natural "sum list" of the poster matrix. Gemini tested the unclassified rs25/cs25/rs24/cs24 as passwords (negative) | Candidate *output* of item 2; consumer unknown | CONDITIONAL |
| k=3 square sums 169/1225 | A property of the DBBI and FAED letter counts under the alphabetical 3×3 square: unique among 1,680 row assignments, but 216 grids give the same sums (R54) | A different matrix; no creator link | Structure VERIFIED; as "the matrix sum": CONDITIONAL |

**Verdict.** The record contains several matrices but only one creator-linked candidate, the prime-labelled
poster. The historical misreadings were:

- treating the label's *encoding* (104 bits) as content;
- treating "matrix sum list" as a password, when it is a step whose output feeds something.

## 5. The FE projections as prime-weighted matrices (25-prime schedule fixed)

| classification | 23-letter sequence it predicts | matches a DBBI parse? | blue / yellow prime sums |
|---|---|---|---|
| brightness (FE with yellow, the 0-bit class) | `BBBBYBBBYYBBBBYBBYYBYYY` | **no** | 490 / 570 |
| blue channel (FE with blue) | `BBBBYBBBYYBBBBYBBYYBBYY` | **yes** (serial, 83-cell) | **563 / 497** |
| FE excluded by colour name, primes kept | — (FE carries no colour) | no | 490 / 497 |
| FE removed before primes (24 primes) | `BBBBYBBBYYBBBBYBBYYBYYB` | **no** | 484 / 479 |
| per byte, 24 primes, any blue-channel marker | `BBBBYBBBYYBBBBYBBYYBBYB` | **yes** (per-byte, 84-cell) | **557 / 406** |

The DBBI parses are re-derived from the page, giving `BBBBYBBBYYBBBBYBBYYBBYB` and `BBBBYBBBYYBBBBYBBYYBBYY`.

**Row and column projections (25 primes):**

| class | brightness rows | blue-channel rows |
|---|---|---|
| blue side | `[13,68,53,71,17,0,59,2,96,41,0,43,19,8]` | `[13,68,53,71,17,0,59,75,96,41,0,43,19,8]` |
| yellow side | `[11,0,0,0,83,164,47,102,0,79,61,0,23,0]` | `[11,0,0,0,83,164,47,29,0,79,61,0,23,0]` |

| class | brightness columns | blue-channel columns |
|---|---|---|
| blue side | `[2,36,81,59,71,102,0,53,43,0,36,0,0,7]` | `[2,36,81,59,144,102,0,53,43,0,36,0,0,7]` |
| yellow side | `[0,0,0,0,73,0,176,61,0,106,67,47,29,11]` | `[0,0,0,0,0,0,176,61,0,106,67,47,29,11]` |

The two matrices differ in exactly one weighted cell: 73 at (7,4) (**VERIFIED**). The unclassified totals
(Gemini's rs25 and cs25) are the same under every projection. **The FE question therefore never touched
Gemini's tested lists.** It matters only for per-colour lists, which is what "yellow blue primes" names.

**What the roadmap implies about the projections: they belong to different stages, not one combined operation.**

- Phase 1 (the URL) needs FE = 0 bit: byte 20 `n` = 0x6E (**VERIFIED**).
- Item 1 ("yellow blue primes", as the creator encoded it in DBBI) needs FE = blue. Only the FE-as-blue
  classifications reproduce a DBBI parse (**VERIFIED**).
- No creator text or artefact combines the two projections in one operation. The roadmap names *colours*, and
  that matches DBBI's colour classification, not the bit classification.

Consequence (**STRONGLY SUPPORTED**; the condition is that DBBI is the creator's encoding of item 1, which the
23/23 alignment and #8000 support):

- The stage-consistent yellow/blue prime sums are **497 / 563** (serial) or **406 / 557** (per byte).
- 570, 490, 479 and 484 each need FE treated as yellow or zero, or dropped, and DBBI contradicts that at slot 21.
- The Round 10 / Round 47 "prime-ragged FAED matrix" tiles FAED with zero-class primes that sum to 570 (73
  included). It therefore uses a classification the creator's own item-1 encoding contradicts.

I did not invent any operation on the 73 cell. The table shows only which classification each existing
construction assumes.

## 6. What the poster holds, and what consumes it

| item | content | consumed by | status |
|---|---|---|---|
| geometry | 14 × 14 cells of 75 px (last row and column 72 px) | Phase 1 | consumed (VERIFIED) |
| spiral order | Top-left, down first, counter-clockwise | Phase 1; also orders DBBI's marker sequence (item 1) | consumed (VERIFIED) |
| URL bits | 192 bits = `gsmg.io/theseedisplanted` | Phase 1 | consumed (VERIFIED) |
| padding | 4 zero cells, the centre 2 × 2 (s192–195) | — | padding; nothing is drawn on them. Solver #8434 noted "four zeros were omitted" |
| black / white | the bits | Phase 1 | consumed |
| yellow / blue | equal the URL byte LSBs, 24/24, so **0 free bits** | Item 1 (DBBI repeats them) | consumed, redundant (VERIFIED) |
| marker schedule | s = 8k + 7, 0 free bits | Item 1 ordering | consumed |
| FE (254,254,254) | One 75 × 75 tile at s163 = (7,4), byte 20, bit 3. It is the only colour that is not one of Paint's default colours; the other four grid colours and the red footer match Paint's defaults (values recalled, not fetched). Its position is 6.43 bits a priori, or 0–2.8 bits once constrained by DBBI and the lattice | Phase 1 (as a 0 bit) **and** item 1 (as blue) | consumed twice (VERIFIED) |
| prime assignment | Not on the poster. Supplied by DBBI's prime slot positions and the hints | Item 1 → input of item 2 | consumed through item 1 |
| markers 24 and 25 | s183 (blue, 89) and s191 (yellow, 97) | Not covered by DBBI's 23 slots | **unused** by any verified stage |
| marker rows and columns | the positions in the table in §5 | Only if item 2 sums by row or column | open (depends on item 2) |
| other colour information | The grid region holds exactly 5 colours (1,096,209 px = 1047²); no anti-aliasing and no overlay | — | none left |
| rabbit figure | Formed by the cell pattern itself (not an overlay). It faces left with its eye in row 7, FE's row (R62) | — | no consumer; SPECULATIVE, unscored |
| anomalies | FE only | — | explained (two-stage use) |
| outside the grid | Red footer line (237,28,36) from y = 1047, plus the remaining artwork (image 1048 × 1556) | — | no verified consumer; #1710 "Roses are White but often Red" is the only creator text near it |

**Net result.** Apart from markers 89 and 97 and the off-grid artwork, the poster grid holds no information that a
verified stage leaves unused. Whatever item 2 needs beyond the poster lies on the page or in the film.

## 7. The first missing transformation

Walking forwards through the roadmap:

1. **T0, poster → URL → phases → page.** VERIFIED.
2. **T1, item 1.** Recognition VERIFIED. Its output is a labelling already fixed by the URL and FE.
3. **T1 → T2 input.** STRONGLY SUPPORTED (#6509, the adjacency, #1710).
4. **T2, "matrix sum list".** **No creator-supported, reproducible interpretation. This is the first missing
   transformation.**

Once the classification is fixed by DBBI, the *computation* is narrow: row and column lists, unclassified or per
colour, under the serial or the per-byte classification. What is missing is the **consumer**, i.e. what the list
is applied to. The record constrains it without choosing it:

- The list is a deterministic function of the URL, FE and the primes. It cannot carry a secret, so it has to act
  on something that has content: DBBI's 60/61 ordinary letters, FAED, or the film scene (the next named item).
- R59's register grammar puts field 2 among the commands.
- A solver was told it is "not a delimiter" (hearsay, #7646).
- The creator says the build took "a couple hours" (#70336), so the consumer is probably simple.

None of these picks an operation. Choosing one now would be inventing it.

## 8. Decryption authorization: not used

The authorization needs a candidate derived from a newly established interpretation of the creator's
instructions. This round established the item-2 **input** (the DBBI-consistent classification and its matrices),
but not the item-2 **operation or consumer**. Using the per-colour lists as passwords would need serialization
choices and would assume "password", which the brief rules out. No candidate qualifies, and nothing was run.
The per-colour lists for 563/497 and 557/406 appear nowhere in the ledger as tested objects (497 appears only
inside R47's target set). Gemini's rs25/cs25/rs24/cs24 tests stand as recorded.

## 9. Assumptions challenged this round

1. **Dependency audit §3.** "steps" is the creator's own word, and the creator answered the decode (#8483).
   Corrected above.
2. **ROUND-38 put #1710 only in the door graph.** Its line "Yellow has a number and so does Blue" carries the same
   content as roadmap item 1, so #1710 is also evidence for the main progression (CONDITIONAL: the poem's subject
   is doors).
3. **The Round 10 / 47 / 479 family** uses FE classifications that DBBI contradicts (§5).
4. **Round 62 (mine)** presented brightness and blue channel as two equal projections. Only the blue channel is
   used at the prime step; brightness belongs to phase 1.
5. **"In front of your eyes but you're not seeing it" = the invisible FE cell.** Tempting, but the roadmap places
   that sentence after yinyang, so the reading contradicts the order. SPECULATIVE; not adopted.

## 10. Classification summary

| claim | class |
|---|---|
| #8446 decode (whole-bitstream reversal), timestamp, no framing text, edit flag = reaction time | VERIFIED |
| Edit flags in this export mostly mark reactions | STRONGLY SUPPORTED |
| The creator acknowledged the decode (#8483 '👆🤷‍♂') | VERIFIED event; meaning beyond acknowledgement SPECULATIVE |
| The page's matrixsumlist field is the label only (104 = 8 × 13, 0 extra bits) | VERIFIED |
| 104-bit label ↔ row-7 sum 104 | no operational relation; commitment reading SPECULATIVE |
| Item 1 = poster yellow/blue markers numbered by primes, encoded by DBBI's prime slots | VERIFIED (structure) / STRONGLY SUPPORTED (as the creator's item 1) |
| Item 1 → item 2 (matrixsumlist's input is the prime-labelled poster) | STRONGLY SUPPORTED |
| Only the FE-as-blue classifications reproduce DBBI | VERIFIED |
| Projections used at different stages (bit at phase 1, colour at item 1) | VERIFIED as requirements; "by design": STRONGLY SUPPORTED |
| 479/484/490/570 and the R10/R47 570-tiling are stage-inconsistent | STRONGLY SUPPORTED |
| The first missing transformation is item 2's consumer | STRONGLY SUPPORTED |
| BTCSEED as a bypass of items 1–2 | VERIFIED (it uses neither); intendedness unresolved |
| Yinyang lies beyond an AES decode and is unreached | VERIFIED as creator statements |
