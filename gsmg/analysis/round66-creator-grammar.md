# Round 66 — Creator Construction Grammar & Original Source Representations

**Date:** 2026-12-07
**Primary Target:** `p32_trailing` (`PT-phase32[2292:2422]`, 130 B CRLF-wrapped base64 / 96 B decoded / salt `b45a5e3d827593ca` / 80 B AES ciphertext).
**Companion Data Tables:**
- [creator-conventions.tsv](creator-conventions.tsv) (13 recurring vs. one-off creator conventions)
- [original-representations.tsv](original-representations.tsv) (49 byte-level representations with exact SHA-256s, provenance tags, and prior ledger coverage)
- [creator-evidence-integrity.tsv](creator-evidence-integrity.tsv) (36 key creator clues with UTC timestamps, edit flags, reply-target edit flags, and pre-edit corroboration)

---

## Executive Diagnosis

1. **The Creator's Grammar Breaks Precisely at `p32_trailing` (Track A + LOSO Validation):**
   - Across **all three** independently verified OpenSSL AES transitions (`ENV-phase2`, `ENV-phase3`, `ENV-phase32`), the creator follows two rigid invariants:
     1. **Identical crypto wrapper:** `UTF-8(password, no newline) → 64-char lowercase hex SHA-256 → openssl enc -aes-256-cbc -a -salt -md sha256` (`1`-round `EVP_BytesToKey(SHA-256)`, PKCS#7 padding).
     2. **Explicit inline assembly & formatting instructions immediately before the ciphertext:** `/(aaa, connected enf)`, `/(aBa, connected not enf)`, `--> parts 1..7 --> sha-256 -> dgst`, `/(aa,connected enf)`, plus an explicit `"ciphered with aes-256-cbc ... sha256"` line.
   - **Critical structural anomaly:** Immediately before `p32_trailing`, **every single one of those explicit inline markers disappears** — there is NO format tag (`/(...)`), NO part-ordering formula, and NO `"ciphered with..."` line.
   - Meanwhile, Leave-One-Stage-Out (LOSO) validation shows that **non-AES encoding layers are strictly one-off per stage** (CCW binary spiral, PNG rebus, IBM CP1141 + Beaufort, straddling checkerboard, L-R MP3 spectrogram): withholding any stage leaves the remaining stages **unable** to predict its classical/stego layer without stage-specific cues, whereas the AES wrapper IS 100% predictable across stages.

2. **Original Representations & `"source codes"` Audit (Track B):**
   - All 49 byte-level representations of original 2019–2020 website HTML/JS, Laravel forms, raw `follow_the_white_rabbit.png` vs. promotional poster `puzzle.png`, exact LF/CRLF base64 slices, decoded ciphertext bytes, plaintexts, riddle answers, concatenated passwords, and SHA-256 digests are cataloged in [original-representations.tsv](original-representations.tsv).
   - **Zero** creator messages across both Telegram exports (`58,476` `PT` messages + `52,913` `CG` messages) ever use `"source code"` or `"source codes"` to refer to a puzzle object. Its referent is strictly in-band (adapting *The Matrix Reloaded*'s `"return to the Source"`).
   - Dynamic Laravel CSRF tokens (`_token`) on `theseedisplanted` and `choiceisanillusion` (verified on Wayback `2020-11-12`) prove the raw HTML pages could **never** have been deterministic hash inputs in 2019.

3. **Boundary Inside `PT-phase32`, VIC Role, & Speech Role (Track C):**
   - Byte-exact anatomy of `PT-phase32` (`2,422 B`, Windows CRLF `\r\n\r\n` paragraph breaks) shows `p32_trailing` sitting 4 bytes (`\r\n\r\n`) after the straddling-checkerboard riddle line, with no bridging instruction.
   - **VIC sentence (`incaseyoumanagetocrackthistheprivatekeysbelongtohalfandbetterhalfandtheyalsoneedfundstolive`)** is best explained as a **reward/context statement** (explaining the 5 BTC / halving split as personal/family funds — corroborated by Jrk using `"better half"` for his spouse in `CG #42353`, `PT #39241`, `PT #60324`, and assenting `"Well spotted"` in `PT #3902` when a solver linked the 2020 halving transfer to `"better half"`), **not** an operational cipher instruction for `p32_trailing`.
   - **Architect speech** is best modeled as a **general endgame description / global roadmap** (explicitly referring back across the whole puzzle — `"return to the source codes"`, `"reinserting the prime basics"`, `"23 ciphers, 16 encryptions and or 7 intertwined passwords"`, `"brute forcing might be required"`), rather than a self-contained single-step recipe for `p32_trailing` alone.

4. **Creator Evidence Integrity & April 2019 Provenance of `p32_trailing` (Track D):**
   - **`PT #881` (`2019-05-18T16:31:02Z`, edited `2026-01-03T23:38:08Z`) is 100% text-verified:** Jrk posted an **unedited, byte-identical copy** 47 seconds later in the main Community Group (**`CG #32044`**, `2019-05-18T16:31:49Z`, `edited=None`), and solver `PT #49791` quoted it verbatim on `2025-10-03` before the 2026 edit flag.
   - **`p32_trailing`'s presence in April 2019 is retrospectively reconstructed, NOT directly witnessed by an April 2019 archive:** Earliest verbatim public quote is `2020-05-09` (`PT #3806`), earliest structural description (`"2 strings of base64 text at the end"`) is `2020-03-24` (`PT #2780–#2781`), earliest plausible mention (`"Last cipher"`) is `2019-09-25` (`PT #1485`), and earliest Wayback commitment of `ENV-phase3` is `2020-11-12` — while Jrk admitted in `PT #3384` (`2020-04-08`) that *"Quite some typos have been changed already"*. That `giveit` (the May 2019 typo) still decrypts `ENV-phase32 → PT-phase32 → p32_trailing` is strong circumstantial evidence that `ENV-phase32` was not re-encrypted under a fixed password, but it does not constitute a direct April 2019 byte capture.

5. **Track E Decision — Zero Experiments Executed:**
   - Auditing `analysis/tested.md`, `work/cands*.txt` (`49,708` unique candidates), `data/testnetbtc/reference/06_EXPERIMENT_COVERAGE.md`, `naddiseo` PR #15, and AppleLamps' `architect_source_prime_reinsertion_audit.json` confirms that **no** untested cryptographic operation simultaneously satisfies all three Track E authorization gates (demonstrated creator convention + specific unconsumed instruction + uniquely determined input representation). Per Track E, **0 experiments** were executed, and the exact unresolved semantic ambiguities are isolated below.

---

## Track A — Reverse-Engineering the Creator's Construction Grammar

### A.1 Complete 8-Point Reconstruction of Every Verified Transition

| Stage | 1. Exact Original Clue | 2. External Knowledge | 3. Intermediate Answer | 4. Authorized Transformation | 5. Exact Ordering & Normalization | 6. Final Crypto / Auth Operation | 7. Independent Verification | 8. Encountered, Not Consumed |
|---|---|---|---|---|---|---|---|---|
| **T0: Poster → Phase 1 URL** | 14×14 grid on `puzzle.png` / `follow_the_white_rabbit.png` + `"Follow the white rabbit"` (`alt` / `CG #28522`) | 8-bit ASCII, binary grid reading | `gsmg.io/theseedisplanted` | Modal color per cell (`black/blue=1`, `white/yellow/#FEFEFE=0`); CCW spiral from `(0,0)` down first; MSB-first 8-bit ASCII | 24 ASCII bytes + 4 trailing zero bits (`0000`) | None (plaintext URL) | Live HTTP 200 (2019–2020); reproduced on both `puzzle.png` & Wayback `follow_the_white_rabbit.png` | 24 blue/yellow cells (= byte LSBs); single `#FEFEFE` tile `(7,4)` (spiral 163); 4 trailing zero bits; printed poster text; QR code (`1GSMG1JC9...`) |
| **T1: Phase 1 → Phase 2 URL** | URL `theseedisplanted` + 8 PNG rebuses (`black_banking - war`, `blue_ca`, `blue_dig_i`, `blue_lock_lo`, `red_crypto_gic`, `red_n_you`, `red_open_lock_n_ing`, `red_t`) + hidden `<form action="/phase1verification">` | 1990 house track *"The Warning"* by Logic (lyrics after `"Phase two"`) | `theflowerblossomsthroughwhatseemstobeaconcretesurface` | Rebus → `"The Warning"` / `"Logic"`; select lyric line after `"Phase two"` | Lowercase, no spaces, no punctuation (`53` chars) | Server POST to `/phase1verification` (creator posted SHA-256 `5ac40783...` in `PT #225` for CSRF errors) | `PT #225` hash match reproduced; redirect to `/choiceisanillusion...` documented in `phase1.ipynb` | 8 PNG color distinctions (`black`/`blue`/`red`); exact form path `/phase1verification` |
| **T2: Phase 2 → `PT-phase2`** | `"1... are you looking for the private keymaker?" You come to me, without it... It'll grant the first part. /(aaa, connected enf)` + `Ciphered with aes-256-cbc /w base64 sha-256(password)` | *The Matrix Reloaded* Merovingian quote (`"Causality"`) | `causality` | Literal SHA-256 hex digest of answer as OpenSSL passphrase | `/(aaa, connected enf)` → lowercase, no spaces (`9` chars) → 64-char lowercase hex SHA-256 (`eb3efb51...`) | OpenSSL `aes-256-cbc -a -salt -md sha256` (`EVP-SHA256`, PKCS#7 `pad=8`) | Reproduced directly from Wayback `2020-11-12` `choiceisanillusion` (`PT-phase2` `648 B`, `e2f9dd65...`) | None in Riddle 1 itself |
| **T3: Phase 2.2 → `PT-phase3`** | `PT-phase2` (Mr. Robot `eps3.4`, `2name`, `3Moon`, `4How so mate?`, `#X2SH4Y0QB15#`, `worst gear`) + `choiceisanillusion` (Norton's theorem / Belikin / 4 rulers / `5binary`; `_green_ came _back_` / `row 1616`; Chess FEN + `buddhist forced to move`) + `--> parts 1..7 --> sha-256 -> dgst` | *Mr. Robot* (`SafeNet Luna HSM`), Norton→McAfee→Belize→JFK (`EO 11110`), Bitcoin Genesis coinbase headline, Chess (`Rc6` only non-mating move) | P1 `causality`; P2–4 `SafenetLunaHSM`; P5 `11110`; P6 `0x736B...6854` (rev Genesis uppercase hex); P7 `B5KR/.../3N1N2 b - - 0 1` | Reuse P1 unhashed; reverse Genesis headline before `0x`+UPPER hex; apply chess move `Rc6` preserving `0 1`; concat `1..7` → SHA-256 hex | Explicit inline tags: `/(aBa, connected enf)` on P2–6, `/(aBa, connected not enf)` on P7 (`227` chars total) → 64-char hex (`1a57c572...`) | OpenSSL `aes-256-cbc -a -salt -md sha256` (`EVP-SHA256`, PKCS#7 `pad=6`) | Reproduced directly from Wayback `2020-11-12` (`PT-phase3` `4,090 B`, `c4ad9455...`) | `# X 2 S H 4 Y 0 Q B 15 #` (resolved by community to SafeNet Rotterdam GPS `51°52'28.0"N 4°24'23.2"E`, redundant confirmation); `"Norton's theorem"` exact equation |
| **T4: Phase 3 → `PT-phase32`** | 3 riddles in `PT-phase3`: (1) `"the ...... is ours. The thinker's 1name... Definitely look into his works"`; (2) Cheshire cat `"How long is forever? ... add giveit in front"`; (3) `"fundamental limit to the precision..."` + `/(aa,connected enf)` ×3 + `aes-256-cbc base64 and a sha256 pw, yet again.` | Jacque Fresco (*The Future Is Ours*), *Alice* (`just one second`), Heisenberg's uncertainty principle | `jacquefresco`, `giveitjustonesecond` (author typo for `givetit`), `heisenbergsuncertaintyprinciple` | Concat `1||2||3` → SHA-256 hex | Explicit `/(aa,connected enf)` on all 3 (`62` chars lowercase, no spaces) → 64-char hex (`250f3772...`) | OpenSSL `aes-256-cbc -a -salt -md sha256` (`EVP-SHA256`, PKCS#7 `pad=10`) | Reproduced from `PT-phase3[726:4090]` (`PT-phase32` `2,422 B`, `b82afeb8...`) | `"Definitely look into his works might you have time."` |
| **T5: `PT-phase32[447:1986]` → Architect Speech** | `"... am I here? Wake up, you... I've designed you a beautiful strategic position. One for one, four for one."` | *The Matrix* (`"The Matrix has you"`), Beaufort cipher, IBM Code Page `1141` (EBCDIC) | Key `thematrixhasyou`; `1141` EBCDIC map | Encode Latin-1 bytes as CP1141/cp273 → 1,539 lowercase letters (`vtkvplme...`) → repeating Beaufort `(k - c) mod 26` | Lowercase ASCII, no spaces (`1,539` letters) | Classical substitution (Beaufort) after character-set re-encoding (CP1141) | Reproduced (`phase32_speech.txt`, `90829b51...`) | Entire decoded 1,539-letter speech (`wiseman above`, `hundred fourty`, `source codes`, `prime basics`, `23/16/7`, `yourselfself`, `ciaobellao`) |
| **T6: `PT-phase32` `VIC-DIGITS` → `VIC-SENTENCE`** | `"Raising the stakes without extra chances of winning. A fubcd-king & oracle-queen, thingky mvps, on a sad board but as wide as the first one seen."` | Straddling checkerboard (`"sad board"`, 10 cols `0..9`, prefix rows `1x`, `4x`) | Checkerboard alphabet `fubcdora/lethingkymvpszjqwx.` | Deduplicate key letters across 10-col board with blanks at `1,4`; decode 149 digits | 91 lowercase letters, no spaces | Classical straddling checkerboard | Reproduced (`incaseyoumanagetocrackthis...`, `2fbfbef7...`) | `"Raising the stakes without extra chances of winning"`; `"as wide as the first one seen"` (10 vs 14); decoded 91-letter VIC sentence |
| **T7 (Post-launch Side Quest): Decentraland → `SalPhaseIon` URL** | `PT #1710` (`"Go back to the first puzzle piece"`) + `PT #1743` (`-41,-17`) + `puzzlepiece.mp3` | Stereo `L-R` audio subtraction, spectrogram, ASCII hex | `HASHTHETEXT` + poster text `GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` | Strip spaces & dot from printed poster text (`59` chars, case-preserved) → lowercase hex SHA-256 | Case-preserved alphanumeric concatenation → 64-char hex (`89727c59...`) | SHA-256 URL path (`gsmg.io/89727c59...`) | Reproduced; Wayback `2024-11-23` page exists | `SalPhaseIon` page contents (`DBBI`, `FAED`, `salph_inner`, `cosmic`), `"Yellow has a number and so does Blue"` |
| **T-RR (Out-of-sample): April 1, 2019 Rickroll** | `CG #25986–#25988` (2 binary blobs: `4096` & `1272` bits) + in-band Caesar(+3) hints (`removethecorrecthint...`, `esrever`) | Binary→ASCII, Caesar(+3), Base64 | Reversed blob 2 (`BASE64aHR0c...`) + embedded blob 1 tail (`3cueW91...==`) | Strip in-band hints, reverse blob 2 binary, join `blob2 || blob1`, Base64 decode | Self-labeled (`BASE64` prefix) | Base64 → Rick Astley URL | Reproduced in Round 48 & verified against Jrk's `CG #26083/#26108` | None (self-contained April Fools prank) |

### A.2 Recurring Creator Conventions vs. One-Off Mechanisms

See [creator-conventions.tsv](creator-conventions.tsv) for the full structured 13-row register. Summary separation:
- **Multi-instance verified invariants (high predictive power):**
  1. OpenSSL `aes-256-cbc -a -salt -md sha256` (`1`-round `EVP-SHA256`, PKCS#7) keyed by **64-char lowercase hex `SHA-256(UTF-8 password, no newline)`** (`3/3` solved AES containers).
  2. **Explicit inline format/assembly notation** immediately preceding every solved AES container (`/(aaa, connected enf)`, `/(aBa, connected not enf)`, `--> parts 1..7`, `/(aa,connected enf)`, `"ciphered with..."`).
  3. **Literal crypto specifications paired with metaphorical/wordplay cipher cues** (e.g., `"beautiful strategic position"`, `"One for one, four for one"`, `"sad board"`, `"worst gear"`).
  4. **Reversal** as a recurring explicit transform (`Phase 2.2` Genesis hex, Rickroll `esrever`, `PT #8446` reversed 1,288-bit hint).
  5. **Accidental typos are noise, never clues** (explicitly disclaimed across `PT #866/#871`, `#1729`, `#1806`, `#3370/#3384`, `#5960`).
  6. **Redundant confirming clues & delayed asset reuse** (`#X2SH4Y0QB15#` confirming SafeNet; Phase 0 grid LSB colors; Phase 0 poster text reused in 2020; Rickroll & `SalPhaseIon` embedded-hint stripping).
- **One-off mechanisms (low cross-stage predictability):**
  - Every classical/encoding/steganographic stage uses a **unique, non-repeated mechanism** (14×14 CCW spiral; 8-PNG rebus; CP1141+Beaufort; straddling checkerboard; L-R MP3 spectrogram; `a/b` binary; `a-i/o` decimal).
  - Unhashed answer reuse (`Phase 2 → Phase 2.2 Part 1`) occurs **once** in the solved chain, and ciphertext reuse occurs **zero** times.

### A.3 Leave-One-Stage-Out (LOSO) Validation

Withholding each solved stage `S_i` in turn and inferring construction rules strictly from `S \ {S_i}`:

| Withheld Stage | Predictable from Other Solved Stages Without Arbitrary Choices? | What Rules Succeed | What Rules Fail / Require Stage-Specific Cues |
|---|---|---|---|
| **Phase 0** | **NO** | Reversal/binary ASCII & redundant markers exist elsewhere | Nothing in Phases 1–3.2 predicts a 14×14 CCW spiral grid starting down from `(0,0)` with color-mapped bits |
| **Phase 1** | **PARTIAL** | Lowercase concatenated lyric (`connected enf`), SHA-256 verification (`PT #225`) | Nothing in Phases 0, 2–3.2 predicts 8 colored PNG rebuses mapping to Logic's *"The Warning"* |
| **Phase 2 (`ENV-phase2`)** | **YES (wrapper & format); NO (riddle answer)** | Phases 2.2 & 3 predict the exact `sha256hex + EVP-SHA256` OpenSSL wrapper and `/(aaa, connected enf)` syntax with **0 free choices** | External *Matrix* riddle answer (`causality`) still requires solving the riddle text |
| **Phase 2.2 (`ENV-phase3`)** | **YES (wrapper & format); PARTIAL (assembly)** | Phases 2 & 3 predict `sha256hex + EVP-SHA256`, inline format tags, and numbered concatenation (`1..7`) | Nothing predicts unhashed reuse of Part 1 (`causality`) *except* the explicit `"1..7"` wording; nothing predicts `0x`+UPPER reversed Genesis hex without its riddle clues (`row 1616`, `worst gear`) |
| **Phase 3 (`ENV-phase32`)** | **YES (wrapper & format); NO (typo)** | Phases 2 & 2.2 predict `sha256hex + EVP-SHA256`, `/(aa,connected enf)` concatenation with **0 free choices** | Accidental `giveit` vs `givetit` typo was unrecoverable without brute force or `PT #867` |
| **Phase 3.2 Speech & VIC** | **NO** | Wordplay-based cipher naming & Matrix-quote completion appear in Phase 2 | Nothing in Phases 0–3 predicts Latin-1→IBM 1141→Beaufort or a 10-col straddling checkerboard; both required stage-specific in-band clues (`1for1,4for1`, `beautiful strategic position`, `sad board`) |
| **Decentraland → `SalPhaseIon`** | **PARTIAL (SHA-256 URL); NO (audio & exact strip rule)** | Lowercase hex SHA-256 of an alphanumeric string matches Phases 1–3 | Nothing predicts L-R MP3 spectrogram hex or stripping `.` while preserving mixed case (`GSMGIO...1GSMG1JC9...`) |

**LOSO Diagnostic Conclusion:**
The creator's grammar has **strong predictive power on the OpenSSL envelope layer (`sha256hex + EVP-SHA256`) and on explicit inline formatting**, and **near-zero predictive power on novel classical/encoding transforms unless explicitly cued in-band**. Consequently, the **total absence of inline format/assembly/cipher tags before `p32_trailing`** is a major structural signal: either `p32_trailing`'s password is already an exact, pre-normalized token (requiring no case/space tag), or its recipe lives outside `PT-phase32`'s immediate text (e.g., delayed cross-stage resolution).

---

## Track B — Original Representation Audit & `"Source Codes"` Investigation

### B.1 Byte-Level Inventory of All Original & Reconstructed Representations

The complete 49-row inventory — covering original 2019 website HTML/JS (`2019-04-22` homepage, `2019-04-28` `app.js`), Laravel form structure (`POST https://gsmg.io/phase1verification`, `_token`, `password`), original vs. modified pages (`2020-11-12` vs. `2026-04-05`), raw `follow_the_white_rabbit.png` (`350×350`, `1,958 B`) vs. `puzzle.png` (`1048×1556`, `29,931 B`), exact LF/CRLF base64 blocks, decoded raw ciphertext bytes, decrypted plaintexts, individual answers, concatenated passwords, SHA-256 digests, and unavailable 2019 server/Slack assets — is recorded in [original-representations.tsv](original-representations.tsv).

Key byte-level findings:
1. **Dynamic CSRF tokens disqualify raw 2019 HTML as deterministic hash inputs:** Both `theseedisplanted` and `choiceisanillusion` (`2020-11-12` Wayback) carry per-session Laravel `<meta name="csrf-token">` / `<input name="_token">` values. No solver in April 2019 ever received the same raw HTML byte stream twice.
2. **Line-ending provenance split:** `choiceisanillusion_2020-11-12.html` wraps `ENV-phase2` and `ENV-phase3` with Unix **LF (`\n`)**, whereas every decrypted plaintext (`PT-phase2`, `PT-phase3`, `PT-phase32`) — and therefore the embedded `ENV-phase32` (`3,364 B`) and `p32_trailing` (`130 B`) — uses **Windows CRLF (`\r\n`)**, proving the creator authored the plaintext files on Windows before encrypting with OpenSSL.
3. **Raw grid vs. promotional poster:** `gsmg.io/js/app.js` (`2019-04-28`) proves `/puzzle` served ONLY `<h1>GSMG MEGANIGMA || 5 BTC</h1>` + `follow_the_white_rabbit.png` (`350×350`, modal CCW spiral = `gsmg.io/theseedisplanted` + `0000`, single `#FEFEFE` cell at `(7,4)`), without the `"GSMG.IO 5 BTC PUZZLE CHALLENGE 1GSMG1JC9..."` text present on the Telegram poster `puzzle.png`.

### B.2 Contemporaneous Creator Usage of `"Source Codes"` & `"Prime Basics"`

- **[VERIFIED FACT]** Exhaustive search of all creator messages in `puzzle-telegram-transcript.json` (`58,476` msgs) and `CommunityGroup_2026-09-10_result.json` (`52,913` msgs):
  - `"source code"` / `"source codes"`: **0 puzzle-related occurrences** (only `CG #27625` `"not a fork from an open source project"` about the trading bot, and `PT #3390` quoting *The Matrix*'s `"source of your greatest strength"`).
  - `"reinsert"` / `"disseminat"`: **0 creator occurrences**.
  - `"prime"`: Confirmed as a puzzle aspect in `PT #5966` (`"You are at the prime part already???"`), `PT #8000` (`"prime numbers ... definitely an aspect which is required to proceed"`), and `PT #8330` (`"At least prime number is very important to get any further"`).
- **Conclusion:** `"return to the source codes ... allowing a temporary dissemination of the code you hopefully carry, reinserting the prime basics"` has **no external creator glossary**. In Round 40 & Round 65 we proved ~90% of this sentence is verbatim *Matrix Reloaded* dialogue (`"return to the Source, allowing a temporary dissemination of the code you carry, reinserting the prime program"`), with only **four creator edits**: `One → you`, `Source → source codes`, `+hopefully`, and `program → basics`.

### B.3 Prior Ledger Coverage Audit (Source-Code & Prime-Insertion Experiments)

Checking `analysis/tested.md`, `data/testnetbtc/reference/06_EXPERIMENT_COVERAGE.md`, `naddiseo` PR #15 `LEDGER.md`, `work/cands*.txt` (`49,708` unique candidates), and AppleLamps' audits establishes that the following representations have **already been tested negative** on `p32_trailing` (and/or prize keys):
- **Poster / Phase 0 as "source codes" + prime insertion/selection:** `tools/bitcol_prime_sums.py` (R14), `tools/prime_partition_1060.py` (R10), `tools/prime_select.py` (L7), `tools/round51_cell_matrix.py` (R51), `tools/round64_msl_roles.py` + `round64b_signed.py` (R64), and AppleLamps `creator_pipeline_poster_architect_audit.json` (162 unique scalars) — **all 0 hits**.
- **Pre-Beaufort 1,539-byte CP1141 / raw Latin-1 block as "source codes" + prime reinsertion/dissemination:** AppleLamps `architect_source_prime_reinsertion_audit.json` (168 candidate records / 132 unique scalars across raw + CP1141 transliteration × 2 index bases × 4 prime ops × 3 dissemination modes), R11 (`ebcdic_nibble.py`), R16 (`p32_accounting.py`) — **all 0 hits**.
- **Phase 3.2 strings, VIC digits/sentence, solved phase passwords & SHA-256 digests:** `work/cands1.txt`, `work/cands_selfhash.txt`, Hosterjack (`~288` Phase 3.2 strings, EBCDIC letters, VIC digits fwd/rev, FEN variants, 370k dictionary), `naddiseo` `campaign_01` (`~75k` trials) — **all 0 hits** (under printable-text and binary-key checks; only the unverified 1-byte-pad EVP-MD5 `OUT-chain1` WIF yields 79 high-entropy bytes).

---

## Track C — The First Unsolved Transition (`PT-phase32` → `p32_trailing`)

### C.1 Exact Byte-Level Boundary Inside `PT-phase32` (`2,422 B`)

| Byte Slice | Len (B) | Exact Content / Delimiter | Solved Status |
|---|---:|---|---|
| `[0:447]` | `447` | Architect intro (`328 B`) + `\r\n\r\n` + `... am I here? Wake up, you... I've designed you a beautiful strategic position. One for one, four for one.` (`111 B`) + `\r\n\r\n` | **Consumed** (`thematrixhasyou`, Beaufort, IBM `1141`) |
| `[447:1986]` | `1,539` | Latin-1 high-bit block (`974` bytes `>0x7F`) → CP1141 → Beaufort → `phase32_speech.txt` | **Decoded**; speech instructions **unconsumed** |
| `[1986:1990]` | `4` | `\r\n\r\n` | Delimiter |
| `[1990:2139]` | `149` | `VIC-DIGITS` (`15165943...112`) | **Decoded** → 91-letter `VIC-SENTENCE` |
| `[2139:2143]` | `4` | `\r\n\r\n` | Delimiter |
| `[2143:2288]` | `145` | `Raising the stakes without extra chances of winning. A fubcd-king & oracle-queen, thingky mvps, on a sad board but as wide as the first one seen.` | **Partially consumed** (key words + checkerboard); first sentence & width clause **unconsumed** |
| `[2288:2292]` | `4` | `\r\n\r\n` | Delimiter |
| `[2292:2422]` | `130` | **`p32_trailing`** (`64` b64 + `\r\n` + `64` b64, no trailing newline; decoded `96 B` = `Salted__` + salt `b45a5e3d827593ca` + `80 B` ciphertext) | **UNSOLVED** (0 format tags, 0 cipher tags) |

**Unconsumed Instructions Immediately Preceding `p32_trailing` (Including Outside the Speech):**
1. **In the VIC riddle (`[2143:2288]`):** `"Raising the stakes without extra chances of winning."` (poker bluff / raising difficulty without adding hints? or stakes = 5 BTC?) and `"but as wide as the first one seen"` (10 columns `0..9` vs. 14-wide Phase 0 grid — idle in the certified 10-column VIC decode; tested on 14-wide matrices in R64 with 0 hits).
2. **In the VIC plaintext (`[1990:2139]`):** `"In case you manage to crack this, the private keys belong to half and better half, and they also need funds to live."`
3. **In the Architect speech (`[447:1986]`):** `"return to the source codes allowing a temporary dissemination of the code you hopefully carry reinserting the prime basics after which you will be required to select from over twenty-three ciphers sixteen encryptions and or seven intertwined passwords to find the actual private key note that also brute forcing might be required"`.

### C.2 Evaluation of the Four Candidate Roles of the VIC Message

| Candidate Role | Assessment | Evidence For / Against |
|---|---|---|
| **(a) Direct operational instruction** | **Weak / Unlikely** | Contains no cipher name, encoding, key rule, or transformation verb. Testing the VIC string and `halfandbetterhalf` directly as passwords failed. |
| **(b) Description of the reward / prize policy** | **Strongest Fit** | Jrk repeatedly refers to his real-life spouse as `"better half"` (`CG #42353` `2020-04-22`: *"collecting my better half from work with the little one in the back"*; `PT #39241` `2025-04-28`; `PT #60324` `2026-03-04`). On halving day (`2020-05-11`, `PT #3902`), when solver `x7x7x7x6` wrote *"the half of prize went to better half"*, Jrk replied **`"Well spotted"`**. The clause *"and they also need funds to live"* reads as candid personal humor explaining why the prize halves every Bitcoin halving (announced `CG #28876`, `2019-04-21`). **Crucial discipline:** Do NOT assume the plural `"private keys"` fixes the plaintext format or byte length of `p32_trailing`. |
| **(c) Validation message** | **Moderate (Secondary)** | Confirms the straddling checkerboard was decrypted cleanly (`"In case you manage to crack this..."`), functioning as an immediate self-check of the VIC decode. |
| **(d) Clue referring to earlier puzzle material** | **Weak** | No earlier April 2019 stage mentions `"half"` or `"better half"`. (The later `DBBI ⊖ VIC → YOUWON` coincidence at offset 21 in `SalPhaseIon` remains contested and cannot be an April 2019 closed-world clue unless `SalPhaseIon` existed at launch.) |

### C.3 Architect Speech: General Endgame Description vs. Sequential Recipe for `p32_trailing`

- **[STRONG DEDUCTION] General endgame description (NOT a self-contained single-step recipe for `p32_trailing`):**
  1. **Scale mismatch:** The speech cites `"over twenty-three ciphers, sixteen encryptions and or seven intertwined passwords to find the actual private key note that also brute forcing might be required"` — describing a multi-stage endgame architecture far larger than a single 80-byte AES block, and explicitly referencing the **whole puzzle** (`"return to the source codes"`).
  2. **Film-skeleton constraint:** As proved in Round 40 and Round 65, the speech's verb sequence (`return to...`, `allowing a temporary dissemination...`, `reinserting the prime...`, `select from... 23... 16... 7...`) was **inherited from *The Matrix Reloaded*** and adapted by swapping nouns (`Source → source codes`, `program → basics`, `individuals/female/male → ciphers/encryptions/intertwined passwords`). Treating inherited screenplay verbs as literal sequential code instructions (`disseminate()` then `reinsert()`) has repeatedly tested negative (R14, R40, R51, R64, AppleLamps).
  3. **Absence of Phase 2/3-style inline formatting:** Every time the creator wanted a solver to assemble an immediate AES password from a stage's text, he wrote an explicit format/assembly rule (`/(aaa, connected enf)`, `--> parts 1..7 --> sha-256`). None appears here.

---

## Track D — Creator Evidence Integrity & April 2019 Provenance of `p32_trailing`

Full 36-message forensic audit is in [creator-evidence-integrity.tsv](creator-evidence-integrity.tsv). Three headline integrity findings:

1. **`PT #881` (`2019-05-18T16:31:02Z`) is 100% authenticated despite its `2026-01-03T23:38:08Z` edit flag `[VERIFIED FACT]`:**
   - 47 seconds after posting `PT #881`, Jrk posted the **exact same text unedited** in the main GSMG Community Group (**`CG #32044`**, `2019-05-18T16:31:49Z`, `edited=None`): *"In case the private key hasn't been found in 2019 we'll release a tiny hint at the start of 2020, that will be the final hint. Can the private key be retrieved without that hint? Yes."*
   - Confirmed again by solver `PT #49791` (`2025-10-03`, pre-edit). Thus `PT #881` is unimpeachable primary evidence that the May 2019 puzzle was declared solvable without any 2020 hint.
2. **Pre-edit corroboration splits reliable from contaminated clues `[VERIFIED FACT]`:**
   - **Verified stable despite late edit flags:** `#866` (`CG #31990`), `#879` (`CG #32043`), `#881` (`CG #32044` & `PT #49791`), `#1710` (`PT #3388`), `#6497` (`PT #7682`), `#8000` (`PT #10859`/`#10892`), `#8446` (`PT #8448`), `#9599` (`PT #10769` — **solver quote, NOT creator message**).
   - **Contaminated / unsafe to over-interpret:** `#39237` (replied-to solver message `#39233` was edited **4 months later** on `2025-08-27`); `#8569` (unedited reply, but `#8566` and `#8568` carry later edits `2025-09-22` and `2023-12-17`; `#8567` *"Maybe there where the hint for SalPhaselon..."* is unedited, so `#8569`'s `"No"` remains rock-solid!).
3. **Is `p32_trailing`'s presence in April 2019 directly evidenced or retrospectively reconstructed? `[VERIFIED FACT]`**
   - **Verdict: Retrospectively reconstructed (strongly supported, NOT directly archived in April 2019).**
   - Chronological chain of direct attestation:
     - `2019-05-18` (`PT #879`/`#887`): Confirms a team passed Phase 3 into Part III's stages (no mention of `p32_trailing`).
     - `2019-06-08` / `2019-08-08` (`PT #1021`, `#1380`): Solvers name `3.2` (`"I've been waiting"`), no mention of base64 tail.
     - `2019-09-25` (`PT #1485`, Ewout): `"Last cipher, need some more code/puzzle"` (first plausible allusion).
     - `2020-03-24` (`PT #2780–#2781`, `nieods` & `Detective Froz`): First explicit structural description (`"the encrypted text at the end of 3.2"`, `"That 2 strings of base64 text at the end?"`), followed by Jrk's unedited `PT #2918` (`2020-03-25`: `"There must at least be something hidden in there"`).
     - **`2020-05-09` (`PT #3806`, Detective Froz): Earliest verbatim public copy of `p32_trailing`'s exact 128 base64 characters.**
     - **`2020-11-12` (Wayback `choiceisanillusion_2020-11-12.html`): Earliest third-party web archive committing `ENV-phase3 → PT-phase3 → ENV-phase32 → PT-phase32 → p32_trailing`.**
   - **Server-mutation caveat:** Because Jrk confirmed in `PT #1726` (`2020-01-27`) and `PT #3384` (`2020-04-08`) that *"Quite some typos have been changed already"* on the server before `2020-11-12`, an April 2019 byte-for-byte guarantee does not exist. However, the fact that the May 2019 typo **`giveit`** still decrypts `ENV-phase32` to `PT-phase32` (ending in `p32_trailing`) strongly indicates `ENV-phase32` itself was left untouched from launch.

---

## Track E — Experiment Gate Evaluation & Ranked Hypotheses for `p32_trailing`

### E.1 Why Zero Cryptographic Experiments Were Executed

Under Track E, an experiment is authorized ONLY if simultaneously supported by:
1. A previously demonstrated creator convention,
2. A specific unconsumed instruction, AND
3. A uniquely or narrowly determined input representation.

**Unresolved Semantic Ambiguities Blocking Execution:**
- **Ambiguity 1 (Missing Key-Assembly Rule):** Unlike `ENV-phase2`, `ENV-phase3`, and `ENV-phase32`, `p32_trailing` has no inline format tag (`/(...)`), no part-ordering formula, and no explicit `"sha-256"` / `"aes-256-cbc"` line.
- **Ambiguity 2 (Underdetermined Referents):** `"return to the source codes"` has 0 external creator definitions and ≥4 competing referents (Phase 0 grid, raw 1,539-B CP1141 block, prior plaintexts/passwords, web page source), while `"reinserting the prime basics"` specifies neither which primes nor which insertion/zeroing semantics (and all literal variants on the poster grid and 1,539-B block already tested 0 in R10, R14, R40, R51, R64, and AppleLamps).
- **Ambiguity 3 (Cross-Branch Dependency Unknown):** `PT #8569` rules out `p32_trailing` being the `SalPhaseIon` entry hint, but leaves open whether `p32_trailing` is opened **before** `SalPhaseIon` (using strictly April 2019 closed-world clues) or **after/jointly with** `SalPhaseIon` (e.g., receiving a key derived at `"another door"` / `"yinyang"`).

Therefore, **0 experiments** were executed in Round 66.

### E.2 Ranked Hypotheses for `p32_trailing` (by Evidential & Grammatical Fit)

| Rank | Hypothesis | Grammar / Evidence Alignment | What Would Falsify or Advance It |
|---:|---|---|---|
| **1** | **H1 — Cross-Branch / Endgame Vault (`p32_trailing` is NOT unlocked by Phase 3.2 alone, but by a pre-formatted key produced after resolving `"return to the source codes"` + `"prime basics"` / `SalPhaseIon` / `"another door"`)** | **Best explains ALL anomalies simultaneously:** (a) why `p32_trailing` has **zero** inline format/assembly tags (its key is already an exact digest/token from another stage); (b) why `PT #8569` says `p32_trailing` is unfinished yet NOT the `SalPhaseIon` hint; (c) why `PT #2918` (*"something hidden in there"*) and `PT #7830–7834` (*"encrypted private key stored online"*) fit its `64–79 B` plaintext capacity; (d) why `SalPhaseIon` ends with an **identical-length** `96 B` (`80 B` ct) container (`salph_inner`)! | Advance by proving the exact producer of a single canonical 64-hex/fixed-format key from the `"prime basics"` / `"another door"` layer (or reconciling why `p32_trailing` and `salph_inner` share the exact `96 B` / `128` b64 geometry). |
| **2** | **H2 — April 2019 Closed-World Delayed-Consumption Key (key derived strictly from unconsumed April 2019 objects: `#FEFEFE` + 24 yellow/blue cells + Phase 3.2 speech, without `SalPhaseIon`)** | Strongly supported by **`PT #881`** (`CG #32044` verified unedited: solvable in 2019 without 2020 hints) and by Phase 0's raw `follow_the_white_rabbit.png` already embedding `#FEFEFE` and the 24 color cells in April 2019. Weakened only by the massive negative coverage of literal poster-prime & speech-slice transformations (R10, R14, R40, R51, R64, AppleLamps). | Advance ONLY if a genuinely new, non-redundant April 2019 closed-world rule (respecting creator simplicity — e.g., an overlooked in-band wordplay cue rather than complex arithmetic) uniquely specifies an untested key string. |
| **3** | **H3 — Non-OpenSSL-SHA256 KDF or Non-Standard Key Input on `p32_trailing` (e.g., `EVP-MD5` or raw key bytes, OR a two-key / split-key role paired with `salph_inner`)** | Explains why `p32_trailing` omits the explicit `"sha-256"` tag present on `ENV-phase2/3/32`, and notes the exact structural symmetry between `p32_trailing` (`96 B`, `80 B` ct) and `salph_inner` (`96 B`, `80 B` ct). Weakened by the `3/3` OpenSSL `EVP-SHA256` invariant across all solved AES stages and the fact that `EVP-MD5` produces 1/256 false positives (`OUT-chain1`/`OUT-chain2`). | Falsified if `p32_trailing` opens with printable/structured plaintext under `EVP-SHA256`; requires a pre-registered, non-padding-luck validation criterion (never 1-byte PKCS#7 noise). |
