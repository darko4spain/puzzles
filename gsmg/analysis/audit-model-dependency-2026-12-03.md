# GSMG model audit — where authenticated progression ends and interpretation begins
2026-12-03. No new experiments; reading-only audit of AppleLamps/puzle (HEAD 449bb4e),
testnetbtc, our own ledger, and the Telegram corpora (sowut-data.js creator corpus;
AppleLamps full-group transcript to 2026-08-05).

Primary question answered at the end: **is our current model correct?**
Short answer: the authenticated spine is correct and ends at the SalPhaseIon page
contents + the on-chain layer; every §12 frontier item and every local frontier
object sits in an interpretation layer resting on three shared, creator-unconfirmed
assumptions. Two late creator statements lean *against* the elaborate parts of the model.

---

## 1. The five OPEN §12 frontier items — exact scope and provenance decomposition

Source: `data/downloads/applelamps-puzle/docs/ATTEMPT_LOG.md` §12 (verbatim list),
restated in their CLAUDE.md. Classification key per the task:
**[A]** original puzzle artifact · **[C]** explicit creator confirmation ·
**[R]** independently reproducible derivation · **[S]** solver-selected convention ·
**[U]** unverified interpretation · **[D]** dependency on an earlier unverified result.

### Item 1 — "Determine the intended operation after Architect offset 479"
Scope doc: `ARCHITECT_479_CONTINUATION.md`. Its own verdict: "The continuation is
authentic, but it does not specify a unique key algorithm… most apparent operators are
unchanged screenplay language and cannot bear the same evidential weight."
- [A] 1,539-letter Architect plaintext (Beaufort THEMATRIXHASYOU, sha256 56c43a30…);
  poster + 24 markers → F73D92; literal tokens PRIVATEKEY@479, SOURCECODES@1021,
  PRIMEBASICS@1103, the 23/16/7 sentence @1157–1222.
- [C] primes "definitely required to proceed" (creator, #8000, Dec 2021 — stated in the
  *another-door* thread, so its attachment to THIS branch is itself interpretive);
  `yellowblueprimes` appears in the 2023-02-23 hint text (text only, no operation).
- [R] prime sums Blue 484 / Yellow 479; zeroing blue prime 5 balances 479=479;
  plaintext[479:] = PRIVATEKEYYOUVEEARNEDIT…; uniqueness across the 24 rotations
  (their re-audit) and our per-word null p≈7%.
- [S] consecutive primes 2..89 assigned in spiral order; "zero" semantics; zero-based
  indexing (one-based 479 lands on `E`); reading the sum as a text *offset* at all.
- [U] that the prose after 479 encodes an executable operation. Their own doc:
  "reading every surviving verb as a precise cryptographic instruction overfits text
  that had to remain grammatical and recognizable as the film quotation." Only noun
  swaps are deliberate (program→BASICS, source→source CODES, rebuild Zion→find the
  actual private key); every verb is inherited screenplay grammar (our ROUND 40 concurs).
- [D] inherits "yellowblueprimes = assign primes to poster colours" (the hint names
  colours and primes, never an operation) and roadmap-as-pipeline (§3 below).

### Item 2 — "Explain the 23/16/7 partition without introducing a free cipher/key choice"
- [A] the authenticated speech sentence TWENTYTHREECIPHERS…SIXTEENENCRYPTIONS…
  SEVENINTERTWINEDPASSWORDS.
- [A→U pivot] the numbers are film-inherited: Matrix Reloaded's "23 individuals,
  16 female, 7 male" (held issue #15; their comparison table). The creator changed the
  *nouns* and kept the *numbers*. Treating inherited numbers as design parameters of the
  puzzle's own construction is the unverified move — nothing confirms the puzzle
  actually contains 23 ciphers, 16 encryptions, or 7 passwords.
- [R] curiosities that echo the numbers: Fresco quote = 23 words / 140 chars (quote
  selection is community-editorial, their reaudit); our Bifid payload alphabet = 23
  letters splitting 7 keyword + 16 non-keyword (checkpoint-tier, ROUND "7/16 split");
  DBBI prime-slot grammar's 23 markers (our round 9).
- [S] the passport-XOR "23/16/7 mask": their own cross-check shows the fixed-width XOR
  is **24 bits with 16 ones and 8 zeroes** — 23/16/7 appears only after dropping the
  leading zero. Date serialization (DDMMYYYY), XOR, drop-zero, bit direction: all chosen.
- [U] that a "partition" exists to be explained, rather than a thematic sentence.
- [D] wholly dependent on speech-as-manual (§4).

### Item 3 — "Recover or reject the unavailable community operands with source provenance"
(`cosmic_A`/`ca[280:312]`/`row1-4`/`K_I1`; `k_new = cc[833:865] XOR ca[280:312]`)
- [A] none. VERIFICATION_REPORT: `cosmic_A` known only by a reported prefix; the others
  have "no public reproducible definition"; earliest visible occurrences are **editable
  GitHub issue bodies** (#87, 2026-03-13; #88, 2026-03-29) — an earliest-visible bound,
  not creation proof.
- [D] chain of unverified links, each inheriting the last: five-token SalPhaseIon
  password (FITTED — "token order, inclusion of enter, omission of SHA phrases and
  repeated matrixsumlist are not source-instructed") → chain1 79 B (entropy 7.9 b/B,
  never legible) → WIF reading of chain1[0:32] (one-way link) → chain2 → seven-digest
  XOR → Cosmic 1,327 B (their v49: "consistent with padding luck"; their STATE_OF_PLAY:
  "nothing after phase 3.2 is authenticated") → 103×103 / +7 shift / base-38 (all
  conventions) → Chain 4 → the formula with missing operands.
- [C] *against* the branch: the creator's criterion "breaking salphation should give
  the feeling of the phase's name" — no chain output was ever legible; the creator never
  named Cosmic/Chain 4. Our ROUND 30 formally downgraded the token chain the same way.
- Honest status: this item is itself a *rejection* candidate — the sourced answer may
  simply be "the operands never existed" (confabulated or invented in editable bodies).

### Item 4 — "Derive a scalar matching Half's exact public key"
- [A] the prize gate: Half's uncompressed pubkey on-chain since the 2020 halving spend;
  exact-point oracle. This item is the *goal*, not a hypothesis.
- [S/U embedded] single-target scope. Their own HALF_AND_BETTER_HALF.md SUPERSEDED its
  "one target" conclusion on 2026-08-06: the authenticated VIC plaintext says
  `THEPRIVATEKEYS` (plural) `BELONGTOHALFANDBETTERHALF`; the singular-prize reading is
  an inference from idiom + chain behaviour; five older audits were Half-only
  certificates. Our ROUND 38 adds: creator EC support = zero; "better half" = his
  partner in both idiomatic uses; the "neighbors, half and double" OP_RETURN (verified
  4/4 as EC arithmetic on the prize pubkey) is reproducible arithmetic with unproven
  intent.
- Classification: authenticated target + one live inference (target cardinality).

### Item 5 — "Explain the YOUWON alignment at S91 index 21"
- [A] S91 (authenticated extraction from the SalPhaseIon page) and the 149-digit VIC
  plaintext (authenticated decode).
- [R] D = S91 − VIC (letterwise mod 26) spells YOUWON at zero-based 21; 21/49/21 split;
  all five published checkpoints reproduce.
- [S] everything that makes D exist: choosing *these two* operands, subtraction (not
  addition), direction, mod-26 on letters, zero-based indexing.
- [R→caution] their own audit dismantled the corroboration: the borrow rail is **not**
  independent (forced by YOUWON's high-alphabet letters at all six positions); only the
  VIC codeword rail is independent and coincides 8.4% of the time under permutation.
  One weak independent signal.
- [C?] "Pfff. Coincidence." (2026-09-01, msg 70307) — the dataset note attaches it to a
  YOUWON/{1,4,21} numerology post (#70303), but reply_to is null and the target post is
  not archived; our CLUES.md rates the target DISPUTED. Weakens, does not kill.
- [D] inherits "S91 is combinable/decodable ciphertext."

---

## 2. The dependency graph

```
AUTHENTICATED SPINE (creator-fixed: exact hash, decryption, or independent source)
════════════════════════════════════════════════════════════════════════════════
poster image ─spiral→ gsmg.io/theseedisplanted          [exact image decode]
   ├─ 24 markers → F73D92 (= URL-byte LSBs; redundant with URL text except FE cell)
   └─ rebus → "cryptologic warning can you dig it"
phase 1 password (flower line)                          [contemporaneous checkpoint]
phase 2: causality + 7-part 227-byte concat → hash      [exact decryption]
phase 3 URL = sha256(poster text)                       [exact]
phase 3 password (jacquefresco…heisenberg)              [exact decryption]
phase 3.2: 26-symbol record ─Beaufort(THEMATRIXHASYOU)→ 1,539-letter Architect
           plaintext;  VIC checkerboard → "…THEPRIVATEKEYS BELONG TO HALF AND
           BETTERHALF…";  trailing envelope p32_trailing (96 B)  ← NEVER OPENED
SalPhaseIon entry = sha256(poster text) via HASHTHETEXT audio   [bypass: consumes the
           poster, NOT phase 3.2's output; p32_trailing is the bypassed transition]
SalPhaseIon page: S91 ("dbbi…"), S570 ("faed…"), literals matrixsumlist / enter /
           lastwordsbeforearchichoice / thispassword, sha-instruction bracketing,
           inner + 48-byte envelopes                    [exact bytes; roles OPEN]
on-chain: Half's pubkey; halving splits; signed OP_RETURN layer; commitment
           preimages verified (sha256(149-digit VIC)="part of the cipher",
           sha256-key of prize-address string="do you beleive me you need it?")
tier-1 HINT TEXTS (words only, no operations attached): 2023-02-23 string;
           "prime numbers… definitely required"; "characters zeroed out";
           yinyang-is-the-next-phase + same-day/2-hours; Cosmic Duality book
           endorsement; Roses hint; X2SH line; "follow the white rabbit"(relayed)
════════════ AUTHENTICATION ENDS HERE — nothing decrypted since 2019 is legible ═══

INTERPRETATION LAYER (every §12 item and every live frontier object)
──────────────────────────────────────────────────────────────────
(α) speech-as-manual: "23/16/7 + prime basics + intertwined describe the puzzle's
    own construction"            → §12 items 1, 2; community intertwine families;
                                   OUR prime-slot grammar, 25-prime partition,
                                   7/16 split, FE-block reading
(β) roadmap-as-pipeline: "the 2023 string is an ordered recipe"
                                 → 479→yinyang sequencing; AppleLamps "pipeline
                                   rule set"; our combine-lab and L7
(γ) streams-as-decodable-cipher: "S91/S570 contain recoverable content"
                                 → §12 item 5; BTCSEED/Bifid; all S-field families
(δ) chain1-acceptance: "the five-token 79 B output is a genuine stage"
                                 → chain2, Cosmic, Chain 4, §12 item 3 (entirely)
(ε) single-target: "Half is the only prize key"
                                 → §12 item 4's scope (their own doc reopened it)
479 milestone = (α)+(β) conventions applied to authenticated operands  [FITTED]
YOUWON       = (γ) conventions applied to authenticated operands       [FITTED]
BTCSEED      = (γ); intendedness statistically supported (R42/44/46), creator
               authentication ABSENT ("what about btcseed…?" unanswered twice)
```

Arrows to a §12 item from below the line always pass through at least one of
(α)–(ε). No §12 item is reachable from the authenticated spine alone.

---

## 3. The seven-phrase roadmap, reconstructed from the original message

> **[ROUND-63 erratum]** Two statements below are corrected in `round63-roadmap.md` §1. The decoded text itself says
> "very last **step**", so "step" is the creator's word, not only the solvers'. The creator also answered the posted decode
> (#8483, 2023-04-08, '👆🤷‍♂' in reply to #8448), so the message did get a creator response. The finding that items 1–4 are
> ordered only by reading order still stands.

Original artifact: Telegram msg **8446**, 2023-02-23, 'Jrk Bgrt' — 161 space-separated
8-bit groups, **no accompanying text, no reply-to, no framing** (nearest prior context:
a solver's "Any hints?" ten days earlier). Independently re-decoded this audit:
per-byte bit reversal + whole-message byte-order reversal →

```
yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyangwewontgiveaway
thepassworditsinfrontofyoureyesbutyourenotseeingitverylaststepisatruegiveawaypromised
```

Findings:
1. **One continuous unseparated string.** The segmentation into "seven phrases" is
   solver work (first decode posted next day by a since-deleted account; the word
   "steps" entered the record in that solver's commentary, msg 8449–8450, not the
   creator's).
2. **The ordering is not creator-asserted as execution order.** It is the reading
   order of a decoded sentence — nothing more. The creator never used "order",
   "steps", "recipe" or "sequence" about this hint anywhere in the corpus (searched).
   AppleLamps' tier-1 claim that "the ORDER is creator-stated and the strongest
   structural constraint" is true only in the trivial text-order sense; pipeline
   semantics are **inferred from presentation**.
3. **The tail is prose, not instructions.** Items 5–7 read as a natural-language
   sentence: "we won't give away the password / it's in front of your eyes but you're
   not seeing it / very last step is a true giveaway, promised." A 4-item ingredient
   list + 3-clause commentary is at least as faithful a parse as a 7-step pipeline.
4. Phrases 2 and 3 already exist verbatim as authenticated SalPhaseIon literals
   (2021), so for them the hint is *naming known objects*, not introducing operations
   — supporting the roadmap/dependency-list reading (our 2026-11-30 note; AppleLamps
   concede the "literals, not only instructions" tension is unresolved).
5. Corroborating chronology: yinyang is "the next phase" (msg 39237, 2025-04-28) and
   still unreached — a *stage marker*, not a password ingredient; consistent with the
   string being a map of milestones, not one recipe.

**Verdict: ordering = inferred from presentation.** Everything that leans on "the
creator said do these seven things in this order" leans on interpretation (β).

---

## 4. The earliest unverified assumption shared by multiple unresolved branches

**(α) Speech-as-manual** — that the Architect sentence's film-inherited numbers
(23 individuals/16 female/7 male → "23 ciphers / 16 encryptions / 7 intertwined
passwords") and its screenplay verbs ("return to the source codes… reinserting the
prime basics") literally specify the puzzle's remaining construction.

Why it is the earliest: it enters at phase 3.2 (reached 2019), before SalPhaseIon,
before every other interpretive commitment. Why it is shared: §12 item 1 (the "operation"
after 479 is read out of this prose), §12 item 2 (the "partition" exists only under it),
the community's intertwined-password and passport-XOR families, and **our own**
prime-slot grammar (23 markers = "the 23 ciphers"), 25-prime partition (FE block = that
sentence), and 7/16 keyword split all treat the numbers as load-bearing. Why it is
unverified: the creator authored the noun swaps but inherited the numbers and grammar
from the film; no decryption, checkpoint, or creator statement has ever confirmed that
anything in the puzzle numbers 23, 16, or 7. (AppleLamps' own 479 doc states the
overfitting risk; their reaudit shows the flagship passport-XOR "23/16/7" is actually
24/16/8 before a convenient zero-drop.)

Runners-up, each shared but later or narrower: (β) roadmap-as-pipeline (2023; §3);
(δ) chain1-acceptance (earliest link under everything Cosmic/Chain-4, including §12
item 3, but confined to that branch); (γ) streams-as-decodable-cipher (SalPhaseIon,
2021; carries item 5 and our Bifid frontier).

---

## 5. Assumption-removal exercise

Discard simultaneously: the **479 milestone**, **matrixsumlist-as-pointer**, and
**yinyang-as-mathematical-operation**. What unresolved problem remains *directly
supported by original artifacts*?

**The locked-container problem.** Entirely assumption-free and still open:
1. **p32_trailing** (96 B OpenSSL envelope, salt b45a5e3d827593ca) sits *inside* the
   creator-encrypted phase-3.2 plaintext — the strongest-provenance unopened object in
   the puzzle — and was bypassed by the community's entry route (which re-consumed the
   poster instead). No password for it has ever been creator-checkpointed.
2. **The SalPhaseIon page is a password-construction worksheet on its face**: two a–i
   digit fields (S91, S570), four decoded name-literals including `thispassword`, an
   `enter` insertion, all bracketed by sha256 instructions, plus its inner and 48-byte
   envelopes. The page's own grammar says: build a string from these objects, sha256 it,
   open the envelope. That reading needs no 479, no pointer semantics, no yinyang math.
3. **The creator's witnessed key vocabulary is authenticated on-chain**: the 2020-03-24
   commitment set verifies as k = sha256(stage string) with preimages = the literal
   149-digit VIC ciphertext ("part of the cipher" — the creator *signed* that this
   string is key material), the prize-address string ("do you beleive me you need
   it?"), and the raw/bit-reversed URL bytes (Neo pair). Construction vocabulary:
   {sha256(stage string), raw canonical bytes, bit reversal}. All artifact-level.
4. The **prize gate** (exposed pubkey) remains the free, exact oracle.

Also surviving without the three assumptions, as creator-stated facts rather than
operations: yinyang is a *named future stage* with a same-day/2-hour completion
property, and primes are *required somewhere*. What does NOT survive: the 479→yinyang
sequencing story, every matrixsumlist consumer search, the light/dark combine
ingredient, the 23/16/7 "partition," and the entire Cosmic/Chain-4 tree.

So the minimal, artifact-only statement of the open puzzle is: *construct, from the
SalPhaseIon page's own objects under the creator's witnessed vocabulary, the password
whose sha256 opens a creator envelope (salph_inner / env48 / p32_trailing) to a
LEGIBLE plaintext.* Everything else is scaffolding on top of that.

---

## 6. Creator statements that contradict or materially weaken the current model

Ranked by impact; ids = sowut-data.js.

1. **"It's the next phase, but I await the day someone finally gets there"** (39237,
   2025-04-28, re yinyang) + **"Once you hit a 'ying yang', you'll be able to solve it
   the same day"** (9599) + "2 hours max" (39224) + unreached as of 2026-03 (60314).
   Contradicts: (a) AppleLamps' "479 = yin-yang located"; (b) any model where yinyang
   is an *ingredient* of the password currently being searched (including our
   black86/white86 combine reading) — you cannot be currently consuming a stage the
   creator says nobody has reached; (c) any long post-yinyang pipeline.
2. **"Technically yes but Nope"** (23151, 2024-03-26 — are some hints no longer
   relevant? yes, and he won't say which). Directly weakens treating *all* roadmap
   phrases and hints as live operations: some are already consumed/obsolete. No model
   in either repo incorporates this statement.
3. **"Couple hours, and no"** (70336, 2026-09-01 — build time, not alone). Weakens
   every deeply-engineered reading (interlocking partitions, multi-layer grammars,
   33-step chains): the construction budget was a couple of hours on top of standard
   tools (OpenSSL, known ciphers, film text).
4. **"The '5' btc was never the actual prize. That was only a tiny fraction"** +
   hidden-laptop + **"My close friends have the best chance of solving it"** (66593/
   66568/66573, 2026-07-13, self-labelled hint). The remaining step is
   recognition-shaped (personal/semantic), not cryptanalytic — concordant with
   STATE_OF_PLAY's "missing idea, not missing computation," discordant with *all five*
   §12 items as framed.
5. **"Is internet still required to solve it? Nope"** (16624, 2023-11-24) + no
   logs/no monitoring (6497) + "we can't check that" (#8000). Kills door-as-webpage
   and any model requiring server-side validation of intermediates.
6. **The authenticated VIC plaintext itself: "THEPRIVATEKEYS" (plural)** vs the
   single-target scope of §12 item 4 — flagged SUPERSEDED by AppleLamps' own re-audit;
   five of their older certificates are Half-only.
7. **"Pfff. Coincidence."** (70307, 2026-09-01) — dismisses a then-current numerology
   claim; dataset note ties it to YOUWON/{1,4,21} (#70303) but reply_to is null and
   the target post is unarchived: treat as weakening item 5 only at DISPUTED tier.
8. **Silence as evidence**: "what about btcseed…?" went unanswered (2025-08 and
   2026-09-01). BTCSEED remains statistically supported but creator-unacknowledged;
   our R46 reading (BTCSEED labels FAED as content, don't decode the remainder) is the
   only frame consistent with both the statistics and the silence.

---

## 7. Verdict on the primary question

The authenticated model — spine, page bytes, on-chain layer — is correct and was
re-verified by two independent implementations (their verify.py 102 PASS; our oracle).
**The working model above that line is underdetermined rather than demonstrated
wrong**, and its weight rests on three assumptions none of which has creator
confirmation: speech-as-manual (α), roadmap-as-pipeline (β), streams-as-decodable (γ).
Statements 1–4 in §6 actively lean against the elaborate ends of (α) and (β).

Concretely, for our local frontier: the prime-slot grammar, 25-prime partition and
BTCSEED results survive as *verified structure* (they predict second artifacts and
pass pre-registered nulls), but their *semantics* — "the 23 ciphers," "the seed,"
"the zero class" — are (α)/(γ) readings and should be carried as such, not as
progression. The assumption-minimal frontier (§5) — page-grammar password construction
against the three unopened creator envelopes under the witnessed on-chain vocabulary,
with yinyang expected as a recognizable *stage* immediately after — is the only
formulation every original artifact supports and no creator statement undermines.
