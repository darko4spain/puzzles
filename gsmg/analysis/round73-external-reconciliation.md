# ROUND 73 — External Evidence & Joint Structural Model

**Objective:** Independently verify and reconcile [turjaun985123/gsmgiopuzzle](https://github.com/turjaun985123/gsmgiopuzzle) (Discoveries `#1–#78`, Experiments `069–081`) with Rounds `70–72`, test the joint `10`-pair `BTCSEED`+`SHAKMODEST` conditional null, audit the `479` bridge, integrate verified negative coverage, resolve every apparent contradiction computationally, and propose up to three concrete, falsifiable, untested mechanisms.

---

## Executive Synthesis

1. **Track A (`SHAKMODEST` & Complete `9!` Census) — 100% Independently Verified ([round73_track_ac.py](../tools/round73_track_ac.py)):**
   - Full-period Bifid decryption of `FAED` (`570` chars) with `DBIFHCEGAKLMNOPQRSTUVWXYZ` begins `BTCSEEDDEOEMCKEADHBS...`. Taking the `0`-based **odd indices** (`1`-based even rail `BIFID[1:20:2] = TSEDOMKAHS`) and reversing gives **`SHAKMODEST`** (`10` chars, no `I/O` deletion), sharing `T, S, E` (`indices 1, 3, 5`) with `BTCSEED`.
   - Across all **`9! = 362,880` permutations** of `ABCDEFGHI` (completed alphabetically with `K..Z`), **`8`** keys yield `BTCSEED`, **`2`** (`DBIFHCEGA`, `DCGAHBEIF`) end in `KMODEST`, **`2`** (`DBIFHCEGA`, `ECGAHBDIF`) leave `256` symbols after stripping `I/O` from `BIFID[1::2]`, **`4`** yield sole `Z@97`, and **ONLY `DBIFHCEGA`** produces **both `BTCSEED` and `SHAKMODEST`**.
   - Neither `SHAKMODEST` nor `KMODEST` appeared anywhere in our local repository (`analysis/`, `tools/`, `data/`) prior to Round 73; `LEAD91 − VIC91 (mod 26)` yielding `YOUWON` at zero-based offset `21` (`64` letters remaining) is also independently reproduced.

2. **Track B (Reconciling Round 72 vs Exp `072`/`076` Under a `10`-Pair Marker-Conditioned Joint Null) — Contradiction Resolved ([round73_joint_null.py](../tools/round73_joint_null.py)):**
   - Conditioning on **all `10` pairs** producing `BTCSEED` + `SHAKMODEST` (`FAED[0:10] = 'faedggeedf'`, `FAED[285:295] = 'aiedaehahg'`) across **`N = 10,000`** replicates of three null models (`J1` global body bag, `J2` half-specific bags, `J3` within-selector-class `B/C/D/E` preserving legal `{a..i}` support & `29` `I/O` count):
     - **Why Round 72 `M2` missed Exp `072`:** Round 72 evaluated global `IC`, English correlation, bigrams, and half totals — on which `J1/J2/J3` match real `FAED` (`p = 0.66..1.00`, confirming no English plaintext body). It did **not** test the `16×N` row-homogeneity `χ²`.
     - **Exp `072` reproduces to 10 decimals (`full256 = 414.9997557998`, `after_SHA = 418.3309342487`, `after_Z = 350.7997228466`):** Under `J1`, `J2`, AND `J3`, `full256` (`p = 0.0003–0.0026`) and `after_SHA` (`p = 0.0010–0.0033`) pass Bonferroni (`α = 0.00385`), and `after_Z` passes BH-FDR (`p = 0.0040–0.0155, q <= 0.034`).
     - **Deconvolution Test (New Synthesis Finding):** Excising Round 71/72's `32`-char `e/g`-free tail `FAED[538:570]` (`afterZ_noTail = 320.05`) and `49`-char `d/h`-free band `[63:112]` (`afterZ_noTail_noDH = 267.80`) attenuates the `16×N` statistic yet leaves genuine BH-FDR signal (`p = 0.0070–0.0189, q <= 0.035`). Meanwhile `FAED`'s second half (`H2[295:570]`) carries both within-half drift (`H2_drift = 18.42, p = 0.0135–0.0205, q <= 0.034`) and `eg_tail = 32` (`p = 0.0001–0.0005, q <= 0.0033`), whereas `H1_drift` (`11.59, p = 0.13–0.17`) is null-consistent.

3. **Track C (`479` Bridge Audit):**
   - Verified `BTCSEED(7) + block_Z(91, ending Z@97) + suffix(472) = 570`, `7 + 472 = 479`, exact `source472 = FAED[49:285] + FAED[334:570]`, `148` out-of-alphabet `{L,M,Q,R,V,W}` symbols when inverse-encoding `BTCSEED + suffix472`, and normalized `Architect[472:] = TAKETHEPRIVATEKEY...`, `Architect[479:] = PRIVATEKEY...` (`1539` chars).
   - **Critical Dependency & `FE` Conflict:** Once `len(FAED) = 570` and `len(decoded[7:98]) = 91`, **`479 = 570 − 91` is algebraically forced** (not a second independent match). Conditional on the `10` header pairs, `P(H/H @ pair 48) = 0.00056154` (unconditional `0.00050206`; post-hoc `14.3%` anywhere). Crucially, **`Y479` requires excluding `#FEFEFE` BEFORE numbering the remaining `24` markers (`2..89` → `B484/Y479`)**, which conflicts with `DBBI` slot 21 requiring **`FE = Blue` (`2..97` → `B563/Y497`)**.

---

## Track A — `SHAKMODEST`, Naming Conventions & `9!` Census

Cloned locally to [turjaun985123-gsmgiopuzzle](../data/external/turjaun985123-gsmgiopuzzle); complete census reproduced in [round73_track_ac.py](../tools/round73_track_ac.py):

- **Terminology Reconciliation:** In `0`-based indexing of `BIFID[0..569]`, **`BTCSEED`** occupies `0..6`. The `{B,C,D,E}` selector channel sits at `0`-based **even** indices (`0,2,4,...`), while the `25`-letter payload channel (`even285` in `turjaun985123` because it is `1`-based even: `2,4,6,...`) sits at `0`-based **odd** indices (`1,3,5,...`, giving `256` chars after `I/O` removal). `BIFID[1:20:2]` = `TSEDOMKAHS`, whose full-channel reverse ends in **`SHAKMODEST`** (`FAED[0:10] = 'faedggeedf'`, `FAED[285:295] = 'aiedaehahg'`, sharing `T,S,E` at `BIFID[1,3,5]`).

| `Key9` (`SQUARE[:9]`) | Reversed `BIFID[1:20:2]` | Ends `KMODEST` | Equals `SHAKMODEST` | `len(BIFID[1::2] \ I,O)` | `Z` count & index |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `DBIFGCEHA` | `UIAHWYDEST` | `False` | `False` | `261` | `8 @ [81, 151, 197, 199, 219, 297, 361, 469]` |
| **`DBIFHCEGA`** | **`SHAKMODEST`** | **`True`** | **`True`** | **`256`** | **`1 @ [97]`** |
| `DCGAHBEIF` | `SHFKMODEST` | `True` | `False` | `248` | `1 @ [97]` |
| `DCHAGBEIF` | `UHFIWYDEST` | `False` | `False` | `255` | `8 @ [81, 151, 197, 199, 219, 297, 361, 469]` |
| `EBIFGCDHA` | `UHFIVYDEST` | `False` | `False` | `255` | `8 @ [81, 151, 197, 199, 219, 297, 361, 469]` |
| `EBIFHCDGA` | `SKFHLODEST` | `False` | `False` | `248` | `1 @ [97]` |
| `ECGAHBDIF` | `SKAHLODEST` | `False` | `False` | `256` | `1 @ [97]` |
| `ECHAGBDIF` | `UIAHVYDEST` | `False` | `False` | `261` | `8 @ [81, 151, 197, 199, 219, 297, 361, 469]` |

- **Cross-Stage `LEAD91 − VIC91 (mod 26)`:** Confirmed verbatim (`VOZIJBDTIQBRGVEOMZNBCYOUWONXCPKWGBNAXDGJGDUNNVMPABTAFPAAXMJYLZBUWERDNXYDESKUOBXCAMVDJLQTSGA`), with **`YOUWON`** at zero-based offset `21` followed by `64` letters.

---

## Track B — Joint Null Model (`10` Marker Pairs Preserved, `N = 10,000`)

Evaluating `13` pre-specified metrics across `N = 10,000` replicates in [round73_joint_null.py](../tools/round73_joint_null.py) with **Bonferroni (`α = 0.05/13 = 0.00385`)** and **BH-FDR (`q = 0.05`)**:

| Metric | Observed | `J1` (Global 550 bag) Mean ± SD (`p`, `q`) | `J2` (Half 275+275 bags) Mean ± SD (`p`, `q`) | `J3` (Within-`BCDE` class) Mean ± SD (`p`, `q`) |
| :--- | :---: | :--- | :--- | :--- |
| **`full256` row `χ²`** | `415.000` | `330.67 ± 24.86` (**`BONF** p=0.0021`**, `q=0.0091`) | `331.95 ± 25.46` (**`BONF** p=0.0026`**, `q=0.0143`) | `328.92 ± 22.35` (**`BONF** p=0.0003`**, `q=0.0033`) |
| **`after_SHA` (`>=10`)** | `418.331` | `332.85 ± 25.29` (**`BONF** p=0.0020`**, `q=0.0091`) | `334.55 ± 25.94` (**`BONF** p=0.0033`**, `q=0.0143`) | `332.88 ± 23.29` (**`BONF** p=0.0010`**, `q=0.0043`) |
| **`after_Z` (`>=49`)** | `350.800` | `288.20 ± 24.56` (`FDR* p=0.0130, q=0.0241`) | `289.43 ± 25.10` (`FDR* p=0.0155, q=0.0336`) | `282.97 ± 22.18` (`FDR* p=0.0040, q=0.0130`) |
| **`afterZ_noTail` (`49..252`)** | `320.048` | `249.12 ± 24.38` (`FDR* p=0.0070, q=0.0182`) | `251.41 ± 25.05` (`FDR* p=0.0097, q=0.0315`) | `259.16 ± 23.93` (`FDR* p=0.0158, q=0.0342`) |
| **`afterZ_noTail_noDH`** | `267.801` | `206.50 ± 23.92` (`FDR* p=0.0124, q=0.0241`) | `206.87 ± 24.06` (`FDR* p=0.0133, q=0.0336`) | `214.28 ± 22.64` (`FDR* p=0.0189, q=0.0351`) |
| **`IC_275`** | `0.0505` | `0.0502 ± 0.0012` (`ok p=0.738`) | `0.0504 ± 0.0011` (`ok p=0.843`) | `0.0505` (`fixed p=1.000`) |
| **`r_eng275`** | `0.2899` | `0.3132 ± 0.0851` (`ok p=0.772`) | `0.3196 ± 0.0802` (`ok p=0.714`) | `0.2899` (`fixed p=1.000`) |
| **`bg_ll275`** | `-4.2648` | `-4.2934 ± 0.1122` (`ok p=0.810`) | `-4.2722 ± 0.1055` (`ok p=0.943`) | `-4.1602 ± 0.0751` (`ok p=0.175`) |
| **`z_half275`** | `+3.0706` | `+0.0011 ± 1.0026` (`FDR* p=0.0044, q=0.0143`) | `+3.0706` (`fixed`) | `+3.0706` (`fixed`) |
| **`H1_drift` (`10..284`)** | `11.587` | `8.02 ± 3.90` (`ok p=0.170`) | `8.05 ± 3.99` (`ok p=0.173`) | `7.44 ± 3.66` (`ok p=0.129`) |
| **`H2_drift` (`295..569`)** | `18.419` | `8.07 ± 4.01` (`FDR* p=0.0205, q=0.0333`) | `8.06 ± 3.95` (`FDR* p=0.0184, q=0.0342`) | `8.33 ± 3.69` (`FDR* p=0.0135, q=0.0342`) |
| **`MI_H1H2` (lag-0 bits)** | `0.1720` | `0.1868 ± 0.0325` (`ok p=0.660`) | `0.1871 ± 0.0325` (`ok p=0.662`) | `0.1720` (`pair-invariant`) |
| **`eg_tail` (`FAED[538:]`)** | `32.000` | `2.26 ± 2.67` (**`BONF** p=0.0001`**, `q=0.0013`) | `2.70 ± 3.08` (**`BONF** p=0.0001`**, `q=0.0013`) | `3.19 ± 4.74` (**`BONF** p=0.0005`**, `q=0.0033`) |

**Key Structural Takeaways:**
1. Residual `even256` row drift (`415.0 / 418.3 / 350.8`) **genuinely survives** conditioning on all `10` `BTCSEED`+`SHAKMODEST` marker pairs across `J1`, `J2`, and `J3`.
2. Deconvolution (`afterZ_noTail`, `afterZ_noTail_noDH`) proves Round 71/72's `eg_tail = 32` (`q <= 0.0033`) and `H2_drift = 18.42` (`q <= 0.034`) contribute to `H2` non-stationarity, **while distributed row drift across the remaining `BIFID[21::2]` body ALSO persists (`q = 0.018–0.035`)**.
3. `MI(FAED[10:285], FAED[295:570]) = 0.1720` bits matches independent shuffles (`p = 0.66`) — showing **zero lag-`0` positional coupling** between `H1` and `H2` outside the `10` header pairs and pair `48` (`Z@97`).

---

## Track C — The `479` Bridge Verification

- `BIFID[0:7] = BTCSEED` (`7`), `BIFID[7:98]` = `91` ending at unique `Z@97`, `BIFID[98:570]` = `472`, `7 + 472 = 479`.
- Exact source inverse of `decoded[98:570]` = `FAED[49:285] + FAED[334:570]` (`236 + 236 = 472` symbols all in `{a..i}`). Joining `BTCSEED + decoded[98:570]` (`479` chars) and inverse-encoding produces `148` out-of-alphabet symbols (`L, M, Q, R, V, W`).
- Primary `phase3.2.txt` AES decrypt (`1539`-byte EBCDIC blob) normalized to `[A-Z]` (`1539` chars) yields `Architect[472:489] = TAKETHEPRIVATEKEY` and `Architect[479:489] = PRIVATEKEY`.
- Canonical `puzzle.png` spiral prime assignments:
  - **`24`-prime schedule (`FE` excluded BEFORE numbering `2..89`)**: **`Blue = 484, Yellow = 479`**.
  - **`25`-prime schedule (`2..97`, `FE = 73`)**: `FE = Blue` (`DBBI`-consistent) → **`Blue = 563, Yellow = 497`**; `FE = Yellow` → **`Blue = 490, Yellow = 570`**; dropping `FE = 73` after numbering → `Blue = 490, Yellow = 497`.
- **Assessment:** `479` is **arithmetically forced** by `570 − 91` once `Z@97` is treated as a `91`-char block boundary, and `Y479` conflicts with `DBBI`'s `FE = Blue` (`497/563`) prime-slot classification unless two different prime-assignment schedules govern `SalPhaseIon` (`DBBI`, `25` markers) vs the Architect pointer (`24` Blue/Yellow markers).

---

## Track D — External Negative Integration & Contradiction Resolution

Imported verified negative coverage from `turjaun985123/gsmgiopuzzle` Experiments `069–081`:

| External Experiment / Discovery | Verified Scope & Results Integrated | Relationship / Contradiction with Rounds `43–72` |
| :--- | :--- | :--- |
| **Exp `070` / Discovery `#74`** | Exhaustive **`2^23 = 16,777,216`** static bit-maps on `even256` (`33,554,418` pubkey checks, forward & reversed) + `1,140` prime/parity + `11,652` coupled prime predicates → **`0` hits**. | Closes ALL raw `256`-bit static letter→bit scalars (orthogonal to AES/hash); compatible with Round 70 control closure. |
| **Exp `070`/`071` / Discovery `#73`, `#75`** | `shabef = SHA256` (`b=2,e=5,f=6`); `18` `SHAKMODEST`/`YOUWON` literals, `3,000` BIP32/39 wallet keys, `858` password assemblies, `96` base-`25` AES decrypts (`SHA256(KMODEST)` etc.), `70` `LEAD91`/`VIC91`/`479` cross-stage bridge forms, `15` `{2,3,5,7}` source-mask forms → **`0` hits**. | Newly closes `SHAKMODEST` / `YOUWON` / `base25` / `source472` literal paths not previously in our `tested.md`. |
| **Exp `072` / Discovery `#77`** | `6,912` dynamic `{2,3,5,7}` bit-position paths (`5,328` unique materials, `95,904` AES paths; disjoint from `070`) → **`0` hits**; `after_Z` `16×16` row `χ² = 350.80` (`p = 0.00065`). | Reconciled via `round73_joint_null.py`: Round 72 `M2` missed `16`-row drift; under `J1–J3` both `even256` row drift and `eg_tail` survive jointly. |
| **Exp `073–075` / Discovery `#78`** | Repaired A10 `k=2` oracle vector bug (`1CUNEB...` was `k=3`; true `k=2` is `1cMh228HTCiwS8ZsaakH8A8wze1JR5ZsP`); verified `528` Batch-001 checks (`columnar`, `routes`, `selector-shift`, `bifid2`, `numeric`, `digitstreams`, `halfsplit`) + Batch-003 digit-stream/blob checks (`156` + `640` + `12`) → **`0` hits**. | Confirms our `oracle.py` SECP256K1 validation and closes multi-width columnar/route/Bifid-2 passes on `even256`. |
| **Exp `076–080`** | CI-verified localisation of `even256` drift to **columns `{4, 9}` and classes `{B, D}`** (`D04`, `p = 0.0002`); `0` hits across `{4,9}×{B,D}` restricted decoders (`504` tries, `077`), odd-row stream (`079`), and repaired shape controls (`080`: **`shape verdict NONE`, `contrast NOT supported`**). | Aligns cleanly with Round 71/72's rejection of a simple step-change at midpoint `285`: structure is localized/tail-weighted (`H2`, cols `{4,9}`, `FAED[538:570]`) rather than a global two-half step. |
| **Exp `081` (`2026-12-06`, pre-CI)** | Tests permutation carriers (`Lehmer`, `rank`, `inversion`) on `full256` / `after_Z`, `J05` cross-object Kendall-τ consistency, and `072` `16`-row `χ²` on `LEAD91`/`suffix472` (`432 + 288` attempts). | Distinct from `FAED`-space reverse-overlap & `source472` `SHA256("kmodest")` mod-`9` checks proposed in Track E below. |

---

## Track E — Two-Object Construction Synthesis & Proposed Untested Mechanisms

### Can One Simple Two-Half ("Yin / Yang") Construction Explain All Four Features?
- **Yes algebraically, No as one English Bifid plaintext:** Under full-period Bifid (`DBIFHCEGAKLMNOPQRSTUVWXYZ`), `FAED` equals two `285`-char `{a..i}` arrays **`H1 = FAED[0:285]`** (`exp_weight = 600 = 24×25`, `r1 = 0.558`, `H1_drift = 11.59 ok`) and **`H2 = FAED[285:570]`** (`exp_weight = 625 = 25²`, `r1 = 0.432`, `H2_drift = 18.42 q=0.034`, terminating in `32`-char `e/g`-free `FAED[538:570]`). Because lag-0 `MI(H1[10:285], H2[295:570]) = 0.1720` bits matches independent half-shuffles (`p = 0.66`), **the two `285`-char halves behave like two independently generated/asymmetric `{a..i}` objects ("Yin" & "Yang") stitched by Bifid pairing** around a shared `10`-pair header (`FAED[0:10]='faedggeedf'`, `FAED[285:295]='aiedaehahg'` → `BTCSEED` + `SHAKMODEST`) and a single `H/H` meeting at pair `48` (`Z@97`, splitting `91 + 472`).

### Three Untested Mechanisms with Falsifiable Predictions (Zero Overlap with `tested.md` / `dead_ends.md` / Exps `070–081`)

1. **Mechanism 1 — Antiparallel (`H1` vs `reversed H2`) Pairing / Complement Fold:**
   - *Rationale:* Everyone (`075`, `076`, `081`, Round 70) aligned `FAED[k]` with `FAED[285+k]` (`lag 0` forward) — where `MI = 0.1720` (`p = 0.66`). Nobody tested pairing **`H1[k]` with `H2[284−k]`** (a Yin-Yang `180°` fold in `{a..i}` digit space, directly pairing `FAED[0:32]` against the `32`-char `e/g`-free tail `FAED[538:570]`). Note `tested.md` L182 applied `taijitu 180°` only to `BIFID` mod-`25` outputs, never `{a..i}` source digits (`mod 9` / `mod 10` / `MI`).
   - *Falsifiable Prediction:* Compute `MI(FAED[0:285], FAED[285:570][::-1])` and `(FAED[k] + FAED[569−k]) mod 9` / `mod 10` uniformity across `10,000` `J2` shuffles: falsified if `p >= 0.005` or if `FAED[0:32]` shows no inverse/complementary structure matching `FAED[538:570]`.

2. **Mechanism 2 — `SHA256("kmodest")` Running-Key Decrypt on Intact `source472` (`a..i` → `0..8`) or `suffix472`:**
   - *Rationale:* Exps `070`/`071`/`075` tested `SHA256("kmodest")` (`7782502c6a6ad8b6b33f3d517b0ee217a15fef516e4e4d0f2f921ffa66c33974`) ONLY as an AES passphrase / raw key, and `073 A04` ran `SHAKMODEST` Vigenère only on `even256` (stripped of `I/O` and odd-selectors). Nobody tested `SHA256("kmodest")` as a **stream/running key (hex nibbles or bytes mod `9` / mod `25`)** on the exact Z-cut source **`source472 = FAED[49:285] + FAED[334:570]`** (`a..i`) or **`suffix472 = BIFID[98:570]`** (`472` = `59` bytes × `8` bits!).
   - *Falsifiable Prediction:* Under cyclic subtraction/addition of `SHA256("kmodest")` bytes/nibbles (`mod 9` on `source472`, `mod 25` on `suffix472`), the decrypted stream must either exhibit `IC > 0.065` / structured ASCII–hex (`>= 80%` printable or valid WIF/hex), or collapse `H2` drift (`chi2` reduction); falsified if `IC <= 0.055` and `0` prize/AES hits result.

3. **Mechanism 3 — `H2`-Localized Low-Order Sequential / Autoregressive Constraint (`FAED[295:570]` vs `H1`):**
   - *Rationale:* Round 73 proved `H2_drift = 18.42` (`q = 0.034`) and `eg_tail = 32` (`q = 0.0013`) live inside `H2`, while `H1_drift = 11.59` (`p = 0.17`) is null-consistent, and Exp `080` found no pure even-parity/cell shape globally. Nobody tested lag `1..16` autocorrelation and transition-matrix sparsity on **`H2` (`FAED[295:570]`) separately from `H1` (`FAED[10:285]`)** in `{a..i}` digit space.
   - *Falsifiable Prediction:* Measure `lag 1..16` digit `MI` and modular difference `(FAED[i] − FAED[i−L]) mod 9` `χ²` on `H2[10:]` vs `H1[10:]` against `10,000` `J2` shuffles: falsified if `H2` exhibits zero lag `1..16` transition structure passing `α = 0.05/16 = 0.003125`.
