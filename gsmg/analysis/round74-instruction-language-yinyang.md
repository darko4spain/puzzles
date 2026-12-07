# ROUND 74 — The Instruction Language and Yin-Yang Operation

**Objective:** Audit GSMG's primary instruction taxonomy and dependency graph (Track A), execute a pre-registered antiparallel `H1 vs H2_rev` fold test (Track B), map `FAED`'s `e/g`-free `tail32` and `d/h`-free `dh49` anomalies back into decoded `BIFID` space (Track C), audit the `29` deleted `I`/`O` symbols without testing new bit-maps (Track D), resolve literal `SHA` instructions (Track E), and construct at most two coherent multi-feature mechanisms (Track F).

---

## Executive Synthesis

1. **Track B (Antiparallel `H1 vs H2_rev` Fold) — REJECTED Under Pre-Registered Rule ([round74_antiparallel.py](../tools/round74_antiparallel.py)):**
   - Every pre-registered geometric statistic on `Rev285` and `Rev275` (`exact_eq`, `row_comp`, `col_comp`, `sq_comp`, `ai_sum8`, `max_row_run`, `max_sum8_run`) fails `p < 0.01` under BOTH `N_half` and `N_zone` (`p = 0.135..0.951`, BH-FDR `q = 0.540..0.951`), and `col_comp`/`sq_comp`/`ai_sum8` do not outperform forward alignment. Rejected without rescue transforms.
2. **Track D (`I`/`O` Deletion Audit) — Unsubstantiated & Self-Contradictory ([round74_track_cd.py](../tools/round74_track_cd.py)):**
   - **`7 / 300`** letter pairs in `BIFID[1::2]` sum to `29` (`285 → 256`: `D+P, I+O, E+G, G+K, G+U, A+P, P+R`). Removing `(I, O)` shows no significant prime alignment (`p = 0.14..0.67`), poster-marker alignment (`1/25`), or spatial clustering (`p = 0.073`, `0.143`).
   - **Critical Contradiction:** Pair index **`k = 4` (`BIFID[9] = 'O'`) sits directly INSIDE `SHAKMODEST` (`k = 0..9`)**, breaking `SHAKMODEST` into `SHAKMDEST`. Deleting `I`/`O` is therefore a post-hoc length-256 convenience rather than a creator-authorized rule.
3. **Track C (Decoded-Space Constraint Mapping of `tail32` & `dh49`):**
   - `FAED[538:570]` (`tail32` = `H2[253:285]` → `BIFID[506:570]`) forces `col(odd) ∈ {1, 2}` to **`0/8`** whenever `sel ∈ {B, E}`, vs **`15/24`** for `sel ∈ {D, C}` (**`Fisher p = 0.00231`**), suppresses `{B,E}` to `25.0%` (`8/32` vs `45.5%`), and lands cleanly on the final two rows (`{14: 13, 15: 16}`) of `16×16` `even256`.
   - `FAED[63:112]` (`dh49` = `H1[63:112]` → `BIFID[126:224]`) strips **Row `4` (`V,W,X,Y,Z`) completely to `0/49`** (vs `19/236` outside).
4. **Tracks A & E (Instruction Language & `SHA` Resolution):**
   - `"our first hint"` in `shabefourfirsthintisyourlastcommand` resolves chronologically to `CG #28522` (`2019-04-19`: *"Follow the white rabbit. 😉"*) or the Stage 0/1 URL action (`HASHTHETEXT` on poster footer → `url`, which IS literally *"your last command"* before entering `SalPhaseIon`), while **`ans` in `shabefanstoo`** and **`matrixsumlist` consumer** remain unauthenticated/unresolved. Testing `12` exact previously uncovered double-`SHA256` and concatenated `SHA256(firsthint)+SHA256(ans)` consequences via certified `tools/oracle.py` (`SELFTEST OK (md=sha256)`) gave **`0/144` hits** (`3` noise padding events).

---

## Track A — Instruction Taxonomy & Dependency Graph

Exact positions inside `work/salphaseion-raw.txt` (`1,075` tokens = `2,149` chars) alongside Telegram/GitHub dates (`CG` / `PT`):

### 1. Classification Table (`12` Core Tokens & Clues)

| Token / Clue | Primary Source & Date | Offset / Span | Class | Input / Target Known at Time? |
| :--- | :--- | :--- | :--- | :--- |
| **`removethecorrecthint...`** | `CG #25987` (`2019-03-31`, Rickroll Blob 1) | Embedded in April 1 `esrever` blob | **Precedent Meta-Command** | Resolved internally inside Rickroll (`CG #26108`); precedent for stripping `enter` & hints. |
| **`matrixsumlist`** | `SalPhaseIon` raw (`2021-03` PT `#6508`) | `91..194` (`104` `a/b` bits) | **Command / Operation Label** | Operates on `14×14` prime-labelled poster (`#6509 → #5969`); **consumer & output format UNRESOLVED**. |
| **`lastwordsbeforearchichoice`** | `SalPhaseIon` raw (`2021-05` PT `#7667`) | `766..828` (`63` `a-i+o` dec, `z`-delimited) | **Reference / Password Phrase** | Points to *Matrix Reloaded* pre-door speech / juncture; **literal quotes exhausted (`0` hits)**. |
| **`thispassword`** | `SalPhaseIon` raw (`2021-05` PT `#7667`) | `830..858` (`29` `a-i+o` dec, `z`-delimited) | **Reference / Deictic Tag** | Binds to adjacent `lastwordsbeforearchichoice` or the following envelope pair. |
| **`z`** | `SalPhaseIon` raw | `765`, `829`, `859` | **Delimiter** | Brackets ONLY the two base-10 hex password-phrase fields (`766..828`, `830..858`). |
| **`shabefourfirsthintisyourlastcommand`** | `SalPhaseIon` raw (`2021-04` PT `#7572`) | `860..894` (`35` chars plain text) | **Meta-Instruction (`SHA256` + Reference)** | `shabef` = `SHA256` (`a=1..i=9`); *first hint* = `CG #28522` *"Follow the white rabbit"* or Stage 0 poster; *last command* = `HASHTHETEXT` (hash poster footer to get SalPhaseIon URL). |
| **`enter`** | `SalPhaseIon` raw (`2021-05` GH `#6`) | `959..998` (`40` `a/b` bits) | **Delimiter / Seam Command** | Splits `blob1` (`895..958`) from `blob2` (`999..1062`); stripping `enter` joins one valid `96`-byte `Salted__` AES blob. |
| **`shabefanstoo`** | `SalPhaseIon` raw (`2021-04` PT `#7572`) | `1063..1074` (`12` chars plain text) | **Instruction (`SHA256` on `ans`)** | **`ans` reference UNRESOLVED** (`INCASE...`, `YOUWON`, `SHAKMODEST`, Stage 1/2/3 answers, or double-`SHA256`). |
| **`zeroed out`** | `PT #8000` (`2021-12-26`) | Creator chat hint | **Operation Directive** | Exact operand unstated (`o=0` in decimal register; or primes/letters zeroed in `DBBI`/`FAED`). |
| **`yinyang` / `ying yang`** | `PT #8446` (`2023-02-23`), `#9599` (`2023-08-06`), `#39237` (`2025-04-28`) | Roadmap item `4`; unreached stage name | **Stage / Validation Milestone** | Unreached (`PT #39224`, `#60314`); *"next phase"* reached after unlocking an earlier step. |
| **`BTCSEED`** | `BIFID[0:7]` (`2025-06-11`, `PT #43247`) | Derived from `DBBI`+`FAED` (`0..6`) | **Validation Marker / Header** | Verified Bifid decrypt head (`DBIFHCEGA`); unauthenticated by Jrk; body `IC_275` is non-English (`Round 72`). |
| **`SHAKMODEST`** | `rev(BIFID[1:20:2])` (`2026-10-13`, `turjaun` `070`) | Derived `0`-based odd `[1..19]` | **Candidate `SHA` Instruction** | Uniquely selects `DBIFHCEGA` among `9!` keys (`Round 73`); unauthenticated; broken by `I/O` deletion (`k=4`). |
| **`YOUWON`** | `LEAD91 − VIC91 (mod 26)` (`2025/2026`) | Offset `21..26` of mod-26 difference | **Post-hoc / Contested Marker** | Reproduces deterministically (`Round 73`); `0/100k` VIC shuffles, yet `64`-char tail yields `0` hits (`Exp 071`). |

### 2. Dependency Graph (Commands, Operands, References, Delimiters, Validation)

```mermaid
flowchart LR
    Poster["14x14 Poster + Spiral URL\n(Stage 0, Verified)"] -->|"HASHTHETEXT (Audio)"| SalURL["SalPhaseIon Page\n(1,075 tokens, Verified)"]
    Poster -->|"25 Primes + #FEFEFE"| YBP["yellowblueprimes\n(497/563 vs 484/479)"]
    YBP -->|"UNRESOLVED Consumer"| MSL["Command: matrixsumlist\n(offset 91)"]
    SalURL -->|"Bifid(DBBI[:9], FAED)"| BIF["BTCSEED (Validation) + SHAKMODEST\n(Unauthenticated by Creator)"]
    SalURL -->|"z-Delimiters"| LWA["Ref: lastwordsbeforearchichoice\n+ thispassword (Exhausted Literals)"]
    SalURL -->|"shabef...lastcommand"| SHA1["Instruction: SHA256\n(First Hint / Last Command)"]
    SalURL -->|"Strip 'enter' (Seam)"| ENV["salph_inner (96B Salted__) +\np32_trailing + Cosmic"]
    SHA1 -->|"shabefanstoo (ans=?)"| ENV
    LWA -->|"Missing Passphrase?"| ENV
    MSL -.->|"Expected Link?"| ENV
    ENV -->|"UNREACHED Milestone"| YY["yinyang ('Next Phase')"]
    style MSL fill:#fff3cd,stroke:#856404
    style LWA fill:#fff3cd,stroke:#856404
    style YY fill:#f8d7da,stroke:#721c24
```

---

## Track B — Antiparallel Geometry Test (`round74_antiparallel.py`)

Pre-registered rejection threshold: **Bonferroni `α = 0.05 / 5 = 0.01` under `N_zone`**, AND reverse alignment must beat ordinary forward alignment (`H1` vs `H2`). Evaluated across **`N = 10,000`** replicates for both full `285` pairs and non-header `275` pairs:

| Metric | `Rev285` | `Fwd285` | `N_half p285` | **`N_zone p285` (`q285`)** | `Rev275` | `Fwd275` | **`N_zone p275` (`q275`)** |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: | :--- |
| **`exact_eq`** (`H1[k]==H2_rev[k]`) | `34` | `30` | `0.4541` | `0.4233` (`0.733`) | `27` | `28` | `0.8537` (`0.947`) |
| **`row_comp`** (`row sum == 1`) | `154` | `144` | `0.1630` | `0.1650` (`0.733`) | `134` | `140` | `0.7884` (`0.947`) |
| **`col_comp`** (`col sum == 4`) | `61` | `66` | `0.6053` | `0.6118` (`0.733`) | `60` | `64` | `0.5571` (`0.947`) |
| **`sq_comp`** (`row=1 & col=4`) | `30` | `30` | `0.6560` | `0.6389` (`0.733`) | `30` | `30` | `0.5951` (`0.947`) |
| **`ai_sum8`** (`a..i` sum to `8`) | `29` | `31` | `0.6619` | `0.6415` (`0.733`) | `26` | `29` | `0.7967` (`0.947`) |
| **`max_row_run`** | `8` | `6` | `0.4629` | `0.4603` (`0.733`) | `10` | `6` | `0.1351` (`0.540`) |
| **`max_sum8_run`** | `2` | `2` | `0.9504` | `0.9514` (`0.951`) | `2` | `2` | `0.9466` (`0.947`) |
| **`MI_bits`** | `0.174` | `0.172` | `0.5471` | `0.5582` (`0.733`) | `0.250` | `0.172` | `0.0392` (`0.314`) |

**Verdict:** **REJECTED.** Not one metric survives `p < 0.01` under `N_zone` (`min q = 0.314`), and reverse interior alignment actually scores *lower* than forward alignment on `exact_eq`, `row_comp`, `col_comp`, and `ai_sum8`.

---

## Track C — Decoded-Space Mapping of `tail32` and `dh49` (`round74_track_cd.py`)

1. **`FAED[538:570]` (`H2[253:285]`, `tail32`) → `BIFID[506:570]` (`pairs 253..284`):**
   - `BIFID even (sel)` = `DEBBCCCDDDDCCDDDEDEDBDCCDEDDDDCE` (`D:16, C:8, E:5, B:3` — `{B,E}` drops to `25.0%` vs `45.5%` in `pairs 0..252`).
   - `BIFID odd (pay)` = `ELLAPPMXXRGBMNRDCWAHTIQPOFHGXPIL`; reversed = **`LIPXGHFOPQITHAWCDRNMBGRXXMPPALLE`** (no coherent English/hex prefix).
   - **Exact Coordinate Law:** `e=(1,1)` and `g=(1,2)` forbidden in `H2` **iff** `col(sel) == 1` (`B,E`) forces `col(odd) ∉ {1, 2}`. In `tail32`, the `2×2` contingency `(sel ∈ {B,E} vs {D,C}) × (col(odd) ∈ {1,2} vs else)` is **`[[0, 8], [15, 9]]`** (**exact one-sided `Fisher p = 0.00231`**), contrasting sharply with `76/115` (`66.1%`) in `pairs 0..252`.
   - **Framing in `16×16` `even256`:** Contains `29` non-`I/O` characters occupying **rows `14` (`13` chars) and `15` (`16` chars = `100%` of the final row)**. Thus `tail32` functions visually/structurally as a low-`{B,E}` / col-`{1,2}` boundary restriction on the final `32` pairs (the bottom `2` rows of `16×16`).
2. **`FAED[63:112]` (`H1[63:112]`, `dh49`) → `BIFID[126:224]` (`pairs 63..111`):**
   - `BIFID even (sel)` = `BEEEDBCBBCEBEEBBEDDDECCECCCCCBDCCCBEECEECCBBEEEDE`; `BIFID odd (pay)` = `NMDAORPGQOGSNSLTSAPUSPRANKSDNEKKTLRNNCGLNUSGSINUF`.
   - **Exact Coordinate Law:** Because `sel ∈ {C,E}` already excludes `row 4` (`V..Z`) across all `FAED`, forbidding `d=(0,0)` and `h=(0,4)` in `H1` means `sel ∈ {D,B}` cannot pair with `row(odd) ∈ {0, 4}` → **Row `4` (`V,W,X,Y,Z`) is `0 / 49` across the entire span** (vs `19/236` outside). Maps to `46` non-`I/O` chars across `16×16` rows `{3:6, 4:16, 5:16, 6:8}`.

---

## Track D — Complete Audit of the `29` Removed `I`/`O` Symbols

- **Exact Source Mapping (`13 I + 16 O = 29`):** Because `I = (0,2)` and `O = (2,3)` in `DBIFHCEGAKLMNOPQRSTUVWXYZ`, `I` arises **exclusively** from `(H1 ∈ {c,d}, H2 ∈ {g,i})` (`(c,i):5, (d,i):3, (c,g):3, (d,g):2`) and `O` arises **exclusively** from `(H1 ∈ {g,i}, H2 ∈ {a,f})` (`(g,a):5, (g,f):5, (i,f):5, (i,a):1`).
- **Look-Elsewhere Baseline:** **`7 / 300`** pairs of distinct letters in `BIFID[1::2]` sum to `29` (`285 − 29 = 256`): `(D,P)`, `(I,O)`, `(E,G)`, `(G,K)`, `(G,U)`, `(A,P)`, `(P,R)`.
- **Evaluated Structural Correspondences:**
  1. **Primes:** `7/29` at 0-based `k` (`p = 0.430`), `9/29` at 1-based `k+1` (`p = 0.138`), `10/29` at `2k+1` (`p = 0.650`), `4/29` at `285+k` (`p = 0.669`) — all chance-consistent.
  2. **Zeroing / Base58:** Visually echoes Bitcoin Base58 (`I/O` excluded alongside `0/l`) and `SalPhaseIon`'s `o=0` decimal register, **yet NO primary clue mentions removing `I` and `O` from `285`**.
  3. **Boundaries (`SHAKMODEST` Clash):** **`k = 4` (`BIFID[9] = 'O'`, from `FAED[4]='g'`, `FAED[289]='a'`) sits INSIDE `SHAKMODEST` (`k = 0..9`)** — deleting `I`/`O` mutates `SHAKMODEST` into `SHAKMDEST`! Additionally `4` removals sit before `Z@48`, `3` inside `dh49`, and `3` inside `tail32` (`k = 274, 277, 283`).
  4. **Clustering (`k = 231, 232, 233, 236, 237`):** Gap variance `118.46` vs null `75.46 ± 28.15` (`p = 0.0728`); max-in-10-pair-window `5` vs `3.84 ± 0.69` (`p = 0.1427`) — insignificant.
  5. **Poster / `DBBI` Markers:** Only `1 / 25` overlap (`k = 191`).

**Conclusion (Track D):** `I`/`O` deletion is a retrospective length-`256` target fit that lacks primary clue authority and **destroys `SHAKMODEST`**.

---

## Track E — Resolving the Literal `SHA` Instructions

Separating syntactic roles of `shabefourfirsthintisyourlastcommand` (`offset 860`), `shabefanstoo` (`offset 1063`), and `SHAKMODEST` (`rev(BIFID[1:20:2])`):
1. **Literal Operands vs Password Transformations:** `shabef` = `SHA256` (`a=1..i=9` → `b=2, e=5, f=6`, confirmed across `Phase 1–3.2` SHA-256 KDF conventions). Neither `"secondanswer"` nor `"ourfirsthint"` is a standalone secret token; `shabefourfirsthintisyourlastcommand` states an equivalence/meta-rule (`"our first hint"` `"Follow the white rabbit"` / Stage 0 poster `=` `"your last command"` `HASHTHETEXT` on poster footer to derive the SalPhaseIon URL), telling solvers the input format is `SHA256(...)`.
2. **Unestablished References:** Both **`ans`** inside `shabefanstoo` and **`matrixsumlist`’s target** remain unestablished by primary text (`Discovery #72`/`#75` proved the `7`-part concatenation includes unresolved references).
3. **Exact Uncovered Oracle Test (`oracle.py --selftest work`: `SELFTEST OK (md=sha256)`):** Testing the `12` literal double-`SHA256` (`"followthewhiterabbit"`, `"hashthetext"`, poster footer, `"kmodest"`, `"KMODEST"`, `"removethecorrecthint"`) and concatenated `SHA256(firsthint) + SHA256(ans)` (`INCASE...` / `kmodest`) consequences against `salph_inner`, `p32_trailing`, and `cosmic` yielded **`144` AES trials, `3` random padding passes, `0` hits**.

---

## Track F — At Most Two Coherent Mechanisms (Feature Scorecard)

| Feature (`9` Targets) | **Mechanism 1: `SalPhaseIon` Dual-Object (`Yin`/`Yang`) Two-Channel Engine** | **Mechanism 2: Unified In-Band Instruction & Envelope Script (No `I/O` Deletion)** |
| :--- | :--- | :--- |
| **`BTCSEED`** | **Explained natively:** Verified `7`-char prefix marker of `DBBI`-keyed Bifid over `{a..i}` `FAED`. | **Explained natively:** Same verification tag confirming `DBBI` → Bifid `5×5` square. |
| **`SHAKMODEST`** | **Explained natively:** `10`-char reversed `0`-based odd-index header selecting `DBIFHCEGA` uniquely (`9!` census) when kept intact (`no I/O drop`). | **Explained natively:** Matches literal `shabef*` instruction grammar (`SHA` command naming `KMODEST` operand), preserved intact ONLY without `I/O` deletion. |
| **`YOUWON`** | Unexplained (external `LEAD91 − VIC91 mod 26` artifact). | Partially ungrounded (`YOUWON` uses `DBBI` directly rather than Bifid key square). |
| **`{B,C,D,E}` channel** | **Algebraically forced** (`row ∈ {0,1}` in `FAED`), yielding a `2`-bit/pair stream carrying `cols {4,9} × {B,D}` order drift (`Exp 076`). | Secondary algebraic effect of restricting `FAED` to `DBIFHCEGA[:9]`; not a raw scalar (`Exp 070` `16.77M` falsified). |
| **`256`-symbol rail** | **Contradicted / Rejected** (`I/O` removal breaks `SHAKMODEST` at `k=4`, `7/300` pairs sum to `29`). | **Rejected** (`SHAKMODEST` requires full `285`-pair rail without dropping `I`/`O`). |
| **`H2` `eg_tail`** | **Partially explained:** Second half `H2` acts as an independent `{a..i}` object (`MI = 0.172 bits`, `H2_drift = 18.42`) ending in `Fisher p = 0.00231` col-`{1,2}` constraint on `rows 14–15`. | Open spatial constraint on `FAED[538:570]`, alongside `dh49` (`Row 4 = 0/49`). |
| **`yinyang`** | **Explained natively:** The two `285`-char halves `H1`/`H2` (or `salph_inner` twin `48B` halves / `p32_trailing` + `cosmic`), one `r1=0.558` vs one `r1=0.432` + `eg_tail`. | **Explained natively:** Dual-container architecture (`salph_inner` 1+2 split by `enter`; two funded addresses / `yinyang` = next phase `PT #39237`). |
| **Literal `SHA` rules** | `shabef` (`SHA256`) applies to the resolved downstream output after `KMODEST`/`FAED`. | **Explained natively:** `shabefourfirsthint...` + `enter` + `shabefanstoo` bracket `salph_inner` as literal `SHA256` & delimiter grammar. |
| **Zeroing / removal** | `o=0` decimal fields, `removethecorrecthint` seam removal (`enter`), `PT #8000` selective removal (`H2` `eg_tail` / `dh49`). | **Explained natively:** Rickroll `removethecorrecthint` → strip `enter` seam & delimiters `z`, `o=0` digit representation, `PT #8000` `"zeroed out"`. |
| **Targets Covered (`>= 4`)** | **`6 / 9`** (`BTCSEED`, `SHAKMODEST`, `{B,C,D,E}`, `H2` `tail32` asymmetry, `yinyang`, `zeroing/removal`) | **`6 / 9`** (`BTCSEED`, `SHAKMODEST`, `yinyang`, literal `SHA` rules, `zeroing/removal`, `{B,C,D,E}` compatibility) |

**Missing Instruction Diagnosis:** Both mechanisms converge on the same strict conclusion: **`I`/`O` deletion (`285 → 256`) must be dropped from the canonical instruction model** (it breaks `SHAKMODEST` and has zero creator/statistical warrant), while the missing step operates on **`FAED`'s `BIFID` / `{a..i}` body** (`H2` drift, `tail32` `FAED[538:570]`, `matrixsumlist`, and/or `KMODEST`) without breaking the intact `285`-pair stream.
