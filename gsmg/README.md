# GSMG.io 5 BTC puzzle

**At a glance**
- Escrow: `1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe` — **1.25654532 BTC** unspent (verified on-chain 2026-11-27 via mempool.space API; author withdrew halvings in 2020/2024).
- Secret: unknown password(s) → OpenSSL `enc -aes-256-cbc -a` blobs → eventually the prize WIF. VIC-decoded author text says the private keys "belong to half and better half" (possibly two keys).
- Status: **open, info-complete, author alive** ("jrk", active in Telegram group "GSMG Puzzle Solvers" through ≥2026-08; says puzzle is solvable; "the hardest part is done").
- Started 2019-04-13. Phases 1 → 3.2.2 publicly solved; three blobs unsolved.

**Solved chain (all reproduced/pinned here):** 14×14 grid spiral → `gsmg.io/theseedisplanted` → password `theflowerblossoms…surface` → phase 2 (`causality`, pass = sha256-hex) → phase 3 (7-part concat → sha256) → 3.1 riddles (`jacquefresco`+`giveitjustonesecond`+`heisenbergsuncertaintyprinciple`) → 3.2 (Architect speech via EBCDIC-1141 + Beaufort key `THEMATRIXHASYOU`; VIC checkerboard `FUBCDORA.LETHINGKYMVPS.JQZXW` digits 1,4).

**Unsolved targets** (pinned in `work/`):
1. `salphaseion-blob.txt` — 96-byte Salted__ blob inside SalPhaseIon (layout note: possibly 48-byte blob + separate line, see issue #122).
2. `cosmic-duality.txt` — 28-line Salted__ blob, same page.
3. `phase32-trailing-blob.txt` — two base64 lines at the end of the 3.2 plaintext. They decode to a 16-byte OpenSSL header and 80 ciphertext bytes. With standard padding the plaintext occupies 64–79 bytes. [Size and binary-output check](analysis/tested.md#reading-the-opening-poster-again-2026-12-01)

**The frontier:** two letter streams inside SalPhaseIon (a–i can represent 1–9):
- HEAD, 91 digits (`dbbibfbh…`), strongly non-uniform (b 27%, e 20%).
- MID, 570 letters (`faedggee…`). Full-period Bifid with the alphabet ordered by HEAD produces `BTCSEED`. The remaining 563 letters are unresolved. [Reproduction and discovery history](data/testnetbtc/walkthrough/10_frontier_dbbi_faed_btcseed.md)
Decoded fragments around them: `matrixsumlist`, `enter`, `lastwordsbeforearchichoice`, `thispassword`, `shabef`(=sha256), "our first hint is your last command", "shabef ans too".

**Author hints (dated, via Naddiseo fork README + issue #106):**
- 2021-12-25: primes required; some characters need to be "zeroed out"; "another door".
- 2023-01-09: "prime number is very important to get any further".
- 2023-02-23 (bit-reversed binary, decoded): "yellow blue primes matrix sumlist last words before archichoice yinyang / we wont give away thepassword its in front of your eyes but youre not seeing it / very last step is a true give away promised".
- 2023-08-06: "Once you hit a 'ying yang', you'll be able to solve it the same day."
- 2026-07-12: "My close friends have the best chance of solving it… NOTE: that is a hint."
- Color counts in puzzle.png: black 86 / white 86 (yinyang balance), blue 15, yellow 9.

**Oracle:** `tools/oracle.py --selftest work` → `SELFTEST OK (md=sha256)`. Convention certified on the phase-3.2 known-answer vector: OpenSSL Salted__, EVP_BytesToKey(**SHA-256**), AES-256-CBC, password usually = sha256-hexdigest of a phrase. (Historical MD5-only sweeps elsewhere are void; see issue #106.)

**Community ledgers (read before sweeping — Law 3):**
- Naddiseo fork (canonical): github.com/Naddiseo/gsmgio-5btc-puzzle
- floflo777/open-crypto-puzzles `1-big-prizes/gsmg-io-5btc-puzzle/analysis/tested.md`: ~400M documented negatives incl. Architect monologue/scene word sequences ≤20 words × 7 forms × 2 KDFs.
- Issue #106: 56k candidates × 4 KDFs × 4 modes × 4 blobs = 0.
- karim123e (#106): classical ciphers on MID all negative (Bifid, Playfair, Vigenère, VIC, rail fence, scytale, affine, columnar, XOR).

See `analysis/tested.md` for this directory's own negatives and `analysis/leads.md` for ranked next moves.
