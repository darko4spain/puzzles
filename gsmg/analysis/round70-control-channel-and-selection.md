# Round 70 — Binary Control Channel, Single Z, Information Selection, Oracle Coverage & Creative Non-Ciphertext Models

**Date:** 2026-12-07
**Script Executed (Track D):** [round70_gap_check.py](../tools/round70_gap_check.py) (all self-tests passed; strictly disjoint gap closure; **0 hits**).
**Epistemic Rule:** Negative results are reported with the same rigor as positive results; statistical properties arising algebraically from known mappings or selected retrospectively are explicitly separated from genuine independent signal.

---

## Executive Summary

| Track | Question | Verdict | Key Quantitative / Forensic Result |
|---|---|---|---|
| **A. Binary Control Channel** | Does the `{D,B,C,E}` (`00,01,10,11`) even channel carry independent structure or control the odd channel? | **Falsified as an independent channel** | `r0` (`159/285`) and `r1` (`123/285`) are statistically independent ($\chi^2 = 0.008$, `p = 0.93`); runs test `|z| <= 0.51`; conditional `MI(even, odd | c0≠4, c1≠4) = 0.16372 bits` (`p = 0.4327`). Only real feature is FAED's half-to-half `row-1` shift (`z = +3.016`), an algebraic projection of FAED's own `g/h/i` composition. |
| **B. The Single `Z`** | Is the lone `Z` at `BIFID[97]` (`FAED[48]='h'`, `FAED[333]='h'`) a deliberate delimiter? | **Falsified** | Given `H1 = 19` and `H2 = 39`, `E[X] = 2.60–2.64` across unconditional (`N=285`), header-fixed (`N=281`), and row-conditioned models: **`P(X = 1) = 17.5%–18.0%`** and `P(X <= 1) = 22.7%–23.5%`. Zero pre/post-`Z` discontinuity (`O`, `I`, `IC`). |
| **C. Information Selection** | Do `"zeroed out"`, `"ASCII 127"`, `"remove correct hint"`, `"1 microstep"`, `"in front of your eyes"`, or `"source codes"` authorize an untested cut/mask? | **No new mask; `"ASCII 127"` retired as joke** | Full Telegram context (`PT #32600 → #32613 → #32627 → #32644`) confirms `"ASCII 127"` was a joke (`PT #32644`: *"This is so true..."* replying to *"Jrk can't even say a joke without it being seen as a hint"*). Existing `"zeroed out"`/`remove` conventions are already modeled. |
| **D. Oracle Coverage Matrix** | Which candidate × cipher × KDF × binary-validator cells remained untested? | **Closed (`0` hits)** | Gap D1 (`Camellia-256/128`, `SEED`, `IDEA`, `PBKDF2-10k`, `sha256hex`/`sha256raw` on `AES-128/192/BF/3DES` across `30` core strings): `4,410` trials, `9` padding passes, **0 hits**. Gap D2 (`25,539` post-Round-10 disjoint candidates with `pad==16`/magic/`secp256k1` binary validator on `p32_trailing` + `salph_inner`): `204,312` trials, `790` padding passes, **0 hits**. |
| **E. Non-Ciphertext `FAED` Models** | Does `FAED` work as a selection mask, control stream, 2D/RLE bitmap, step-walk, or verification object? | **4 operational models falsified; binding/shape residue remains** | `rbits` selection on Architect speech, 2D grids (`z ∈ [-2.09, +1.48]`), `35×35` vertical neighbor check (`z = +0.05`), `3,079`-bit RLE (`printable = 0.1797`), and speech step-walk (`IC ≈ 0.066`, `0` keywords) all fail. Only the documented cross-artifact bindings (`570 = yellow+FE`, `1225 = 35^2`, `z=+3.016` half gradient) remain unexplained. |

---

## Track A — Binary Control Channel (`{D,B,C,E}` & Two 285-Bit Planes)

### A.1 Independent Verification of the Algebraic Identity

Using the `DBIFHCEGA`-keyed 5×5 Polybius square `DBIFH / CEGAK / LMNOP / QRSTU / VWXYZ` with zero-based coordinates `(r, c)`:
- `D = (0,0) = 00₂ (0)`, `B = (0,1) = 01₂ (1)`, `C = (1,0) = 10₂ (2)`, `E = (1,1) = 11₂ (3)`.
- All nine `FAED` input letters sit strictly in rows `0` and `1`:
  - Row `0`: `b (0,1)`, `d (0,0)`, `f (0,3)`, `h (0,4)`, `i (0,2)`
  - Row `1`: `a (1,3)`, `c (1,0)`, `e (1,1)`, `g (1,2)`
- Splitting `FAED` (`570` chars) into two 285-char halves (`FAED[0:285]`, `FAED[285:570]`), full-period Bifid decryption separates cleanly into two algebraically deterministic projections:
  - `BIFID[2k]   == SQ[row(FAED[k]), row(FAED[k+285])]` (verified exact over all `285` even positions)
  - `BIFID[2k+1] == SQ[col(FAED[k]), col(FAED[k+285])]` (verified exact over all `285` odd positions)
- The first four even-indexed characters of `BTCSEED` are `B, C, E, D`, corresponding to `01, 10, 11, 00` (decimal `1, 2, 3, 0`). The full 285-symbol restricted stream therefore represents `570` bits as `(r0, r1)`, where `r0[k] = row(FAED[k])` and `r1[k] = row(FAED[k+285])`.

### A.2 Prior Ledger Coverage of This Exact Bit Representation

Earlier rounds already tested substantial portions of this representation (`analysis/tested.md` + `tools/`):
- **2026-11-28 ([classbits_keys.py](../tools/classbits_keys.py), [tested.md](tested.md#L77)):** Mapped `D/B/C/E` to 1-bit row/col and 2-bit base-4 streams (`285` full and `256` `I/O`-stripped), testing halves, reversals, polarities, and SHA-256 against `1GSMG1JC9...` and `17ucy1K9...` (**0 hits**).
- **2026-12-01 ([tested.md](tested.md#L181)):** Tested `{B,C,D,E}`-conditioned transposition partitions of the 285-letter odd stream (**0 hits**, no English/tokens).
- **2026-12-02 Round 45 ([tested.md](tested.md#L287-L309)):** Tested `H1` (2×2 `r0, r1` independence, $\chi^2 = 0.01$; `P2` 2-bit ASCII across 24 maps × 8 offsets × 2 dirs, `P = 0.990`), `H3` (class zeroing), and `H4` (`I(E; O) = 0.347` bits, below random square mean `0.392`, rank `158/200`).
- **2026-12-04 Round 58 ([tested.md](tested.md#L625)):** Tested full-width base-4 scalars of `class285` (`BCDE`/`DBCE`, fwd/rev) across EC relations `{k, k±1, 2k, k/2, n−k}` (**0 hits**).

### A.3 The Two Verbatim 285-Bit Planes

- **Plane `r0` (`FAED[0:285]` row bits; `159` ones / `126` zeros, proportion `0.5579`):**
```text
01101111001001000111101010010010101111011010111101110100101001001110010011011001000111111111001
11011111110011101001000110100101011010011111101000111101111000001110101110001111110001101000111
11011010110101011011101111101100010000000111101010111010110110001001110000110001010001101000011
```

- **Plane `r1` (`FAED[285:570]` row bits; `123` ones / `162` zeros, proportion `0.4316`):**
```text
10101101010010001000000111000100000010001100000101010100010111111110101101111111000100100000100
00111011001111101010010101111100101111101000101000001111000010001000010000111011110001010001100
11001000110101101110001000000000101101010110111101001001000010101110000000000001010100001000001
```

- **Combined `r0 || r1` (`570` bits):** `282` ones / `288` zeros (`0.4947`). Notice also the `p47` `d/h`-free run observed earlier (`FAED[63:110]`, visible around `01111111110011101111111...` in `r0`, since `d,h` both have `row=0` while `f,i,b` still supply `row=0` elsewhere).

### A.4 Null-Model Evaluation & Conditional Channel-Coupling Test

| Diagnostic | Observed | Null Expectation | Statistic / p-value | Verdict |
|---|---|---|---|---|
| **Wald-Wolfowitz Runs (`r0`)** | `144` runs | `141.59` | `z = +0.290` | Consistent with iid Bernoulli |
| **Wald-Wolfowitz Runs (`r1`)** | `137` runs | `140.83` | `z = -0.463` | Consistent with iid Bernoulli |
| **Runs (`r0 || r1`, `570b`)** | `280` runs | `285.97` | `z = -0.500` | Consistent with iid Bernoulli |
| **Runs (`interleaved`, `570b`)** | `292` runs | `285.97` | `z = +0.506` | Consistent with iid Bernoulli |
| **Runs (`r0 XOR r1`, `285b`)** | `132` runs | `143.48` | `z = -1.363` | Consistent with iid Bernoulli |
| **2×2 Independence (`r0` vs `r1`)** | `D=72, B=54, C=90, E=69` | `71.6, 54.4, 90.4, 68.6` | $\chi^2 = 0.008$, `df=1`, `p = 0.93` | Completely independent |
| **Max Autocorrelation (`r0 / r1 / both`)** | lags `93 / 123 / 225` | `—` | `|z| = 3.07 / 3.38 / 3.07` | Expected extreme across 142–285 lags |
| **Byte/ASCII (`5` streams × `2` pol × `2` bitorder × `8` off)** | max printable `0.543` (`r0^r1`, inv=1, MSB, off=1) | random ~`0.37` | No legible ASCII | **Null** |
| **Conditional `MI(even, odd | c0≠4, c1≠4)` (`n = 228`)** | `0.16372` bits | `3,000` shuffles | **`p = 0.4327`** | **No cross-channel selection/control** |
| **Within- & Cross-Half `MI(r, c | c≠4)`** | `(r0,c0) 0.01849` (`n=266`); `(r1,c1) 0.00168` (`n=246`); `(r0,c1) 0.00470`; `(r1,c0) 0.00277` | `3,000` shuffles each | `p = 0.0790, 0.9050, 0.6643, 0.8087` | Independent once `c=4 ⇒ r=0` is conditioned out |
| **Half-1 vs Half-2 `row=1` shift (`r0` vs `r1`)** | `159/285 (0.5579)` vs `123/285 (0.4316)` | `282/570 (0.4947)` | **`z = +3.016` (`p = 0.0026`)** | **Real non-stationarity inside `FAED`** (`g: 63→44`, `h: 19→39`, `i: 29→46`) |

**Track A Conclusion:** Once you condition out the trivial algebraic lock `col=4 ('h') ⇒ row=0`, the `{D,B,C,E}` stream shows **zero mutual information (`p = 0.4327`)** with the unrestricted odd stream and zero independence violation between halves ($\chi^2 = 0.008$). Even `O` (`16` occurrences: `E:5, C:5, D:5, B:1`) and `I` (`13` occurrences: `D:3, C:5, E:3, B:2`) track the `c≠4` marginal proportions (`D:47, B:46, C:66, E:69` out of `228`). There is no independent control channel in `{D,B,C,E}`; the sole genuine statistical signal (`z = +3.016`) lives in `FAED`'s own first-half vs. second-half letter counts (`g` heavier in H1 `63 vs 44`; `h, i` heavier in H2 `39 vs 19` and `46 vs 29`).

---

## Track B — The Single `Z` Verification & Hypergeometric Analysis

### B.1 Exact Source Verification

- **Verified:** Across all `570` characters of `BIFID`, **`Z` occurs once at zero-based index `97`** (one-based position `98`), pairing index `k = 48` (`(97 - 1) / 2 = 48`):
  - `FAED[48]  = 'h'` → square position `(0, 4)`
  - `FAED[333] = 'h'` → square position `(0, 4)` (note `48 + 285 = 333`)
  - Combined row coordinate `(0, 0) → D` at `BIFID[96]`; combined col coordinate `(4, 4) → SQ[24] = Z` at `BIFID[97]`.
- Because `h` is the **only** `FAED` input letter in column `4`, the count `X` of `'Z'` symbols in `BIFID` equals **literally** the count of aligned `('h', 'h')` pairs at `(k, k + 285)`.

### B.2 Exact Hypergeometric & Conditional Permutation Models

Actual counts in `FAED`: `H1 = 19` (`FAED[0:285]`), `H2 = 39` (`FAED[285:570]`), total `58`. Header-pinned prefix `FAED[0:4] = 'faed'` and `FAED[285:289] = 'aied'` contain **0** `'h'` characters.

| Null Model | Parameters | `E[X]` | `P(X = 0)` | `P(X = 1)` | `P(X <= 1)` | `P(X >= 1)` |
|---|---|---:|---:|---:|---:|---:|
| **1. Unconditional Hypergeometric** | `N = 285, K1 = 19, K2 = 39` | `2.6000` | `0.05525` | **`0.17958`** | `0.23483` | `0.94475` |
| **2. Header-Fixed Hypergeometric** | `N = 281, K1 = 19, K2 = 39` | `2.6370` | `0.05276` | **`0.17455`** | `0.22731` | `0.94724` |
| **3. Exact Row-Conditioned Model** (fixing `r0, r1` overlap `n00 = 72`, `n0_1 = 126`, `n0_2 = 162`) | `n00 = 72, H1 = 19, H2 = 39` | `2.6138` | `0.05344` | **`0.17701`** | `0.23045` | `0.94656` |

### B.3 Delimiter Test: Pre-`Z` vs. Post-`Z` Structure

| Segment | `n` (pairs) | `r0` mean | `r1` mean | Even `{D, B, C, E}` | `O` rate | `I` rate | `IC(odd)` |
|---|---:|---:|---:|---|---:|---:|---:|
| **Pre-`Z` body (`k = 4..47`)** | `44` | `0.591` | `0.318` | `D:11, B:7, C:19, E:7` | `2` (`0.045`) | `2` (`0.045`) | `0.0455` |
| **Post-`Z` body (`k = 49..284`)** | `236` | `0.555` | `0.453` | `D:59, B:46, C:70, E:61` | `14` (`0.059`) | `11` (`0.047`) | `0.0509` |

**Track B Verdict:** Finding `X = 1` when `P(X = 1) ≈ 17.5%–18.0%` (`P(X <= 1) ≈ 23%`) is completely unremarkable — nearly 1 in 5 random permutations yields exactly one `Z`, and ~50 of 285 circular rotations (`tested.md` L171) give `X = 1` as well. Furthermore, there is zero structural shift in `O`/`I` density or `IC` across `Z`, and `tested.md` L171 already falsified 472-bit poster binary encodings after `Z`. **The single `Z` is an ordinary coordinate-collision artifact, not an intentional delimiter.**

---

## Track C — Information Selection (Conversational Context Audit)

Examining all six phrases in their full unedited Telegram / puzzle context:

| Phrase | Primary Source & Full Verbatim Context | Hint Status | Operational Authorization? |
|---|---|---|---|
| **1. `"zeroed out"`** | **`PT #7998–#8000` (`2021-12-26`, in the `"another door"` thread):** *"The previous 'there is another door hint' is still a thing... We've seen prime numbers being mentioned; well, that is definitely an aspect which is required to proceed. Furthermore, along the way, some characters need to be 'zeroed out'.."* | **Genuine creator hint** (attached to `"another door"`, which post-dates SalPhaseIon discovery). | **No untested simple mask left:** Already tested across `o→0` decimal, `#FEFEFE`/prime-cell zeroing, `I`/`O` removal, and `TOE→TE` (`O` zeroed). Still lacks an unambiguous index rule on a target. |
| **2. `"ASCII 127"`** | **`PT #32600 → #32613 → #32627 → #32644` (`2024-11-29`):**<br>• `#32600` (ArchOptic): *"What character do I have to imagine myself as?"*<br>• `#32613` (Jrk, replying to `#32600`): *"I think I'll be going for ASCII 127 myself. But not overly dramatic."* (`ASCII 127` = `DEL` = delete / kill oneself in Matrix terms; `#32606` had just joked *"YOU ARE NOT THE CHOSEN ONE"*, and `#32624` immediately understood *"As per matrix revolution to solve the puzzle you need to sacrifice yourself 🙃"*).<br>• `#32627` (silver_anth): *"Jrk can't even say a joke without it being seen as a hint hahaha"*<br>• **`#32644` (Jrk, replying directly to `#32627`): `"This is so true. I must say, with that in mind, it makes typing any message here a bit more challenging."`** | **RETIRED AS A JOKE, NOT A HINT.** | **Explicitly NO.** Jrk directly affirmed `#32627`'s statement that solvers were misreading his joke as a hint. Prior rounds citing `"ASCII 127"` as a deletion clue misread `#32613` out of thread context. |
| **3. `"removethecorrecthint"`** | **`CG #26082–#26113` (`2019-04-01`, April 1 Rickroll):** Caesar(+3) inside Blob 1 yielded `"removethecorrecthinttoproceedtothenextstage"`, paired with `'esrever'` in Blob 2 (`CG #26108`). | **Verified April 1 puzzle convention.** | **Already transferred:** `SalPhaseIon` mirrors this exact trick by embedding `enter` inside `salph_inner` (`enter` removed to assemble 96 B `Salted__`; Round 48b). No new untested hint remains inside `PT-phase32` or `p32_trailing`. |
| **4. `"one microstep"`** | **`PT #32577–#32579` (`2024-11-29`, replying to `#32577` *"for years we talk about the same things and cannot even understand/decipher dbbi or faed"*):** *"If you guys got 1 microstep further, the puzzle will likely be solved the same day."* | **Progress assessment** (similar to `PT #9599` / `#39224`), not an instruction. | **No operational mask/rule specified.** |
| **5. `"in front of your eyes"`** | **`PT #8446` (`2023-02-23`, echoed `#8483`):** `...wewontgiveawaythepassworditsinfrontofyoureyesbutyourenotseeingitverylaststepisatruegiveawaypromised` | **Genuine encoded hint text.** | Describes *where* the password lives (visible/held material), **not** a specific deletion or masking rule. |
| **6. `"returning to the source codes"`** | **`PT-phase32` Architect speech:** `THE FUNCTION OF THE YOU IS NOW TO RETURN TO THE SOURCE CODES ALLOWING A TEMPORARY DISSEMINATION OF THE CODE YOU HOPEFULLY CARRY REINSERTING THE PRIME BASICS` | **Verified in-puzzle *Matrix Reloaded* adaptation** (`Source → source codes`, `program → basics`). | Exhaustively audited in Round 66 (`0` Telegram glosses; no specific untested bitmask operation uniquely selected). |

**Track C Takeaway:** Once `"ASCII 127"` is properly retired as thread banter (`PT #32627/#32644`) and `"removethecorrecthint"` is recognized as already implemented by removing `enter` from `salph_inner`, **no unapplied literal deletion/masking recipe remains in the creator corpus.**

---

## Track D — Oracle Coverage Matrix & Disjoint Gap Closure

### D.1 Audit Clarification on `"3,115"`

Checking the entire workspace (`analysis/`, `data/testnetbtc/`, `data/downloads/applelamps-puzle/`), the literal number `3,115` does **not** appear as a valid-padding audit count in our local files:
- Local `analysis/tested.md` L173 logged `1,038` valid-padding passes (`509` on `p32_trailing` + `529` on `salph_inner`) across `32,306` early candidates × 4 derivations (`129,224` trials per blob, checking `pad == 16` for 64-byte binary).
- AppleLamps `openssl_cipher_catalogue_audit.json` (`v67`) logged **`3,240` decryption trials** across `27` OpenSSL ciphers × `20` raw passwords × `{EVP-MD5, EVP-SHA256}` × `{chain1, chain2, cosmic}` with **`8` valid-padding hits** (`4` AES-256-CBC, `1` BF-ECB, `1` CAST5-CBC, `1` DES-CBC, `1` RC2-ECB) and `0` legible/prize matches.
- `B PR #15` logged `1,235` valid-padding hits in `300,000` trials.

### D.2 Updated Coverage Matrix

| Candidate Family | `AES-256-CBC` (`EVP-MD5/SHA256`) | `AES-128/192` + `ECB/CFB/OFB/CTR` + `BF/CAST5/DES/3DES/RC2/RC4` | `Camellia-256/128`, `SEED`, `IDEA` (`EVP-MD5/SHA256`) | `PBKDF2-HMAC-SHA256 (10k)` (`AES-256/128`, `Camellia-256`) | Binary Validator (`pad==16`, `secp256k1` prize/half slices) |
|---|---|---|---|---|---|
| **Core 20 raw tokens** (`v67`, AppleLamps) | **Tested (`0` new hits)** | **Tested (`0` hits; `27` PyCryptodome specs)** | Covered in **Round 70 D1** | Covered in **Round 70 D1** | **Covered** (`v67` + **Round 70 D1**) |
| **Core 30 tokens** (`raw` + `sha256hex` + `sha256raw`) | **Tested (`0` hits)** | **Round 70 D1** (`sha256hex`/`sha256raw` on `AES-128/192`, `BF`, `3DES`) | **Round 70 D1 (`2,160` trials)** | **Round 70 D1 (`810` trials)** | **Round 70 D1 (`0` hits)** |
| **Early 22 local files (`32,306` uniq)** | **Tested (`tested.md` L173)** | **Untested on bulk non-core** | Untested on bulk | Untested on bulk | **Tested (`0` 64B `pad==16`, `tested.md` L173)** |
| **Post-Round-10 local files (`25,539` disjoint uniq)** | **Tested for text in R11–64** | **Untested on bulk non-core** | Untested on bulk | Untested on bulk | **CLOSED in Round 70 D2 (`204,312` trials, `0` hits)** |
| **Issue #106 (`~56k` cands)** | **Tested** (`md5/sha1/sha256` + `pbkdf2-10k`) | **Tested** (`CBC/CFB/OFB/CTR`, AES) | Untested (per `v67`) | **Tested** (AES) | Printable/format-biased (no pubkey log) |

### D.3 Execution Results of [round70_gap_check.py](../tools/round70_gap_check.py)

All four self-tests (`phase32` KAT, planted 64-byte `Camellia-256-CBC` binary `pad==16`, planted 64-byte `PBKDF2-10k` binary `pad==16`, `secp256k1` `k=1`) **PASSED** prior to production execution.

1. **Gap D1 (`30` core strings × `{raw, sha256hex, sha256raw}` = `90` preimages across `p32_trailing`, `salph_inner`, `cosmic`):**
   - `Camellia-256-CBC`, `Camellia-128-CBC`, `SEED-CBC`, `IDEA-CBC` × `{EVP-SHA256, EVP-MD5}`: `2,160` trials
   - `PBKDF2-HMAC-SHA256 (10,000 iters)` × `{AES-256-CBC, AES-128-CBC, Camellia-256-CBC}`: `810` trials
   - `sha256hex` + `sha256raw` (`60` preimages) × `{AES-128-CBC, AES-192-CBC, BF-CBC, DES-EDE3-CBC}` × `{EVP-SHA256, EVP-MD5}`: `1,440` trials
   - **Total D1:** `4,410` trials, `9` ordinary valid-padding hits, **`0` legible/binary(`pad==16`)/magic/WIF/`secp256k1` hits**.
2. **Gap D2 (`25,539` disjoint candidates added after Dec 1 11:00 across `36` files, excluding the `24,483` early Dec 1 candidates) on `p32_trailing` & `salph_inner` under `AES-256-CBC` × `{raw, sha256hex}` × `{EVP-SHA256, EVP-MD5}`:**
   - **Total D2:** `204,312` trials, `790` ordinary valid-padding hits, **`0` `pad==16` / magic / WIF / `secp256k1` prize-or-better-half matches**.

---

## Track E — Creative Non-Ciphertext Models of `FAED` (Falsification Audit)

Setting aside `"FAED is a ciphertext"` and testing whether `FAED` (written in minutes with standard code by a self-described non-CS creator, `CG #67741`) could be any of the five non-ciphertext functional roles:

| Competing `FAED` Model | Concrete Operational Test | Quantitative Result | Falsification Status |
|---|---|---|---|
| **1. Selection Mechanism** (chooses letters/positions from the Architect speech or poster) | `(a)` Round 10 zero-class `10`-prime-block tiling (`11,23,...,97` = `570`) & `FAED` additive residual / 9-class MITM (`tested.md` L208).<br>`(b)` Round 70 `rbits` (`570b` row-bits) masking `Speech[0:570]`, `Speech[479:1049]`, `Speech[-570:]`.<br>`(c)` Round 70 `FAED` digit step-walk (`pos = (pos + d) % 1539`, `d ∈ 1..9` & `0..8`). | `(a)` `9/9` classes impossible by MITM; residual `IC` = chance.<br>`(b)` Selections contain `<=1` accidental keyword (`source`/`prime`), zero coherent text.<br>`(c)` Walks have `IC = 0.0652 / 0.0669`, `0` keywords. | **Falsified** for direct letter selection, masking, and modular stepping. |
| **2. Control Stream** (even `{D,B,C,E}` bit-planes control the odd channel or another artifact) | Track A conditional mutual information & independence tests (`n = 228`, `c0≠4, c1≠4`) + runs tests + Round 45 transposition & coupling audits. | `MI = 0.16372 b` (`p = 0.4327`); $\chi^2 = 0.008$ (`p = 0.93`); `runs z ∈ [-1.36, +0.51]`. | **Falsified** (except the internal `FAED` half-shift `z = +3.016`). |
| **3. Structured 2D Bitmap / RLE / Data Representation** (grid or run-length stream) | `(a)` `rbits` (`570b`/`285b`) neighbor agreement on all factor grids (`19×30`, `30×19`, `15×38`, `38×15`, `10×57`, `57×10`, `6×95`, `15×19`, `19×15`).<br>`(b)` Raw `FAED` vertical neighbor agreement on all 8 factor grids.<br>`(c)` Issue #14 `35×35` `b/c` vertical neighbor agreement.<br>`(d)` `FAED` RLE (`3,079` alternating bits) byte ASCII printability. | `(a)` `z ∈ [-1.09, +1.48]`<br>`(b)` `z ∈ [-2.09, +1.04]`<br>`(c)` `562/1190` vs `561.1` (`z = +0.05`)<br>`(d)` max printable `0.1797` (worse than random ~`0.37`). | **Falsified** as a 2D bitmap or binary RLE image/stream. |
| **4. Instructions for Processing Another Artifact** | `tested.md` L180/204/213/625: `k=3` `35×35` sums, `13×13` overlay ops, `FAED` as Bifid/checkerboard/zone-stripped EBCDIC text. | `0` intelligible words/tokens; DP English/Dutch segmentation below shuffled controls (`4/570` vs `87`). | **Falsified** across every linguistic & matrix-coordinate rendering tested. |
| **5. Verification / Binding / Commitment Object (or Container)** | Look at what *actually* passes statistical controls without tuning: `(i)` `len(FAED) = 570` = sum of yellow+FE poster primes (`ROUND-10`); `(ii)` `Issue #14` minimal `{2,3}` sum `1225 = 35²` alongside DBBI `169 = 13²` (`P < 0.3%`); `(iii)` `FAED[0:4]='faed'` & `FAED[285:289]='aied'` deliberately engineered to yield `BTCSEED` at offset `0` (`ROUND-46`, `P ≈ 3.8e-4`); `(iv)` `FAED` is **not** stationary (`H1→H2` row-1 shift `z = +3.016`; `p47` `d/h`-free zone `p = 0.0005`). | Real structural non-randomness exists in **gross counts, lengths, and prefix**, while every local bitwise/2D/linguistic extraction returns null. | **Surviving Model (Partial):** `FAED` is clearly **engineered** (not random noise — `faed`/`aied` + `z=+3.016` + `35²` prove deliberate construction), yet its actual deterministic generator / consumer (a simple script Jrk could write in minutes) remains unidentified. |

### Honest Bottom Line

Round 70 closes two high-profile speculative threads (**`DBCE` 2-bit control channel** and **single `Z` delimiter**), retires **`"ASCII 127"`** cleanly on primary creator evidence (`PT #32627/#32644`), and seals the **OpenSSL cipher/KDF & 25,539-candidate binary-validator gaps** (`0` hits in `208,722` new decryptions). What survives rigorous falsification is sharp and narrow: `FAED` (`z=+3.016` half-gradient, `p47` `d/h`-free zone, `BTCSEED` engineered prefix, `1225 = 35²`) and `DBBI` (`83`-cell poster-signed `payload60`) are **genuinely constructed objects**, whereas none of the `DBCE` control-channel, single-`Z`, RLE, 2D-grid, or simple speech-selection readings reproduces a real message.
