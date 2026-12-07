# ROUND 71 — Reverse Engineering the Creator's Construction Process

**Objective:** Reconstruct how Jrk manufactured `FAED` (`570` chars in `{a..i}`) and the surrounding `DBBI` / poster / `35×35` artifacts from the **author's forward construction side**, assuming Jrk's statement (`CG #67741`: built in *"two sloppy days"*) is substantially accurate.

---

## Executive Synthesis

1. **`FAED` could NOT have arisen by encrypting ordinary English or unconstrained cryptographic output through full-period Bifid (`DBIFHCEGAKLMNOPQRSTUVWXYZ`).**
   - Forward Bifid over the `DBIFHCEGA` square preserves the 9-letter output alphabet `{a..i}` (`SQUARE[0..8]`) **if and only if** every `(even, odd)` plaintext pair `(P[2k], P[2k+1])` satisfies:
     - `P[2k] ∈ {D(0,0), B(0,1), C(1,0), E(1,1)}` (only `4/25` letters); and
     - `P[2k+1]` avoids row `4` (`V..Z`) when `P[2k] ∈ {C,E}` and avoids col `4` (`H,K,P,U,Z`) when `P[2k] ∈ {B,E}`.
   - Only **`81 / 625` (`12.96%`)** of all 2-letter plaintext pairs are admissible. By symmetry, the probability that unconstrained uniform `25`-letter plaintext stays in `{a..i}` across `570` characters is **`(9/25)^570 ≈ 10^-252.91`**, and for unconstrained English (`P({B,C,D,E}) ≈ 0.2109` on `285` even slots) it is bounded above by **`0.2109^285 ≈ 10^-192.64`**.
   - **Implication:** Either the creator **manufactured `FAED` directly in `{a..i}`** (and used `DBBI` + `BTCSEED` to make `FAED` decode deterministically via Bifid), **or** constructed a **deliberately two-channel Bifid input**: `P_even ∈ {D,B,C,E}` (`2`-bit control/header stream) paired with `P_odd ∈ 16..25` admissible letters (where English or structured data naturally sits at odd indices, e.g. **`BTCSEED`** header followed by constrained odd characters).

2. **`Yellow + FE = 570` and `35×35 = 1225` are genuine, arithmetically clean creator constructions — `655` is NOT a separate board region.**
   - On the `14×14` original poster (`196` bits = `"gsmg.io/theseedisplanted"` + `4` trailing zero bits), the first `25` primes sum to `1060`: `Blue = 490`, `Yellow = 497` (`9` physical yellow cells), and `FE` (`#FEFEFE` at `(7,4)` / `sp163`) = `73` (`1` cell), giving **`Yellow + FE = 497 + 73 = 570`**.
   - Without `#FEFEFE`, `24`-prime `Yellow = 479`, `Blue = 484` (`sum = 963`), and **`479 + 1060 = 1539 = len(SPEECH)`**.
   - `1225 = 35²` in Issue `#14` comes solely from expanding `FAED`'s `570` characters by token length: `len1(a,b,c) = 155`, `len2(d,e,f) = 175`, `len3(g,h,i) = 240` → `155 + 2·175 + 3·240 = 1225`. Therefore **`655 = 1225 − 570 = 175 + 2·240 = 5 × 131`** is simply the token-expansion surplus, not a complementary 655-cell hidden payload (`Round 55` DP already falsified deterministic matrix-first `35×35` reconstruction).

3. **`FAED`'s internal "defects" separate natural Bifid parity physics from deliberate boundary/region structure:**
   - **Naturally explained by Forward Bifid:** The ~1:2 half asymmetry in `'h'` counts (`H1_h = 19` vs `H2_h = 39`) is a built-in algebraic consequence of odd-channel English under `DBIFHCEGAKLMNOPQRSTUVWXYZ`: Row `4` (`VWXYZ`, used by `H1` `h = (0,4)` pairings) has `~5.5%` English frequency vs Col `4` (`HKPUZ`, used by `H2` `h = (0,4)` pairings) at `~11.6%` (`W1b` 200-run Monte Carlo reproduces a `~1:2` ratio: `H1_h = 8.5`, `H2_h = 16.5`). Adjacent repeat counts (`74` vs `68.1` expected, `z = +0.77`) and QWERTY proximity (`154` vs `150.6`) rule out naive human keyboard mashing.
   - **NOT naturally explained by simple uniform Bifid:**
     1. Overall row-1 `{a,c,e,g}` gradient from `H1` (`0.558`) to `H2` (`0.432`, **`z = +3.02, p = 0.0026`**), punctuated by a `[285:342]` dip (`0.33`) and sharp rebound at `[342:399]` (`0.60`);
     2. The **`32`-char `e/g`-free tail `FAED[538:570]`** (peak 9-letter change-point `G = 33.29` at `t = 538`, run probability `7.38e-6`);
     3. The **`49`-char `d/h`-free zone `[63:112]`** (part of Round 53's `p47` `d/h`-free anomaly, `p = 0.00050`).

4. **Historical Feasibility Audit (Track E) — A Crucial Reality Check:**
   - Jrk stated *"You guys are really getting close"* (`PT #8352`, `2023-01-12`), *"the hardest part is done"* (`PT #8796`, `2023-08-03`), and *"Once you hit a 'ying yang', you'll be able to solve it the same day"* (`PT #9599`, `2023-08-06`) **before** `DBBI` (`2023-08-23`), **before** full `FAED` (`2024-11-02`), **before** `BTCSEED` / Bifid (`2025-06-11`), and years before `1225 = 35²` (`2026-09-07`).
   - Whatever the intended solve path is, at minimum the core `SalPhaseIon` / `#FEFEFE` / binary / GitHub Issues `#1–#15` corpus was already in public play when Jrk believed solvers were one step away — and **`1225 = 35²` was never required for Jrk's 2023–2025 milestones**.

---

## Track A — Reconstructing `FAED` from the Plaintext Side (`BTCSEED`)

Source verification scripts & inputs: [faed.txt](../data/testnetbtc/reproduction/results/faed.txt), [bifid_full.txt](../data/testnetbtc/reproduction/results/bifid_full.txt), [round71_workflows.py](../tools/round71_workflows.py).

### 1. Exact Bifid Inversion & Alphabet Constraint

The Bifid square `S = "DBIFHCEGAKLMNOPQRSTUVWXYZ"` places indices `0..8` at top-left plus `(0,4)=H`:

```text
      col0 col1 col2 col3 col4
row0:  D    B    I    F    H     <- {D,B,I,F,H} in {a..i}
row1:  C    E    G    A   [K]    <- {C,E,G,A}   in {a..i}; (1,4)=K FORBIDDEN
row2:  L    M    N    O    P
row3:  Q    R    S    T    U
row4:  V    W    X    Y    Z
```

Notice that `S[:9] = "DBIFHCEGA"` is **literally an anagram of `{A, B, C, D, E, F, G, H, I}`**. For full-period Bifid (period `N = 570`) to emit ciphertext characters purely inside `{a..i}`:
- `FAED[0..284]` reads consecutive pairs `(row(P[2k]), row(P[2k+1]))`. Staying in `S[:9]` requires `row(P[2k]) ∈ {0, 1}` AND not `(row(P[2k]) == 1 and row(P[2k+1]) == 4)`.
- `FAED[285..569]` reads consecutive pairs `(col(P[2k]), col(P[2k+1]))`. Staying in `S[:9]` requires `col(P[2k]) ∈ {0, 1}` AND not `(col(P[2k]) == 1 and col(P[2k+1]) == 4)`.

Combining both conditions yields the **Exact 2-Channel Plaintext Invariant** (`81 / 625 = 12.96%` admissible pairs):

| Even slot `P[2k]` | `POS` | `FAED[k]` half 1 rule | `FAED[285+k]` half 2 rule | Admissible `P[2k+1]` letters (`sum = 81`) |
| :--- | :---: | :--- | :--- | :--- |
| **`D`** | `(0,0)` | `row(P[2k+1]) ∈ 0..4` | `col(P[2k+1]) ∈ 0..4` | **`25/25`**: `DBIFHCEGAKLMNOPQRSTUVWXYZ` |
| **`B`** | `(0,1)` | `row(P[2k+1]) ∈ 0..4` | `col(P[2k+1]) != 4` | **`20/25`**: `DBIFCEGALMNOQRSTVWXY` (no `H,K,P,U,Z`) |
| **`C`** | `(1,0)` | `row(P[2k+1]) != 4` | `col(P[2k+1]) ∈ 0..4` | **`20/25`**: `DBIFHCEGAKLMNOPQRSTU` (no `V,W,X,Y,Z`) |
| **`E`** | `(1,1)` | `row(P[2k+1]) != 4` | `col(P[2k+1]) != 4` | **`16/25`**: `DBIFCEGALMNOQRST` (no `H,K,P,U,V,W,X,Y,Z`) |

### 2. Why `BTCSEED` Pins `FAED[0:4]='faed'` and `FAED[285:289]='aied'`

Encoding `BTCSEED` (`P[0..6]`):

- `B(0,1), T(3,3)` → `(row=0,3)=(0,3)='F'`, `(col=1,3)=(1,3)='A'` → **`FAED[0]='f'`, `FAED[285]='a'`**
- `C(1,0), S(3,2)` → `(row=1,3)=(1,3)='A'`, `(col=0,2)=(0,2)='I'` → **`FAED[1]='a'`, `FAED[286]='i'`**
- `E(1,1), E(1,1)` → `(row=1,1)=(1,1)='E'`, `(col=1,1)=(1,1)='E'` → **`FAED[2]='e'`, `FAED[287]='e'`**
- `D(0,0), P[7]` → `(row=0, r7)`, `(col=0, c7)` → **`FAED[3] ∈ {d,b,i,f,h}`**, **`FAED[288] ∈ {d,b,i,f,h}`**

In real `FAED`, `P[7] = D(0,0)`, forcing `FAED[3] = 'd'` and `FAED[288] = 'd'` — hence `faed` and `aied`. The remaining `281` pairs (`562` chars) form an exact **`81^281` bijection** between constrained `(P_even ∈ {D,B,C,E}, P_odd)` pairs and `{a..i}^562`.

### 3. Impossibility Bounds & Minimal Working Example (`round71_workflows.py`)

Verified execution output from [round71_workflows.py](../tools/round71_workflows.py):

```text
Total admissible (even, odd) plaintext pairs: 81 / 625 (0.1296)
Null probability (uniform 25-letter plaintext): (9/25)^570 = 10^-252.91
Upper bound (English P({B,C,D,E})=0.2109 on 285 even slots): 0.2109^285 = 10^-192.64

Minimal Working Forward Example (16 chars):
  Plaintext  : BTCSEEDOCKESBADZ
  Ciphertext : faeieabhaiefhgah  (all in {a..i}: True)
  Half prefix: H1[0:4]='faei', H2[0:4]='aief'
  Round-trip : BTCSEEDOCKESBADZ  (exact match: True)
```

> [!IMPORTANT]
> Any forward Bifid explanation of `FAED` **requires** deliberate engineering of all `285` even slots into `{B,C,D,E}` (`4` symbols = `2` bits/pair = `570` bits), either via a 2-channel structured plaintext (`control/bitstream + constrained odd stream`) or by constructing/editing `FAED` directly in `{a..i}` and accepting whatever `25`-letter Bifid output follows `BTCSEED`.

---

## Track B — Length Provenance (`570`, `1225`, `655`, `91`, `14×14`)

| Quantity | Verified Provenance | Physical vs Weighted | Relationship Status |
| :--- | :--- | :--- | :--- |
| **`14×14 = 196`** | Original GSMG poster bit grid encoding `24` ASCII bytes (`gsmg.io/theseedisplanted`) + `4` trailing zero bits (`192 + 4 = 196`). | Physical `14×14` bitmap | Independent Stage 0 encoding. |
| **`570 = Yellow + FE`** | Sum of first `25` primes assigned to special poster markers: `Blue = 490`, `Yellow = 497` (`9` yellow cells), `FE (#FEFEFE at (7,4)/sp163) = 73` (`1` cell); `497 + 73 = 570`, `Total = 1060`. | **Prime-weighted sum of `10` cells** (NOT `570` cells!) | Intentionally chosen target length of `FAED`; note `479` (`24`-prime Yellow) `+ 1060 = 1539 = len(SPEECH)`. |
| **`91 = DBBI`** | `23` prime-numbered markers (`15 × 'b' + 8 × 'be' = 31` chars) + `60` ordinary letters (`payload60`), stopping at `83` (the `23`rd prime; primes `89, 97` omitted). | Variable-length `2`-square token string (`SalPhaseIon` poster index) | Key square source (`DBBI` deduped + remaining alphabet → `DBIFHCEGAKLMNOPQRSTUVWXYZ`). |
| **`1225 = 35²`** | Expansion of `FAED`'s `570` chars using `{a,b,c}→1` (`155`), `{d,e,f}→2` (`175`), `{g,h,i}→3` (`240`): `155 + 2·175 + 3·240 = 1225 = 35 × 35`. | Derived grid area of `FAED` under `{1,2,3}` token lengths | Exact arithmetic identity (`naddiseo #14`); `Round 55` DP showed `349` forced / `220` discretionary cuts and failed constant-priority matrix reconstruction. |
| **`655 = 1225 − 570`** | `1·175 + 2·240 = 655 = 5 × 131` (extra expansion cells beyond `1` per char). | Derived difference ONLY | **Coincidental expansion surplus**, NOT `655` complementary hidden cells on a shared `35×35` board. |

---

## Track C — Manufacturing Defects & Structural Fingerprints in `FAED`

### 1. Spatial Heterogeneity (`10 × 57`-char Blocks) & Change-Point Scan

Frequency distribution across `{a..i}`: `a:54, b:49, c:52, d:49, e:69, f:57, g:107, h:58, i:75` (`χ² = 43.74`, `df = 8`), showing strong enrichment of `{e,g,i}` and `1`–`3` expansion weights (`g` alone = `107`). Defining the row-1 Bifid indicator `r1 = {a,c,e,g}`:

| Block (`57` chars) | `[0:57]` | `[57:114]` | `[114:171]` | `[171:228]` | `[228:285]` | `[285:342]` | `[342:399]` | `[399:456]` | `[456:513]` | `[513:570]` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`r1` fraction** | `0.58` | `0.60` | `0.54` | `0.60` | `0.47` | **`0.33`** | **`0.60`** | `0.44` | `0.44` | **`0.35`** |

- **Half asymmetry is NOT a clean step function at index `285`:** Although `H1` (`0.558`) vs `H2` (`0.432`) yields **`z = +3.02` (`p = 0.0026`)**, `[342:399]` rebounds to `0.60`. On `r1` alone, the binary likelihood-ratio change-point peaks at `t = 220` (`G = 14.61`).
- **9-letter multinomial change-point scan (`t = 30..540`):** Peak sits at **`t = 538` (`G = 33.29`)** (`t = 539: 31.36`, `t = 540: 30.88`, `t = 536: 28.97`), compared with `G = 17.57` at midpoint `t = 285` and `G = 19.43` at `t = 238`.

### 2. Local Absences & Two Dead Zones

Longest single-letter gaps: `h: 62 [63:125]`, `a: 59 [216:275]`, `d: 59 [53:112]`, `i: 49 [323:372]`, `b: 42 [203:245]`, `c: 36 [425:461]`, `e: 34 [536:570]`, `g: 32 [538:570]`, `f: 30 [381:411]`.
Top 2-letter absence zones (ranked by null `p_out^L`):

1. **`e/g`-free tail `FAED[538:570]` (length `32`, `p_out^L = 7.38e-6`):** Notice how it translates through Bifid (`BIFID[506:570]`):
   - Even slots = `DEBBCCCDDDDCCDDDEDEDBDCCDEDDDDCE` (`D:16, C:8, E:5, B:3` — heavily skewed to `D(0,0)`/`C(1,0)` i.e. `col = 0`, `24/32` slots). Because `e=(1,1)` and `g=(1,2)` both have `row = 1`, `D`/`C` on `FAED[538:570]` reflects low `c=1` in the tail even channel (`8/32`) alongside odd columns `{0:6, 1:7, 2:8, 3:5, 4:6}`.
2. **`d/h`-free early band `FAED[63:112]` (length `49`, `p_out^L = 3.76e-5`):** Aligns with Round 53's `p47` `d/h`-free anomaly (`p = 0.00050`).

### 3. Keyboard Typing vs Algebraic Bifid Artifacts

- **Naive human typing / keyboard mashing falsified:** Adjacent repeats `74` vs `68.1` expected (`z = +0.77`, top bigram `gg = 28`), `+1`/`-1` steps `56`/`61` vs `55.5` expected, QWERTY adjacent pairs `154` vs `150.6` expected.
- **`H1_h = 19` vs `H2_h = 39` (~1:2) IS a natural Bifid odd-channel English signature:** In `DBIFHCEGAKLMNOPQRSTUVWXYZ`, `BIFID` odd characters match standard English row/col marginals fairly closely (`Eng row%: [21.2, 26.4, 22.6, 24.2, 5.5]` vs `BIFID odd row%: [18.2, 20.7, 32.3, 22.1, 6.7]`; `Eng col%: [12.1, 24.9, 22.4, 28.9, 11.6]` vs `BIFID odd col%: [17.2, 20.7, 31.6, 16.8, 13.7]`). Because `'h'` is `(0,4)`, generating `'h'` in `H1` requires odd-row `4` (`VWXYZ`, **`5.5%`** English), whereas generating `'h'` in `H2` requires odd-col `4` (`HKPUZ`, **`11.6%`** English) — naturally predicting **~1:2** `H1_h : H2_h`!

---

## Track D — Concrete Minutes-Scale Creator Workflows (Synthetically Benchmarked)

We benchmarked three plausible "two sloppy days" construction workflows (implemented in [round71_workflows.py](../tools/round71_workflows.py)) against real `FAED`:

- **`W1a` (Forward Bifid, uniform admissible odd):** Fix `BTCSEED` prefix, choose random even `∈ {D,B,C,E}` + uniform admissible odd, encrypt full-period.
- **`W1b` (Forward Bifid, English-weighted odd + tail-`e/g` constraint):** Fix `BTCSEED`, draw odd letters weighted by English frequency within the admissible subset (and optionally drop `e/g` in `FAED[538:570]`).
- **`W2` (Direct two-region `{a..i}` generator + 8-char `BTCSEED` patch):** Construct `570` `{a..i}` symbols directly with empirical `H1`/`H2` `{a..i}` profile and patch `FAED[0:4]='faed'`, `FAED[285:289]='aied'`.
- **`W3` (Zero-stripped decimal SHA-256 baseline):** Convert integer hashes base-10, drop `'0'`, map `1..9 → a..i` (non-Bifid baseline).

Exact execution output from [round71_workflows.py](../tools/round71_workflows.py):

```text
Workflow                           |   chi2 | z_half | H1h | H2h | adj |  exp | eg_tail | BTCSEED
-------------------------------------------------------------------------------------------------
REAL FAED                          |   43.7 |  +3.02 |  19 |  39 |  74 | 1225 |      32 |    True
W1a: Bifid(BTCSEED+unif_odd)       |   13.9 |  +1.26 |  24 |  29 |  58 | 1109 |       3 |    True
W1b: Bifid(BTCSEED+EngOdd+tail0)   |   73.1 |  +2.85 |   9 |  26 |  76 | 1081 |      33 |    True
W2: TwoRegion(a-i)+8c patch        |   58.6 |  +3.70 |  12 |  34 |  56 | 1208 |       0 |    True
W3: ZeroStripped Decimal(SHA256)   |    9.8 |  -0.84 |  28 |  27 |  59 | 1155 |       0 |   False
W1a (200-run mean)                 |   15.2 |  -0.05 | 28.2 | 28.1 | 63.2 | 1125 |     3.1 |    True
W1b no-tail0 (200-run mean)        |   58.5 |  -0.14 | 8.5 | 16.5 | 69.1 | 1095 |     2.9 |    True
W1b +tail0 (200-run mean)          |   54.1 |  -0.05 | 8.9 | 16.6 | 70.0 | 1087 |    34.3 |    True
W2 (200-run mean)                  |   38.3 |  +3.26 | 19.0 | 38.0 | 67.7 | 1208 |     3.0 |    True
```

**Comparative Assessment:**
- `W3` fails completely (`BTCSEED = False`, `χ²` too flat, zero half gradient).
- `W1a` misses `FAED`'s non-uniformity (`χ² = 15.2` vs `43.7`), `exp = 1125` vs `1225`, and `H1h/H2h` `1:2` asymmetry.
- **`W1b`** naturally reproduces **non-uniformity (`χ² ~ 54–59`)**, **adjacent repeats (`~70`)**, and the **exact `1:2` `H1_h:H2_h` ratio (`8.5 : 16.5`)**, **provided** the even control stream has non-zero `H1→H2` bias (`z_half` requires asymmetric even bits rather than unbiased 50/50 coins) and a tail stop/zero-padding or `W2`-style `{a..i}` density adjustment for `1225`.
- **`W2`** natively reproduces `z_half = +3.26`, `exp = 1208` (close to `1225` / exact if capped), and `19/38` `'h'` asymmetry, demonstrating that **any `FAED`-space two-region construction patched at 8 chars (`faed`/`aied`)** or **`35×35` cell-budget packing** can look indistinguishable from constrained Bifid except that `BTCSEED` only lives at the first `7` decoded chars rather than an English body in odd slots.

---

## Track E — Historical Feasibility Audit (`2020–2026`)

Matching Telegram Public Thread (`PT`) timestamps and Puzzlehunt GitHub issues against Jrk's five progress comments:

### 1. Timeline of Public Artifact Emergence vs Creator Statements

| Date | Source | Public Artifact / Creator Statement |
| :--- | :--- | :--- |
| `2020-05-08` | `PT #3715` | `#FEFEFE` marker on `14×14` poster publicly noted (`73` prime / `570` yellow+FE). |
| `2021-02`–`2021-05` | `PT #5801..#7667` | `SalPhaseIon` token work; Puzzlehunt GitHub issues `#1–#7` open by `2021-05-17`. |
| `2022-05-27` | `PT #8152` | Full decoded URL / Phase 3 corpus circulating cleanly. |
| **`2023-01-12`** | **`PT #8352 / #8354`** | **Jrk:** *"I checked a certain GitHub yesterday... You guys are really getting close"* + *"theory of everything"*. |
| **`2023-02-23`** | **`PT #8446`** | **Jrk:** binary hint (*"in front of your eyes"*). |
| `2023-06-28` / `2023-07-22` | GitHub `#14 / #15` | Community Puzzlehunt Issues `#14` & `#15` (before `DBBI` and `FAED` were posted in `PT`). |
| **`2023-08-03`** | **`PT #8796`** | **Jrk:** *"Actually, the hardest part is done"*. |
| **`2023-08-06`** | **`PT #9599`** | **Jrk:** *"Once you hit a 'ying yang', you'll be able to solve it the same day"*. |
| `2023-08-23` | `PT #11597 / #11756` | `DBBI` string & `479` yellow prime sum first posted in Telegram (**after** `#8352`, `#8796`, `#9599`). |
| `2024-11-02` | `PT #28739` | Full `570`-char `FAED` string posted in `PT`. |
| **`2024-11-29`** | **`PT #32579`** | **Jrk:** *"If you guys got 1 microstep further... same day"*. |
| `2025-03-27` | `PT #37364` | `payload60` extracted. |
| **`2025-04-28`** | **`PT #39224 / #39237`** | **Jrk:** *"Did anyone found yingyang?... next phase... 2 hours max"*. |
| `2025-06-11` | `PT #43248` | `BTCSEED` / Bifid decode reported in `PT`. |
| `2026-09-07` | `naddiseo #14` | `1225 = 35²` expansion rediscovered (`0` mentions in `PT`). |

### 2. Minimal Historically Feasible Artifact Set

- By **`2023-01-12` (`PT #8352`)** and **`2023-08-03` (`PT #8796`)**, solvers publicly had: the `14×14` poster (`490/497/73` → `570`, `#FEFEFE`), the Architect speech (`1539`), `SalPhaseIon` / Cosmic Duality / yin-yang imagery, binary hints (`#8446`), and GitHub issues `#1–#15`. They **did NOT yet have** public `DBBI` (`2023-08-23`), `FAED` (`2024-11-02`), `BTCSEED` (`2025-06-11`), or `35×35 = 1225` (`2026-09-07`).
- By **`2024-11-29` (`PT #32579`)** and **`2025-04-28` (`PT #39224`)**, `FAED` and `DBBI` existed publicly in `PT`, while **`BTCSEED` (`2025-06-11`)** and **`35×35 = 1225` (`2026-09-07`)** were still unpublished in `PT`.
- **Conclusion:** Any reconstruction of Jrk's intended next step must **first** check what could be derived cleanly from the pre-August-2023 artifacts (plus `DBBI`/`FAED` once posted in late 2024) without assuming `1225 = 35²` or post-2025 abstractions were necessary for Jrk's 2023–2025 milestones.
