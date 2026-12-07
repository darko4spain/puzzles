# Round 75 — The `matrixsumlist` Consumer

**Target question:** *What consumes the output of `matrixsumlist`?*  
**Supporting script & output:** [tools/round75_matrixsumlist_audit.py](../tools/round75_matrixsumlist_audit.py) · [work/round75_audit_output.txt](../work/round75_audit_output.txt)  
**Password sweeps executed:** **0** (per Round 75 constraints; no modulo folding, no arbitrary hashing, no invented constants).

---

## Executive Verdict

1. **No verified puzzle artifact directly consumes any `matrixsumlist` output without modulo reduction, hashing, or invented constants.** Across `22` verified matrix-sum lists tested against `12` canonical artifact lengths, **only two** (`Poster_rows25` and `Poster_cols25`, each summing to `1060 = len(Architect[479:1539])`) pass exact length compatibility — and direct execution of that bridge (**`H75-1`**) fails word-boundary alignment (`p = 0.280–0.948`), edit-anchor alignment (`0/5`), and `14×14` binary self-permutation (`p = 0.296`).
2. **The `24`-element square-pyramidal sum list (`DBBI 6 + FAED H1 9 + FAED H2 9`) is statistically indistinguishable from random `k²`-block draws of its stream letters** (`DBBI χ² = 2.987, p = 0.744`; `FAED H1 χ² = 9.672, p = 0.278`; `FAED H2 χ² = 7.595, p = 0.489` across `10,000` shuffles), and layers `k = 1..3` in `DBBI` (`[4, 15, 38]`) have **100% of their `14` entries locked** by the `DBIFHCEGA` keyword setup. The sums therefore cannot be an independent concealed input payload that dictated matrix construction in reverse.
3. **Why `matrixsumlist` sits at `[91:195]`:** Forensically, `matrixsumlist` and `enter` (`[959:999]`) share the **exact `a/b` binary ASCII command register** and both wedge inside same-alphabet pairs (`DBBI | matrixsumlist | FAED`, `blob1 | enter | blob2`). Whereas `enter` is an inline formatting token for an OpenSSL line break, `matrixsumlist` is either (a) a literal stage label echoed verbatim in `PT #8446` (`yellowblueprimes matrixsumlist lastwordsbeforearchichoice yinyang`) or (b) an in-band operation tag linking `DBBI` and `FAED` whose downstream consumer, if any, lies in the unopened `p32_trailing`/`salph_inner`/`cosmic` cipher layer rather than any currently readable text or grid artifact.

---

## 1. Complete Recovery of Verified `matrixsumlist` Outputs

All values below were deterministically recomputed from [work/salphaseion-raw.txt](../work/salphaseion-raw.txt) (`1,075` tokens) and [data/repo-full/puzzle.png](../data/repo-full/puzzle.png) (`14×14`, verified URL spiral `gsmg.io/theseedisplanted` and `86K / 85W / 15B / 9Y / 1FE`).

### 1A. Square-Pyramidal Matrix Sums (`DBBI P₆ + FAED H1 P₉ + FAED H2 P₉ = 24` Matrices)

| Sequence | Mapping | Layer Sums | Total | Exhaustion Status (No Redundant Re-Sweep) |
|---|---|---|---|---|
| `DBBI` (`k=1..6`, len `91`) | `a=1..i=9` | `[4, 15, 38, 87, 117, 161]` | `422` | Concats/CSVs 0 hits (`pyramid_grid195.py`, 2,048 tries); speech index null (Round 60) |
| `FAED H1` (`k=1..9`, len `285`) | `a=1..i=9` | `[6, 17, 37, 79, 128, 184, 242, 318, 475]` | `1,486` | Same as above |
| `FAED H2` (`k=1..9`, len `285`) | `a=1..i=9` | `[1, 19, 57, 95, 154, 197, 284, 361, 425]` | `1,593` | Same (`H1+H2 = 3,079`, `ALL24 = 3,501`; all `24` distinct) |
| `ALL24` (`a=0..i=8`) | `a=0..i=8` | `D6=[3, 11, 29, 71, 92, 125]`; `H1=[5, 13, 28, 63, 103, 148, 193, 254, 394]`; `H2=[0, 15, 48, 79, 129, 161, 235, 297, 344]` | `2,840` (`331+1201+1308`) | Tested here as direct indices & length sums (null) |
| `ALL24` reversed layers (`k²..1²`) | `a=1..i=9` | `D6=[167, 113, 74, 50, 13, 5]`; `H1=[406, 314, 241, 214, 141, 98, 43, 22, 7]`; `H2=[459, 378, 285, 177, 135, 75, 46, 35, 3]` | `3,501` | Concats/speech-index closed (`tested.md` L193, L656) |
| `ALL24` (`DBIFHCEGA` `0..8`) | key `0..8` | `D6=[0, 5, 33, 74, 83, 144]`; `H1=[3, 21, 36, 60, 132, 180, 243, 291, 337]`; `H2=[8, 16, 44, 53, 85, 185, 225, 244, 294]` | `2,796` | Tested here as direct indices (null) |
| `ALL24` (`DBIFHCEGA` `1..9`) | key `1..9` | `D6=[1, 9, 42, 90, 108, 180]`; `H1=[4, 25, 45, 76, 157, 216, 292, 355, 418]`; `H2=[9, 20, 53, 69, 110, 221, 274, 308, 375]` | `3,457` | Tested here as direct indices (null) |
| `FAED even/odd` (`P₉` each) | `a=1..i=9` | `even=[6, 21, 37, 78, 117, 198, 285, 381, 437]` (`1,560`); `odd=[1, 22, 42, 90, 125, 174, 261, 367, 437]` (`1,519`) | `3,079` | Concats/CSVs closed (`pyramid_grid195.py`) |

### 1B. Consolidated Prior Verified Matrix-Sum Lists (Internal + `turjaun985123/gsmgiopuzzle`)

| Source Matrix | Verified Sum Lists | Prior Audit Coverage |
|---|---|---|
| Poster `14×14` binary (`K/B=1`) | `rs_bin = [6, 10, 8, 7, 6, 6, 5, 4, 9, 9, 7, 8, 7, 9]`, `cs_bin = [8, 10, 8, 10, 8, 7, 3, 6, 7, 5, 9, 6, 6, 8]` (total `101`) | Passwords (`tested.md` L68, L203); direct indexing (`round72_historical_solve.py`, 0 hits) |
| Poster `14×14` `25`-prime spiral | `rows25 = [24, 68, 53, 71, 100, 164, 106, 104, 96, 120, 61, 43, 42, 8]`; `cols25 = [2, 36, 81, 59, 144, 102, 176, 114, 43, 106, 103, 47, 29, 18]` (total `1,060`; `B=490, Y=497, FE=73`) | Serializations (`tested.md` L681, R64 signed/unsigned `14,000+4,880`, external `creator_pipeline_poster_architect_audit.py`: `162` scalars, 0 hits); speech indexing (`round72_historical_solve.py`, 0 hits) |
| Poster `14×14` `24`-prime (`FE` omitted) | `rows24 = [24, 68, 53, 71, 96, 156, 106, 31, 90, 114, 61, 43, 42, 8]`; `cols24 = [2, 36, 81, 59, 71, 96, 162, 114, 43, 102, 103, 47, 29, 18]` (total `963`; `B=484, Y=479`) | Same as above |
| `DBBI` rectangular (`7×13`, `6×14` `a=1`) | `7×13 rows = [55, 65, 68, 60, 49, 63, 62]`, `cols = [28, 38, 42, 37, 24, 33, 15, 34, 35, 39, 26, 33, 38]` (total `422`); `6×14` (`397`) | `102` factor shapes (`turjaun985123` `matrixsumlist_instruction_audit.json`, `4,012` scalars / `3,292` AES, 0 hits); `tested.md` L773 |
| `FAED` rectangular (`9×63` etc.) | `9×63 cols` (`63` vals in `31..62`, matching `lastwords` length) & `102` total factor-axis lists | Closed in external `matrixsumlist_instruction_audit.json` + `tested.md` L773 (0 hits) |
| `k=3` row-coord squares (`DBBI 13×13`, `FAED 35×35`) | `13×13` row/col sums `30..35`; `35×35` row sums `81..98` (`169 = 13²`, `1225 = 35²`) | Pair-overlays, masks & cross-sum indexing closed (`tested.md` L180, 2,880 derivs, 0 hits) |
| `even256` `16×16` (`BIFID[1::2]` minus `I/O`, `A=1`) | `rows = [199, 193, 202, 237, 226, 189, 226, 209, 190, 169, 207, 134, 192, 194, 203, 197]`; `cols = [220, 207, 190, 183, 259, 183, 156, 156, 250, 188, 191, 208, 208, 203, 181, 184]` (total `3,167`) | Direct key/AES (`tested.md` L192, 1,440 trials; walkthrough 10, `80` tries; external `H-TRI-001` & `even256-as-16x16` `112` tries, 0 hits) |

---

## 2. Instruction Scope: `matrixsumlist` vs `enter`

Exact byte-offset segmentation of [work/salphaseion-raw.txt](../work/salphaseion-raw.txt) (`1,075` space-separated tokens):

| Region | Span | Length | Alphabet / Register | Left Neighbor | Right Neighbor |
|---|---|---|---|---|---|
| `DBBI` | `[0:91]` | `91` | `{a..i}` (digit stream `1..9`) | Start of textarea | `matrixsumlist` (`a/b`) |
| **`matrixsumlist`** | **`[91:195]`** | **`104`** | **`{a, b}` (13B binary ASCII)** | **`DBBI` (`a–i`)** | **`FAED` (`a–i`)** |
| `FAED` | `[195:765]` | `570` | `{a..i}` (digit stream `1..9`) | `matrixsumlist` (`a/b`) | `z` (`[765]`) |
| `lastwordsbeforearchichoice` | `[766:829]` | `63` | `{a..i, o}` (decimal ASCII) | `z` (`[765]`) | `z` (`[829]`) |
| `thispassword` | `[830:859]` | `29` | `{a..i, o}` (decimal ASCII) | `z` (`[829]`) | `z` (`[859]`) |
| `shabef...` | `[860:895]` | `35` | Plain ASCII instruction | `z` (`[859]`) | `blob1` (b64) |
| `blob1` | `[895:959]` | `64` | Base64 line 1 (`Salted__...`) | `shabef...` | `enter` (`a/b`) |
| **`enter`** | **`[959:999]`** | **`40`** | **`{a, b}` (5B binary ASCII)** | **`blob1` (64B b64)** | **`blob2` (64B b64)** |
| `blob2` | `[999:1063]` | `64` | Base64 line 2 (`QvX0t8v3...`) | `enter` (`a/b`) | `shabefanstoo` |
| `shabefanstoo` | `[1063:1075]` | `12` | Plain ASCII instruction | `blob2` (b64) | End of textarea |

**Forensic Comparison (`matrixsumlist` vs `enter`):**
- `matrixsumlist` (`104` `a/b` bits) and `enter` (`40` `a/b` bits) are the **only two `{a,b}` binary ASCII strings** in `SalPhaseIon`, and **both sit strictly between two blocks of the same external register** (`a–i | a/b | a–i` and `b64 | a/b | b64`).
- `enter` is demonstrably an **infix seam marker**: joining `blob1 + blob2` (`128` base64 chars, removing `enter` or reading `enter` as the OpenSSL `64`-column newline) yields one valid `96`-byte container (`b'Salted__'`, salt `3ab585348552415d`, `80` ciphertext bytes). Notice `enter` does **not** operate mathematically on `blob1` and `blob2`; it **tags the join/format seam** between them.
- **Scope adjudication for `matrixsumlist`:**
  1. *Description of `DBBI` alone:* Weak — leaves unexplained why it sits *after* `DBBI` and *before* `FAED` (unlike `lastwords` and `thispassword`, which are separated by `z`, not `a/b`), unless naming the boundary after `DBBI` (`91` + `104` = `195 = 196−1`, matching `Poster` minus `#FEFEFE` and `rows25[7]=104`).
  2. *Instruction applied to `FAED` alone:* Fails dimensionally — `FAED` has `102` factor shapes whose sum lists yield no downstream consumers (`FAED 9×63`→`63` matches `len(lastwords)` only by length and failed `4,012` scalar / `3,292` AES checks externally).
  3. *Operation involving both `DBBI` and `FAED` (or naming the unified pair):* **Strongest structural symmetry with `enter`.** Like `enter` bridging `blob1` and `blob2`, `matrixsumlist` bridges `DBBI` (`6` squares = `P₆`) and `FAED` (`2 × 9` squares = `2·P₉`), matching the verified `DBIFHCEGA` link from `DBBI` into `FAED` (`BTCSEED`/`SHAKMODEST`). However, as Section 4 proves, the *sums* of those `24` squares are random multinomial totals rather than a hidden secret payload.
  4. *Roadmap/literal label duplicated in `PT #8446`:* **Most parsimonious surviving explanation alongside #3.** `PT #8446` (`2023-02-23`) lists `yellowblueprimes` + `matrixsumlist` + `lastwordsbeforearchichoice` + `yinyang` in order; `matrixsumlist` names an action (summing a matrix into a list — already seen in `rows25`/`cols25` and `91`/`285`), without supplying hidden parameters of its own.

---

## 3. Consumer Compatibility Audit (No Modulo, No Hashing, No Invented Constants)

### 3A. Compatibility Across the Six Functional Roles

Testing `22` verified matrix-sum lists against `12` canonical puzzle artifacts (`URL_bytes=24`, `DBBI=91`, `VIC=149`, `PT_8446=161`, `Poster=196`, `even256=256`, `H1/H2=285`, `FAED/BIFID=570`, `Speech_tail479=1060`, `SalPhaseIon=1075`, `Cosmic=1344`, `Speech_full=1539`):

| Role | `DBBI6` / `H1_9` / `H2_9` / `ALL24` | Poster `rows25` / `cols25` (`rows24` / `cols24`) | `DBBI 7×13` / `FAED 9×63` / `even256 16×16` |
|---|---|---|---|
| **Positions** (direct `0`- or `1`-based without modulo) | `ALL24_a1` fits inside `FAED`/`BIFID` (`max=475 < 570`) and `SalPhaseIon` (`1075`); `DBBI6_a1` fits inside `PT_8446` (`161` 1b!), `Poster` (`196`), `even256` (`256`). **Direct extractions (`0b`/`1b`) are all unstructured gibberish** (e.g., `ALL24_a1→BIFID`: `EACUUADHOLEBEEITSSLBNDNM` / `SEODCDEDCCNNSMBBBDESEGEE`; `DBBI6→PT_8446`: `osbit.` / `lesdod`; `DBBI6→even256`: `MXUKDR` / `DVMKVN`). | `rows25`/`cols25` fit `Poster` (`196`), `even256` (`256`), `FAED`/`BIFID` (`570`); direct extractions into `BIFID` (`BCBSCDEDDBPIDE` / `CCNDCECBIEFQKB`), `FAED`, `Poster` bits (`11101100010101`), and Speech (`round72`) are all unstructured noise. | `DBBI 7×13` (`max=68`), `FAED 9×63 cols` (`max=62`), `even256` (`max=259`) produce no words/tokens on direct indexing. |
| **Lengths** (`sum(list) == len(artifact)`) | `422`, `1486`, `1593`, `3501`, `331`, `2840`, `2796`, `3457` match **zero** artifact lengths. | **`rows25` & `cols25` sum to `1060 == len(Architect[479:1539])`** (exact!). `rows24`/`cols24` (`963`) match no artifact length directly (`1060 − 97 = 963`). | `422`, `397`, `3067`, `3167` match **zero** artifact lengths (`3079 = 2·1539 + 1`, mismatch by 1). |
| **Boundaries** (cumulative or raw values hitting verified cuts) | Only `1` coincidence (`H1 k=2 = 17 = DBBI_kw_end`); **zero** hits on `49` (`Z@97`), `63`, `112`, `285`, `538`, or any `SalPhaseIon` seam `[91, 195, 765...]`. | `14` segments of `1060` tested cleanly in **`H75-1`**: **null** (`wb_hits = 1–4/13`, `MC p = 0.28–0.95`, `0` anchor hits). | `FAED 9×63` col-count `63 == len(lastwords)` only; cumulative sums miss all `FAED`/`SalPhaseIon` seams. |
| **Permutations** | `DBBI6`, `H1_9`, `H2_9` are **strictly monotonically increasing** (`mono=True`) — identity sort (`[0,1,2...]`) carrying zero permutation info! Concatenated `ALL24` sorts merely back into layer-size interleaving. | `rows25`, `cols25`, `rows24`, `cols24` each have `14` **distinct** values defining non-trivial permutations of `{0..13}`. Tested on `14×14` poster in **`H75-1 Part 2`**: **null** (`max printable = 0.5833, p = 0.296`). | `DBBI 7×13 rows` (`7` distinct), `even256` (`15`/`13` distinct). Non-trivial permutations, no valid consumer length `7`/`16` beyond their own shapes. |
| **Counts** | `6 + 9 + 9 = 24` matrices (`15` in `DBBI+H1`, `9` in `H2`) matches `24` colored poster markers (`15B + 9Y`) numerically — audited in §3B below. | `101` (`rs_bin`), `490/497/73` (`B/Y/FE`), `484/479` (`B/Y`). Only `479` (`PRIVATEKEY`) & `570` (`Yellow+FE = len(FAED)`) align as scalar offsets/lengths. | `169 = 13²`, `1225 = 35²` are row-coordinate sum identities (squares by construction, unconsumed). |
| **Instruction parameters** | None directly usable (all `1..475` lack `base64`/`hex`/key length `32` or cipher ID semantics). | `rows25[7] = 104 == len(matrixsumlist)` (Round 62 weak `p ≈ 0.035–0.13` with look-elsewhere). | None directly usable without hashing/modulo. |

### 3B. The `24` Pyramid Matrices (`6 + 9 + 9`) vs `24` Colored Markers (`15B + 9Y`) + `#FEFEFE`

- **Observed numerical parallels:**
  - `6 (DBBI) + 9 (H1) = 15` matrices vs `15` Blue markers (`8k+7`); `9 (H2)` matrices vs `9` Yellow markers (`8k+7`).
  - With `#FEFEFE` (`254, 254, 254` at spiral `163`, row `7`, col `4`): `rows25[7] = 2 + 29 + 73 = 104 = len(matrixsumlist)`, `91 (DBBI) + 104 (matrixsumlist) = 195 = 196 − 1` (poster cells minus `#FEFEFE`), and `Yellow (497) + FE (73) = 570 = len(FAED)`.
- **Direct correlation & overlap test (`ALL24_a1` vs `24` markers / `P24` / URL ASCII):**
  - `ALL24_a1` & `P24` share `[17, 19, 37, 79]`; `ALL24_a1` & `mk24_spiral` share `[15, 79, 87, 95]`; `ALL24_a1` & `URL_ASCII` share **`[]` (`0` overlaps)**.
  - Although raw correlations look elevated (`ALL24_a1` vs `mk24_spiral`: `r = +0.5752, ρ = +0.5704`; `H2_9` vs `9Y primes`: `r = +0.9519, ρ = +1.0000`), **this correlation is a pure monotonicity artifact**: `H1_9`, `H2_9`, `P24`, and `mk24_spiral` (`8k+7`) are all strictly increasing sequences. When compared against the actual non-monotonic `URL_ASCII` byte stream `[103, 115, ..., 100]` of `gsmg.io/theseedisplanted`, correlation collapses to **`r = +0.0175, ρ = −0.3265`**.

---

## 4. Reverse-Construction Analysis: Sums as Payload vs Random Byproduct

### 4A. Sum Capacity and Permutation Randomness Test (`N = 10,000` Shuffles)

If a creator chose `24` target sums `[s_1, ..., s_24]` first and built `DBBI` (`P₆`) and `FAED` (`2·P₉`) matrices to conceal them, those `24` sums must either (a) deviate noticeably from `k² · μ_stream` or (b) leave free entries adjustable inside each `k×k` layer. Under `N = 10,000` random permutations of each stream's verified `{a..i}` multiset:

| Stream | Pyramid Layers | `χ²` (vs `k² · μ`) | `MC p(χ²)` | `max \|z\|` | `MC p(max \|z\|)` | Verdict |
|---|---|---|---|---|---|---|
| `DBBI` (`n=91`, `μ=4.637`) | `6` (`df=5`) | `2.987` | **`0.7437`** | `1.367` | **`0.5894`** | Indistinguishable from random `k²` slices |
| `FAED H1` (`n=285`, `μ=5.214`) | `9` (`df=8`) | `9.672` | **`0.2784`** | `2.371` (`k=9`: `475` vs `422.3`) | **`0.0826`** | Indistinguishable (`k=9` reflects tail `g/i` density) |
| `FAED H2` (`n=285`, `μ=5.589`) | `9` (`df=8`) | `7.595` | **`0.4891`** | `1.768` (`k=1`: `1` vs `5.6`) | **`0.4346`** | Indistinguishable (`k=1` `'a'` is Bifid header `aied...`) |

Theoretical maximum sum range across `[k², 9k²]` is `37.2` bits (`P₆`) / `64.2` bits (`P₉`) / `165.7` bits (`ALL24`), or `~29.4 + 48.4 + 48.4 = 126.2` bits within `±2σ` of `5·k²`. Yet **observed sums sit dead-center inside random multinomial expectation** (`p = 0.28..0.74`).

### 4B. Over-Determination Proof & Rearrangement Invariance

Even before invoking randomness, **early `k×k` layers cannot encode independent creator-chosen sums because they are 100% locked by already-verified downstream roles**:

| Layer | Length `k²` | Observed Sum (`a=1`) | Verified Forced Positions in Layer | Remaining Free Slots |
|---|---|---|---|---|
| `DBBI k=1` (`[0:1]`) | `1` | `4` | **`1/1`** (`DBIFHCEGA` first letter `'d'`) | **`0`** (`sum=4` 100% forced) |
| `DBBI k=2` (`[1:5]`) | `4` | `15` | **`4/4`** (`kw17` + `3` prime markers `b, be` at cells `2,3`) | **`0`** (`sum=15` 100% forced) |
| `DBBI k=3` (`[5:14]`) | `9` | `38` | **`9/9`** (`kw17` + `4` marker chars at cells `5,7,11`) | **`0`** (`sum=38` 100% forced) |
| `DBBI k=4..6` (`[14:91]`) | `16, 25, 36` | `87, 117, 161` | `7/16`, `8/25`, `12/36` (`kw17` + `24` marker chars) | `9, 17, 24` (`50` total free slots out of `91`) |
| `FAED H1 k=1..3` (`[0:14]`) | `1, 4, 9` | `6, 17, 37` | `1/1`, `4/4`, `5/9` (`BTCSEED`/`SHAKMODEST` header `faedggeedf`) | `0, 0, 4` (`k=1,2` 100% forced) |
| `FAED H2 k=1..3` (`[0:14]`) | `1, 4, 9` | `1, 19, 57` | `1/1`, `4/4`, `5/9` (`BTCSEED`/`SHAKMODEST` header `aiedaehahg`) | `0, 0, 4` (`k=1,2` 100% forced) |
| `FAED H1 k=6,7`; `H2 k=9` | `36, 49`; `81` | `184, 242`; `425` | `dh49`: `28/36, 21/49` (`{d,h}`-free); `tail32`: `32/81` (`{e,g}`-free) | Constrained subset |

**What stays invariant vs. what breaks if matrix entries are rearranged while preserving layer sums:**
- **Preserved:** Each `k×k` layer's total arithmetic sum (`422`, `1486`, `1593`), whole-stream digit sum (`3,501`), and — if rearranged strictly *within* each `k×k` layer — the set of `24` pyramidal sums `[4, 15, ..., 425]`.
- **Destroyed:** Row-major `DBIFHCEGA` first-occurrence order in `DBBI[0:17]`, the `83`-cell prime-slot marker sequence (`23/23` match to poster colored cells), `BIFID` coordinate pairing `(H1[i], H2[i])` producing `BTCSEED`, `SHAKMODEST`, `Z@97`, `dh49`, `tail32`, and the `even256` `16`-row `χ² = 415.0` gradient. Because those positional codes break under sum-preserving permutations while the sums themselves match random noise (`p = 0.28..0.74`), **matrix entries were clearly generated to carry the positional/Bifid/marker structures, NOT rearranged to conceal the `24` pyramid sums.**

---

## 5. Single Executed Hypothesis (`H75-1`)

- **Source-supported basis:** `PT #8446` reads sequentially `yellowblueprimes` → `matrixsumlist` → `lastwordsbeforearchichoice`. `Poster_rows25` and `Poster_cols25` (from `yellowblueprimes` on the `14×14` grid) are the **only** matrix-sum lists in the entire puzzle whose total equals a verified target artifact length (`sum = 1060 == len(Architect[479:1539])`).
- **Pre-registered test (zero modulo, zero password sweep):**
  1. **Part 1 — Exact `1060`-length partitioning of `Architect[479:1539]`:** Cut `Architect[479:1539]` (`228` word boundaries across `[1..1059]`, random rate `2.80/13`) at cumulative sums of `rows25`, `rev(rows25)`, `cols25`, `rev(cols25)`, evaluating word-boundary hits (`10,000`-permutation `p`), creator edit-anchor hits (`gsmg@607`, `23_block@1118`, `selectfrom@1141`, `privatekey@1238`, `ciaobellao@1529`), and boundary characters.
  2. **Part 2 — Direct `14×14` binary poster self-permutation (`argsort(rows25)`, `argsort(cols25)`):** Permute the `14×14` URL bit grid rows/columns by `rows25`/`cols25` rank order (asc/desc, single and joint) and read `192` bits (`24` bytes) across `{row-major, col-major, spiral} × {normal, inverted} × {MSB, LSB}`, comparing max printable ratio vs `1,000` random `(row, col)` permutations.

**Observed Results (`work/round75_audit_output.txt`):**
- **Part 1 (`Architect[479:1539]` cuts):**
  - `rows25`: `2/13` word boundaries (`MC p = 0.7789`), `0` anchors, `first14=puuceietifihoa`, `last14=bocmnmfcewtoio`
  - `rev(rows25)`: `1/13` (`MC p = 0.9480`), `0` anchors, `first14=petrnesettseeo`, `last14=kauitovasethho`
  - `cols25`: `4/13` (`MC p = 0.2804`), `0` anchors, `first14=piitulnfaaytur`, `last14=rhabelesusnluo`
  - `rev(cols25)`: `4/13` (`MC p = 0.2815`), `0` anchors, `first14=pnttwyuefsuaha`, `last14=rtrttblasoetlo`
- **Part 2 (`14×14` self-permutation):** Max printable ratio across all `8` configurations is `0.5833` (`14/24` ASCII bytes; `0` outputs `≥ 0.70`), indistinguishable from `1,000` random `(row, col)` permutations (mean `0.5357`, `max = 0.7500`, `p = 0.2960`).
- **Verdict:** **`H75-1` is cleanly falsified (`0` signal).** With `H75-1` closed, **no genuinely non-arbitrary, source-supported consumer for `matrixsumlist` survives in the currently decoded puzzle artifacts.**

---

## 6. Integration of Methodological Corrections

1. **`I/O` deletion vs. `SHAKMODEST` (`k = 4`):** Round 74 showed `BIFID[9] = 'O'` sits inside `SHAKMODEST` (`k = 0..9`). We note explicitly that this refutes deleting `I/O` *prior* to reading `SHAKMODEST`, **not** deleting `I/O` *after* `BTCSEED` and `SHAKMODEST` are read (`285 → 256` two-stage read-then-strip pipeline remains logically coherent, even though `I/O` lacks independent prime or spatial clustering).
2. **`ourfirsthint` referent (`shabefourfirsthintisyourlastcommand`):** `CG #28522` (`2019-04-19`, *"Follow the white rabbit"*) is only the earliest *recovered* Telegram hint in our dataset, not necessarily the intended referent of `ourfirsthint`, which could equally denote an earlier unarchived message, an on-page/Phase-0 clue, or `HASHTHETEXT` at the start of the chain.
3. **Falsifiable predictions vs. post-hoc accommodation:** Notice how easily post-hoc coincidences proliferate (`6+9=15` and `9` matching `15B+9Y`, `rows25[7]=104`, `sum(rows25)=1060`). Requiring pre-registered, independently testable predictions separates real structure from noise:
   - *Genuine structural links that pass forward prediction:* `puzzle.png` spiral URL (`gsmg.io/theseedisplanted`), `DBBI` `83`-cell parse predicting `15B + 9Y` (`23/23` exact match up to `83`), and `DBBI` `DBIFHCEGA` yielding both `BTCSEED` and `SHAKMODEST` uniquely among `362,880` squares.
   - *Falsified models under Round 75 predictions:* (a) If `ALL24` encoded concealed sums in reverse, `χ²` against `k²·μ` should drop or spike and layers should not be `100%` pre-locked (`p = 0.28..0.74`, falsified); (b) if `rows25`/`cols25` (`sum = 1060`) segmented or indexed `Architect[479:1539]` (`len = 1060`), cut positions would exceed random word-boundary rates or recover tokens (`p = 0.28..0.95`, falsified).
   - *Remaining testable prediction of the surviving model (`matrixsumlist` = stage label or `DBBI↔FAED`/unopened-vault operation):* Any future solution to `p32_trailing`, `salph_inner`, or `cosmic` must explain either (i) why `91`, `285`, `570` are exact pyramidal/factor dimensions or (ii) resolve `matrixsumlist` as a literal/descriptive instruction in the unopened plaintext (`PT #8446` stage 2) — not by retrofitting the `24` sums onto already-decoded texts.
