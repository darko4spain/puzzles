# ROUND 72 — The 2023 Time Machine

**Objective:** Reconstruct the exact historical state of the GSMG.IO puzzle before Jrk's key 2023–2024 proximity statements (`PT #8352`, `#8446`, `#8796`, `#9599`, `#32579`), isolate creator-intended operations without later-stage contamination (`BTCSEED`/Bifid in June 2025; `1225 = 35²` in Sep 2026), statistically challenge whether `BTCSEED` is a planted verification marker vs meaningful plaintext, and test the strongest unresolved literal 2023 operations before checking the modern ledger.

---

## Executive Synthesis

1. **Critical Chronological Correction (Tracks A & B):**
   - Extracting raw Puzzle Telegram (`PT`) timestamps and `puzzlehunt/gsmgio-5btc-puzzle` GitHub issues/PRs ([round72_snapshots.py](../tools/round72_snapshots.py)) corrects a misimpression in Round 71: **`SalPhaseIon` (`dbbi`, `faed`, `matrixsumlist`, `lastwordsbeforearchichoice`, `thispassword`, `shabef`, `enter`), the `DBBI` prime-slot `b`/`be` discovery (`#7957`, `2021-12-12`), and Jrk's Christmas `"primes... zeroed out"` hint (`#8000`, `2021-12-26`) were ALREADY public before Snapshot 1 (`PT #8352`, `2023-01-12`)**.
   - What did **NOT** yet exist publicly in ANY 2023 snapshot (`#8352`, `#8446`, `#8796`, `#9599`):
     - The link between `DBBI`'s `23` `b`/`be` prime slots and the poster's **Yellow/Blue colors** (`#12932`, `2023-09-02`) and explicit count `9 Yellow / 15 Blue / 1 FEFEFE` (`#13203`, `2023-09-04`);
     - **`BTCSEED` / Bifid** (first public report `PT #43247–#43248`, **`2025-06-11`** — absent from ALL four snapshots including `#32579`);
     - **`1225 = 35²`** (`naddiseo #14`, **`2026-09-07`** — absent from ALL snapshots and absent from `PT`).
   - Meanwhile, **`#8352` (`2023-01-12`)**, **`#8796` (`2023-08-03`)**, and **`#9599` (`2023-08-06`)** respond directly to live community activity: `puzzlehunt` GitHub Issues `#1–#15`, `#FEFEFE` (`Issue #14`, `2023-06-28`), and `silver_anth`'s **`2023-08-05` decode of `X 2 S H 4 Y 0 Q B 15` as SafeNet Technologies' physical coordinates (`#9334–#9337`)**, which immediately preceded Jrk's `#9615` (*"My hat off to you"*), `#9599` (*"Once you hit a 'ying yang'..."*), and `#9629` (*"Partly"* passed Salvation).

2. **`BTCSEED` Challenge Verdict (Track D — Strong Rejection of English Body):**
   - Evaluating 11 pre-specified metrics strictly on the **unpatched body** (`FAED[4:285] + FAED[289:570]` / `BIFID[8:570]`, `N = 2000` MC replicates per model in [round72_btcseed_challenge.py](../tools/round72_btcseed_challenge.py)) violently rejects unconstrained English forward-Bifid models **`M3` (`7/11` Bonferroni & `7/11` FDR rejections)** and **`M4` (running *Alice in Wonderland* text, `6/11` Bonferroni & `7/11` FDR rejections)**:
     - Observed `IC_odd = 0.0504` vs English `0.0745` (`p = 0.0010, q = 0.0022`);
     - Observed `Pearson r_eng = 0.2991` vs English `0.9281–0.9294` (`p = 0.0010, q = 0.0022`);
     - Observed `odd_bigram_ll = -4.2650` vs running English `-2.5298` (`p = 0.0010, q = 0.0022`).
   - Instead, once `FAED`'s `{a..i}` multiset (`M1`, `8` df) or half-specific marginals (`M2`, `16` df) are conditioned on, **every Bifid-decoded odd-channel metric matches a pure random shuffle (`p = 0.61..0.98`)** — including `col2_frac = 0.3167` (`M1 = 0.3220, p = 0.834`), `IC_odd = 0.0504` (`M1 = 0.0499, p = 0.612`), and `odd_bigram_ll = -4.2650` (`M2 = -4.2643, p = 0.979`).
   - **Implication:** `FAED`'s Bifid body is statistically indistinguishable from random `{a..i}` permutations around an `8`-character `faed`/`aied` (`BTCSEED`) patch, **except** for two non-Bifid spatial features that **neither** planted-marker (`M0–M2`) nor English-Bifid (`M3–M4`) naturally explains without extra mechanisms: `FAED[538:570]` (`32`-char `e/g`-free tail, `p = 0.0010` across all models) and `M1`'s `z_half = +3.0373` (`p = 0.0040`).

3. **2023 Literal Operations & Solve Attempt (Tracks C & E):**
   - Executed `3` focused literal operation families from [round72_historical_solve.py](../tools/round72_historical_solve.py) over the pinned 2023 artifacts (`oracle.py` selftest certified `SELFTEST OK (md=sha256)`; byte-identity confirmed between `work/` and `hosterjack/ciphertexts/`):
     - **Family 1** (`PT #8000` `'primes... zeroed out'` + README L390 CyberChef `a..i→1..9` `To_Base(16)`): `printability = 0.25..0.46`, unreadable random bytes.
     - **Family 2** (`14×14` clean URL matrix `rs_bin`/`cs_bin`, `25`-prime `rs_tot`/`cs_tot` with FE=Blue `563/497` and FE=Yellow `490/570`, and `primes25` indexing `DBBI`/`FAED`/`SPEECH_WORDS`): produced only gibberish picks (filling the unlogged W-06 `14×14` gap cleanly).
     - **Family 3** (`56` strictly curated literal 2023 passwords × `raw/sha256hex` × `sha256/md5` × `3` blobs = `672` AES decrypts): **`4` random PKCS#7 padding passes (`~2.6` expected by `1/256` null), `0` printable hits**.

---

## Track A — Four Strictly Isolated Historical Snapshots (`2023–2024`)

Source: [puzzle-telegram-transcript.json](../data/downloads/applelamps-puzle/transcripts/puzzle-telegram-transcript.json), [issues_p001.json](../data/testnetbtc/sources/discussions/puzzlehunt/raw/issues_p001.json), [puzzlehunt/README.md](../data/testnetbtc/sources/puzzlehunt/README.md), verified via [round72_snapshots.py](../tools/round72_snapshots.py).

| Snapshot | Cutoff (`PT`) | Public Artifacts & Verified Decodes Available | GitHub `puzzlehunt` State | Private / Unpublished Evidence | Strictly Absent at Cutoff |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Pre-`#8352`** | `2023-01-12` `06:07:00` | Poster `14×14` (`gsmg.io/theseedisplanted`), Phases `1`–`3.2.2` (Architect speech + VIC), `SalPhaseIon` full text (`DBBI` `91`, `matrixsumlist`, `FAED` `570`, `lastwordsbeforearchichoice`, `thispassword`, `enter`, `shabef`, AES blobs `salph_inner` + `cosmic`), `DBBI` prime `b`/`be` spacing (`#7957`, `2021-12-12`), `#8000` `"primes... zeroed out"` (`2021-12-26`), `#FEFEFE` parity note (`#3715`, `2020-05-08`). | **Issues `#1–#7` + PR `#8`** (`2021-05-20`, `Naddiseo` adding full `SalPhaseIon` walkthrough & CyberChef recipes to `README.md`). | Discord group (`#5801`), private encoding hints prior to GitHub (`#7513`), `"not a delimiter matrixsumlist"` hearsay (`#7646`), `semaj`/`barrystyle` media `#8310–#8315` (`"scary specific"`, content missing from export). | Roadmap `#8446`, Issue `#14–#15`, `DBBI↔Yellow/Blue` (`2023-09-02`), `BTCSEED`/Bifid (`2025-06`), `1225=35²` (`2026-09`). |
| **2. Pre-`#8446`** | `2023-02-23` `18:20:03` | Snapshot 1 + Janusz Baran (`#8415–#8434`) computing `40585734329412479690520338541901772425587069158131163878976` (`int(URL)<<4`) + linking `fefefe` to `sumlist`; `semaj` `#8441` (`"i now understand the significance of this"` re: `#8311`). | Unchanged (**`#1–#8`**). | Same Discord / `semaj` `#8311` private insight. | **Roadmap binary `#8446`**, Issue `#14`, `DBBI↔Yellow/Blue`, `BTCSEED`, `1225=35²`. |
| **3a. Pre-`#8796`** | `2023-08-03` `16:34:24` | Snapshot 2 + **Decoded `#8446` roadmap** (`#8448`, `2023-02-24`: `yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyang...`) + Jrk reply **`#8483`** (`2023-04-07`, `👆🤷‍♂` pointing at `#8448`). | **Issues/PRs `#1–#15`:** incl. PR `#11` (`2023-04-25`), **Issue `#14`** (`2023-06-28`, `Steve502r` flagging `(254,254,254)` `"1 white square different"`), and **Issue `#15`** (`2023-07-22`, `Hilltopperjm` claiming `"Solution"`). | Solver `#8448–#8450` (same user as `#6508`); `Hilltopperjm` `#15` unverified claim. | `DBBI↔Yellow/Blue` (`#12932`), `9Y/15B/1FE` count (`#13203`), `silver_anth` SafeNet coords (`#9334`), `BTCSEED`, `1225=35²`. |
| **3b. Pre-`#9599`** | `2023-08-06` `08:12:13` | Snapshot 3a + Jrk `#8774–#8796` + **`silver_anth` `#9334–#9337` (`2023-08-05`) decoding `X 2 S H 4 Y 0 Q B 15` to SafeNet Technologies coords `51°52'28.0"N 4°24'23.2"E`** + solver `#9438–#9440` flagging `matrixsumlist` between `dbbi`/`faed` + `abbba = enter`. | Unchanged (**`#1–#15`**). | Private Discord progress: later confirmed at `#10398` (`2023-08-18`: `VrsN` passed `givetit` in Discord prior to Jrk's hint, triggering Jrk `#10423` `"😳 how?"`). | `DBBI↔Yellow/Blue` (`2023-09-02`), `9Y/15B/1FE` (`2023-09-04`), `BTCSEED`, `1225=35²`. |
| **4. Pre-`#32579`** | `2024-11-29` `05:28:47` | Snapshot 3b + `Naddiseo` PR `#16` (`2023-08-24`), **`#12932` (`2023-09-02`: Bryan Smith linking `DBBI` prime indices to poster Blue/Yellow)**, **`#13203` (`2023-09-04`: `9Y / 15B / 1 FEFEFE`)**, `#16624` (`2023-11-24`: internet NOT required), `#20223` (`2024-01-26`: `"Regular Bitcoin Private key"`), full `FAED` repost (`#28739`, `2024-11-02`). | **Issues/PRs `#1–#21`:** incl. `#17` (`wetdro` claim), `#18` (`X 2 S H 4 Y 0 Q B 15` summary), `#20` (`v0rl0x`), `#21` (`KrazzyK29`). | Telegram spam/claims (`kiber`, `#32528–#32533`); solver complaints that `DBBI`/`FAED` remained unsolved (`#32577`). | **`BTCSEED` / Bifid (`2025-06-11`)** and **`1225 = 35²` (`2026-09-07`)**. |

---

## Track B — Reconstructing the Creator's Causal Context

Exact causal chains from [round72_snapshots.py](../tools/round72_snapshots.py):

1. **`PT #8352–#8360` (`2023-01-12` — *"I checked a certain GitHub yesterday... You guys are really getting close"*):**
   - Preceded directly by `semaj`'s media post `#8310` → Jrk `#8311/#8315` (`"scary specific"`), `#8328` (`@barrystyle` `"specific hint"`), `Janusz` `#8329` (`"sumlist matrix -contains prime numbers"`), Jrk `#8330` (*"At least prime number is very important to get any further"*), and `Alex`'s `#8349–#8351` asking if odds were `< 2^-256`.
   - `#8352` acknowledges the `puzzlehunt/gsmgio-5btc-puzzle` repo (`#1–#8`), while **`#8354` (*"Focussing on the theory of everything is also still a valid path..."*)** directly callbacks `Alex`'s `2022-12-02` question `#8308` (*"...discover the physics Theory of Everything?"*) alongside Jrk's media reply `#8358` to `#8308`.
2. **`PT #8446` (`2023-02-23`, binary roadmap) & `#8483` (`2023-04-07`, `👆🤷‍♂`):**
   - Fulfilled `#8342`'s 2-month hint window, following `#8415–#8439` (`Janusz` on Yellow/Blue/`fefefe`/`4058573...`) and `#8440` (*"Any hints?"*). Note `#8438` (*"I'm staying out of this one 😅"*) actually replied to `semaj` `#8436`, **not** `Janusz` `#8434`.
   - Decoded at `#8448` (`SHA-256 = d13afe77dd6969a438e2020cc3df22e0e7d589ae88196caa9162c9168e25a018`): `yellowblueprimesmatrixsumlistlastwordsbeforearchichoiceyinyangwewontgiveawaythepassworditsinfrontofyoureyesbutyourenotseeingitverylaststepisatruegiveawaypromised`.
   - Solver `#8450` immediately identified the bottleneck: *"the biggest problem is still 'matrix sum list' so this hint doesn't help much"*; Jrk `#8483` pointed back to `#8448` without endorsing a specific parse.
3. **`PT #8796` (`2023-08-03` — *"Actually, the hardest part is done"*):**
   - Directly answered `#8791` (*"confirm if there is indeed a 3rd door that is yet to be found right?"*), right after two unarchived creator media posts (`#8792`, `#8793`) and **six weeks after Issue `#14` (`#FEFEFE`)** and **12 days after Issue `#15`**.
   - Target object expected next: resolving `"yellow blue primes"` / `"matrix sum list"` on what was already extracted (`SalPhaseIon` + poster).
4. **`PT #9599` (`2023-08-06` — *"Once you hit a 'ying yang', you'll be able to solve it the same day"*) + `#9627` / `#9629`:**
   - **Crucial precursor 14 hours earlier (`2023-08-05T18:24`):** `silver_anth` posted `#9334–#9337` decoding `X 2 S H 4 Y 0 Q B 15` as **SafeNet Technologies' coordinates**. Jrk responded specifically to `silver_anth` at `#9615` (*"My hat off to you, and you know why 🫡"*), told `#9605` *"No need [another URL]. You have all the info"* (`#9607`), remarked *"Something was solved rather... remarkable"* (`#9627`), and answered *"Partly"* to *"Has anyone passed the salvation part?"* (`#9629`).
   - Note that `#9629` (`"Partly"`) **predated** Bryan Smith's `2023-09-02` `DBBI↔Yellow/Blue` linkage (`#12932`), matching a state where `SalPhaseIon` non-AES tokens (`matrixsumlist`, `enter`, `lastwordsbeforearchichoice`, `thispassword`) were decoded, `DBBI` prime slots were noticed (`#7957`), `#FEFEFE` was flagged (Issue `#14`), yet neither `DBBI`/`FAED` nor the AES containers were unlocked.
5. **`PT #32579` (`2024-11-29` — *"If you guys got 1 microstep further, the puzzle will likely be solved the same day"*):**
   - Direct response to `X` `#32577` complaining *"for years we talk about the same things and cannot even understand/decipher dbbi or faed"*. Even `1.3` years after `#12932` (`DBBI↔Yellow/Blue`), the community still had **neither `BTCSEED`/Bifid nor a working `DBBI`/`FAED` decode** (`#32583`: `X` interpreted the microstep as reaching `"yinyang"`).

---

## Tracks C & E — Executing the Missing Literal 2023 Operations & Direct Solve Attempt

Using **only** pre-2025 artifacts in [round72_historical_solve.py](../tools/round72_historical_solve.py) (verified `oracle.py` selftest `SELFTEST OK (md=sha256)`; `salph_inner`, `p32_trailing`, and `cosmic` byte-identical between `work/` and `hosterjack/ciphertexts/`):

### 1. Operation Family 1 — Literal `PT #8000` (`"primes... zeroed out"`) + `README.md` Line 390 CyberChef Recipe
Applying `a..i → 1..9`, `'0' → '0'` → `To_Base(16)` → `From_Hex` directly on `DBBI` (`91`) and `FAED` (`570`):

| Operation Variant | Digits Len | Printability | ASCII Preview (first 32 bytes) | Hex Head |
| :--- | :---: | :---: | :--- | :--- |
| `DBBI` raw `a..i→1..9` (`b10→16`) | `91` | `0.45` | `!8.fF.QC...]...j+....Z......Y.Nm` | `21380d6646de514396caba5d` |
| `DBBI` `1`-based primes `→0` (`b10→16`) | `91` | `0.34` | `.}G&.......]...,.+.@....1a...f}.` | `1f7d4726db19b905c80ea35d` |
| `DBBI` `0`-based primes `→0` (`b10→16`) | `91` | `0.45` | ` ../r..._....Z7VZ..m.Io+:..]h...` | `20fd9e2f7202e4995f9087b1` |
| `DBBI` all `'b'→0` (`b10→16`) | `91` | `0.45` | `.}G&.Ts.b.!c&.9.8........#.D.bD.` | `1f7d4726db54730d62b12163` |
| `DBBI` strip `'b'` (`b10→16`) | `66` | `0.25` | `...K...../.M....*..~.....)..` | `04b7bc4bb7e3e2141e2fc74d` |
| `DBBI` base-`9` (`a..i→0..8`, `b9→16`) | `91` | `0.44` | `z.DX..X......Z.T....YN.K.q.r45..` | `7aeb4458f1175809cb90c3de` |
| `FAED` raw `a..i→1..9` (`b10→16`) | `570` | `0.34` | `....<4._ Bk..3...<....p.....-...` | `1bd5951d3c34f95f20426ba5` |
| `FAED` `1`-based primes `→0` (`b10→16`) | `570` | `0.39` | `.'.>..@y....\|..t}e. .X....Dr..{!` | `1b271b3effa14079a0b11ccd` |
| `FAED` drop `1`-based primes (`b10→16`) | `466` | `0.42` | `.~..cFAh.!.T.]Kr..I@...^.Do:.[IY` | `0a7e90c263464168cd210c54` |
| `FAED` `'b'→0` (`b10→16`) | `570` | `0.46` | `....;.m.4.I...{.P..z#6..6T... ..` | `1bd5951d3bd16d1c3407490a` |
| `FAED` `'g'→0` (`b10→16`) | `570` | `0.39` | `........$.V.#4y,$.....79....k..3` | `1bd4b0e6ea00079f240a56a0` |

### 2. Operation Family 2 — Clean `14×14` URL Matrix & `25`-Prime Sum Lists (`yellowblueprimes` + `matrixsumlist`)
> **Poster Sampling Note:** Sampling cell centers (`c*75+37, r*75+37`) of [puzzle.png](../data/repo-full/puzzle.png) misreads `(7,6)` as black (`(0,0,0)`) due to the overlaid rabbit's eye artwork (corner pixel `(c*75+5, r*75+5)` is `(255,255,255)`). Generating `bin_grid` from the true URL bits (`"gsmg.io/theseedisplanted" + "0000"`) recovers the exact historical matrices:

- `rs_bin = [6, 10, 8, 7, 6, 6, 5, 4, 9, 9, 7, 8, 7, 9]`, `cs_bin = [8, 10, 8, 10, 8, 7, 3, 6, 7, 5, 9, 6, 6, 8]`
- `rs_primes_tot = [24, 68, 53, 71, 100, 164, 106, 104, 96, 120, 61, 43, 42, 8]` (`sum = 1060`)
- `cs_primes_tot = [2, 36, 81, 59, 144, 102, 176, 114, 43, 106, 103, 47, 29, 18]` (`sum = 1060`)
- `FE=Blue` (`563 / 497`): `rs_B = [13,68,53,71,17,0,59,75,96,41,0,43,19,8]`, `rs_Y = [11,0,0,0,83,164,47,29,0,79,61,0,23,0]`
- `FE=Yellow` (`490 / 570`): `rs_B = [13,68,53,71,17,0,59,2,96,41,0,43,19,8]`, `rs_Y = [11,0,0,0,83,164,47,102,0,79,61,0,23,0]`

Using each list for direct 1-based (`mod` length) indexing into `DBBI`, `FAED`, and Architect speech words:
- `[rs_bin]` → `DBBI='fchbfffbccbhbc'`, `FAED='gfeegggdddeeed'`, `SPEECH='OF AN REMAINDER A OF OF SUM THE OF OF A REMAINDER A OF'`
- `[cs_bin]` → `DBBI='hchchbbbhbcffh'`, `FAED='efefeeegegdgge'`, `SPEECH='REMAINDER AN REMAINDER AN REMAINDER A IS OF A SUM OF OF OF REMAIN'`
- `[rs_tot]` → `DBBI='bgfcceigbgcfhh'`, `FAED='fidbgcfgaabaie'`, `SPEECH='OF WHICH SEDULOUSLY YOU PART THIS PRIVATE TAKE TO WISEMAN THUS HA'`
- `[cs_tot]` → `DBBI='befcfbbhfiefgb'`, `FAED='aabahegbafgcfg'`, `SPEECH='LIFE TO QUITE UNEXPECTED PLEASE THE YOU\'LL THIS HARMONY PRIVATE P'`
- `[primes25]` → `DBBI='bbbbbgaehgbhhfffccecebiaf'`, `FAED='aegecdhgcfgagacdabebgffeg'`, `SPEECH='LIFE IS SUM A UNBALANCED INHERENT OF PUZZLE EVENTUALITY MY EFFORT'`

### 3. Operation Family 3 (Track E) — Direct Curated 2023 Solve Attempt & Post-Hoc Ledger Comparison
We evaluated **`56` strictly curated literal strings** (Architect pre-choice quotes `hope`, `thechoiceisyours`, `theproblemischoice`, `therearetwodoors`, `whichbringsusatlasttothemomentoftruth`; literal poster sums `497563`, `563497`, `490570`, `1060`, `963`, `rs_tot_cat`, `cs_tot_cat`, `rs_Y_feB + rs_B_feB`, Janusz's URL integer; exact combinations + `lastwordsbeforearchichoice` / `thispassword` / `ourfirsthintisyourlastcommand` / `yinyang`) × `{raw, sha256hex}` × `{sha256, md5}` against `p32_trailing`, `salph_inner`, and `cosmic` = **`672` AES trials**: **`4` PKCS#7 padding passes (consistent with `~2.6` random `1/256` false passes), `0` printable (`>=0.75`) hits**.

**Post-Hoc Comparison Against Modern Research Ledger (`tested.md` & `GRAVEYARD.md`):**

| Round 72 Operation | Post-Hoc Ledger Status | Exact Citations & Novel Closure |
| :--- | :--- | :--- |
| `DBBI`/`FAED` prime zero-out + `To_Base(16)` (`Family 1`) | **Mostly previously tested** | [GRAVEYARD.md](../data/testnetbtc/SOLVE/GRAVEYARD.md) L40 (`EXT-E0042`), L42, L47 (`zero-merge`); explicitly logged here with raw printability `0.25–0.46` on `'b'→0`, `'g'→0`, `strip 'b'`. |
| `rs_bin`/`cs_bin` concats & `rs25`/`cs25` as passwords (`Family 2/3`) | **Previously tested** | [tested.md](../analysis/tested.md) L169 (`6108766549978798108108736759668`), L729/733 (`Gemini` `rs25`/`cs25` negative); `497/563/490/570` singletons & dialogue phrases in `L191`, [GRAVEYARD.md](../data/testnetbtc/SOLVE/GRAVEYARD.md) L62–65. |
| `14×14` prime-weighted `rs_tot`, `cs_tot`, `primes25` indexing `DBBI`/`FAED`/`SPEECH_WORDS` (`Family 2`) | **Newly executed cleanly** | Directly closes the `14×14` gap flagged at `W-06` ([GRAVEYARD.md](../data/testnetbtc/SOLVE/GRAVEYARD.md) L79) and the invalidated `sums_index.py` note ([tested.md](../analysis/tested.md) L177); all outputs unreadable. |
| Curated `497563`/`563497`/`490570` + `hope`/`theproblemischoice` + `rs_Y_feB+rs_B_feB` (`Family 3`) | **Partially new literal combos** | `theproblemischoice`, `thechoiceisyours`, `momentoftruth`, and Janusz's 59-digit integer had `0` matches in `tested.md` / `GRAVEYARD.md` — all tested `0/672` hits here. |

---

## Track D — Challenging the `BTCSEED` Assumption (`round72_btcseed_challenge.py`)

To separate `BTCSEED`-header engineering from alleged English content in `BIFID[8:570]`, all 11 metrics were computed strictly on the **unpatched `562`-char body** (`FAED[4:285] + FAED[289:570]`, `281` pairs) across **`N = 2000` Monte Carlo replicates** per model using `alice11.txt` (`95,959` clean 25-letter chars) as a zero-parameter English reference, with **Bonferroni** (`α = 0.05/11 = 0.00455`) and **Benjamini-Hochberg FDR (`q = 0.05`)** corrections:

### 1. Summary Table Across All Five Models

| Model | Fitted Params | Bonf Rejections (`p < 0.00455`) | FDR Rejections (`q < 0.05`) | `IC_odd` (`Obs = 0.0504`) | `r_eng` (`Obs = 0.2991`) | `odd_bg_ll` (`Obs = -4.2650`) | `col2_frac` (`Obs = 0.3167`) | `z_half` (`Obs = +3.0373`) | `eg_tail` (`Obs = 32.0`) |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **`M0`: Uniform `{a..i}` + 8c `BTCSEED` patch** | `0` | `5 / 11` | `7 / 11` | `0.0440 ± 0.0016` (`FDR* p=0.005`) | `0.3462 ± 0.1360` (`ok p=0.743`) | `-4.3792 ± 0.1274` (`ok p=0.371`) | `0.2215 ± 0.0248` (**`BONF** p=0.001`**) | `0.0146 ± 1.0191` (**`BONF** p=0.003`**) | `3.33 ± 3.82` (**`BONF** p=0.002`**) |
| **`M1`: Global `FAED` multiset + 8c patch** | `8` | `2 / 11` | `3 / 11` | `0.0499 ± 0.0011` (`ok p=0.612`) | `0.3173 ± 0.0854` (`ok p=0.829`) | `-4.2951 ± 0.1096` (`ok p=0.767`) | `0.3220 ± 0.0194` (`ok p=0.834`) | `-0.0090 ± 1.0080` (**`BONF** p=0.004`**) | `2.29 ± 2.73` (**`BONF** p=0.001`**) |
| **`M2`: Half-specific `FAED` + 8c patch** | `16` | **`1 / 11`** | **`1 / 11`** | `0.0502 ± 0.0010` (`ok p=0.705`) | `0.3275 ± 0.0819` (`ok p=0.700`) | `-4.2643 ± 0.1049` (`ok p=0.979`) | `0.3167` (`fixed`) | `+3.0373` (`fixed`) | `2.77 ± 3.11` (**`BONF** p=0.001`**) |
| **`M3`: Forward Bifid (*Alice* unigrams)** | `0` | **`7 / 11`** | **`7 / 11`** | `0.0746 ± 0.0046` (**`BONF** p=0.001`**) | `0.9294 ± 0.0200` (**`BONF** p=0.001`**) | `-3.4233 ± 0.0941` (**`BONF** p=0.001`**) | `0.2432 ± 0.0251` (**`BONF** p=0.004`**) | `0.0174 ± 0.9950` (**`BONF** p=0.002`**) | `2.70 ± 3.17` (**`BONF** p=0.001`**) |
| **`M4`: Forward Bifid (*Alice* running)** | `0` | **`6 / 11`** | **`7 / 11`** | `0.0745 ± 0.0042` (**`BONF** p=0.001`**) | `0.9281 ± 0.0250` (**`BONF** p=0.001`**) | `-2.5298 ± 0.0592` (**`BONF** p=0.001`**) | `0.2442 ± 0.0310` (`FDR* q=0.049`) | `-0.0065 ± 0.9897` (**`BONF** p=0.002`**) | `2.74 ± 3.14` (**`BONF** p=0.001`**) |

Additional body metrics (observed): `faed_chi2 = 45.45` (`M3 = 53.95 ok`, `M4 = 52.49 ok`, `M0 = 7.97 BONF**`), `exp_area = 1225` (`M3 = 1096.6 BONF**`, `M4 = 1101.3 BONF**`), `h_diff = +20` (`M1 = -0.06 FDR* q=0.048`, `M3 = +9.79 ok`, `M4 = +10.31 ok`), `adj_rep = 74` (`ok` across all 5 models, `p = 0.13..0.51`), `ev_autocorr = -0.0132` (`ok` across all 5 models, `p = 0.85..0.91`).

### 2. Interpretation & Multiple-Testing Accounting

1. **English Bifid (`M3`/`M4`) is decisively falsified as a body generator:** Once the `7`-char `BTCSEED` header (`+ P[7] = 'D'`) is removed, `BIFID[8:570]` exhibits neither English unigram correlation (`r = 0.299` vs `0.928`, `q = 0.0022`), nor English IC (`0.0504` vs `0.0745`, `q = 0.0022`), nor English bigram transitions (`-4.265` vs `-2.530`, `q = 0.0022`), nor the `{1,2,3}`-weighted sum (`1225` vs `1101`, `q = 0.0022`).
2. **Even `IC_odd = 0.0504` and `col2_frac = 0.3167` are algebraic shadows of `FAED`'s `{a..i}` weights:** Under **`M1`** (shuffling `FAED`'s `562` body characters randomly around the `8`-char `faed`/`aied` patch, `0` Bifid-plaintext parameters), **`IC_odd = 0.0499 ± 0.0011` (`p = 0.612`)**, **`col2_frac = 0.3220` (`p = 0.834`)**, and **`odd_bigram_ll = -4.2951` (`p = 0.767`)** match real `FAED` automatically because heavy `g = 107` (`(1,2)`) and `i = 75` (`(0,2)`) push Bifid projections onto column `2` `{I,G,N,S,X}`. Under **`M2`** (`16` df half marginals), `10/11` metrics pass (`p = 0.42..1.00`), leaving **only** **`eg_tail = 32` (`p = 0.0010, q = 0.0110`)** as an authentic spatial defect.
3. **What survives after stripping hindsight & multiple testing:**
   - Either **`FAED` was created directly in `{a..i}` and patched at 8 chars (`faed`/`aied`) to produce `BTCSEED`** as an intentional `7`-char Bifid verification header (explaining `M2` completely *except* `eg_tail = 32`, `FAED[538:570]`, and why `z_half = +3.04` exists); **or**
   - **`FAED` encodes a high-entropy/non-English payload in Bifid** whose spatial structure creates `z_half = +3.04` and `eg_tail = 32`, **or**
   - **`BTCSEED`/Bifid itself is an unintended or partial detour** (still unauthenticated by Jrk despite two direct questions in Telegram), and the 2023 intended operation acts cleanly on `SalPhaseIon` (`DBBI`/`FAED`/poster) without ever decoding `BTCSEED`.

---

## Supporting Scripts

- [round72_snapshots.py](../tools/round72_snapshots.py) — exact Telegram & GitHub chronological extraction for Tracks A & B.
- [round72_btcseed_challenge.py](../tools/round72_btcseed_challenge.py) — 5-model `N=2000` Monte Carlo unpatched-body comparison + Bonferroni/BH-FDR for Track D.
- [round72_historical_solve.py](../tools/round72_historical_solve.py) — 2023 literal operations (`PT #8000`, clean `14×14` `rs_bin`/`cs_bin`/`rs_tot`/`cs_tot` indexing, `672` curated AES decrypts) for Tracks C & E.
