# The opening URL points back to spiral position 163

**Result.** A signed prime sum computed from the opening URL locates the off-white tile. The same sum returns to the tile four markers later. A second calculation using the two SalPhaseIon letter fields chooses one of the two known DBBI parses and recovers the last two poster colors under a stated length assumption. Neither calculation has produced a new plaintext.

## Finding the off-white tile from the URL

Use the 24 bytes of `gsmg.io/theseedisplanted`. Give the first byte prime 2, the second prime 3, and so on. Add the prime for an odd byte (the poster paints its last bit blue) and subtract it for an even byte (yellow). After the first 20 bytes, the blue subtotal is 401 and the yellow subtotal is 238. The balance is **163**.

Byte 21 is the `n` in `planted`. It occupies spiral positions 160 through 167, counting from zero. The predicted position 163 is an ordinary zero bit in that byte. Reading the image at that position gives RGB (254, 254, 254), the sole off-white tile, at row 7, column 4. Checking after *every* completed byte finds this one case in which the sum points to an unmarked zero bit of the upcoming byte or the four central padding cells. The test starts after the first byte to exclude the empty prefix.

Now give that extra marker its own prime and count it as blue, as in the 83-cell DBBI parse. The next four steps are **+73, −79, −83, +89**. The balances are **163 → 236 → 157 → 74 → 163**. This is the only repeated balance in the 25-marker walk. As a lookup rule, the walk sometimes leaves the 196-cell poster. Interpreting every balance as a board position therefore needs an additional rule.

I checked the frequency of this pattern with the domain fixed and the 16 letters of `theseedisplanted` permuted. The calculation counts all 12,870 possible blue/yellow orders for the path and accounts for the actual ASCII bits of the letters that can occupy each position.

| A shuffled path produces at least one such event | Exact share, rounded |
|---|---:|
| The sum points to an eligible white bit | 59.6471% |
| That bit also lies on the markers’ odd-position lattice | 7.2016% |
| Both conditions hold and inserting a blue marker there returns the walk to that balance later | 0.3390% |

These rates describe this particular rule. I found it while examining the known tile, and the control scrambles the English words. The rates cannot establish the probability that the creator intended it.

## Using BTCSEED to complete the DBBI markers

The first page field, DBBI, has 91 letters and two complete prime-marker parses. Each yields 23 color signs. The other field, FAED, has 570 letters. Full-period Bifid with the DBBI-keyed square gives the archived 570-letter output beginning `BTCSEED`. Treating those seven letters as a header leaves **563**. [Bifid reproduction and discovery history](../data/testnetbtc/walkthrough/10_frontier_dbbi_faed_btcseed.md)

Suppose 563 is the sum of the **blue** primes on the completed 25-marker poster. Leave the last two colors out of the arithmetic and try all four endings. Their weights are 89 and 97.

| DBBI parse | Blue subtotal from its 23 signs | Blue, blue | Blue, yellow | Yellow, blue | Yellow, yellow |
|---|---:|---:|---:|---:|---:|
| 83 cells | 474 | 660 | **563** | 571 | 474 |
| 84 cells | 557 | 743 | 646 | 654 | 557 |

Only the 83-cell reading fits. Its inferred ending, **blue then yellow**, matches the image at spiral positions 183 and 191. The poster was already known. This is a reconstruction from the two fields under the 563 assumption. The 84-cell model uses a different, per-URL-byte schedule and remains viable outside that assumption.

The two mask lengths give a further check. Yellow plus off-white weighs 570. Blue plus off-white weighs 563. Together they cover all 1,060 units and count the off-white tile twice. Its required weight is therefore **570 + 563 − 1,060 = 73**, the 21st prime. Among the ordinary white sites, ranks alone allow positions 160 and 163. Only 163 lies on the marker lattice. These arithmetic checks share inputs and should not be counted as independent evidence of design.

## Putting the readings to work

- **Shared plaintext.** If the full Bifid output fills yellow plus off-white blocks and its headerless body fills blue plus off-white blocks of a *single* text, both predict the 73 letters of the shared tile. Their respective slices of the full output are `[238:311]` and `[408:481]`. Only 11 of 73 positions agree, and the letter counts differ. Even an arbitrary reordering of one slice cannot make the two equal.
- **The return to 163.** The positive and negative primes in that loop each sum to 162. I took the two 162-letter strings both from the Architect speech and from the two Bifid readings. In the Bifid reading these are `[408:570]` and `[311:473]`. I tested the sides, both concatenation orders, interleaving, XOR, alphabet differences, adjacent digests, and XOR of the digests.
- **Self-keying.** I treated `BTCSEED`, DBBI, and the two DBBI remainders as autokey primers. Across the two masks, two alphabets, and plaintext or ciphertext feedback, none of 32 decoded strings reproduced the aligned speech. Both cases of the resulting strings also went through the envelope test.
- **Other inputs.** I rebuilt Gemini’s 40 inputs, reinserted FAED or its Bifid reading among the speech blocks, tried per-block hashes, used the DBBI remainder as ten groups of six selectors, and used the matrix sums as indices into the speech. The spaced community transcription reproduces every one of the 1,539 authenticated letters when its spaces and punctuation are removed. I also combined matrix lists and candidate pre-choice phrases in page order, including versions with separately hashed components.

I tested 2,504 distinct inputs against the three archived envelopes. For each I tried literal bytes, one SHA-256 as raw bytes or lowercase hex, and both forms of the second hash for each first-hash representation. The KDF used SHA-256 and historical MD5. The known phase 3.2 passphrase recovered the archived plaintext byte for byte. Binary fixtures also recovered under both double-hash conventions.

| Test | Decryptions | Valid padding | Recognizable outputs |
|---|---:|---:|---:|
| Direct, across the Phase 3.2 trailer, SalPhaseIon and Cosmic Duality | 105,168 | 431 | 0 |
| Phase 3.2 trailer → SalPhaseIon, or SalPhaseIon → Cosmic Duality | 3,976 | 12 | 0 |

Every padding-valid first answer on either linked route was passed on, including opaque binary. The final screen checked ASCII, code-page transformations, bit reversal and embedded format markers. An arbitrary binary final answer can evade this screen. No observed output verifies a new stage.

## Two details from the pasted analysis

The code displayed in the attachment runs literal passwords and one SHA-256 hex pass. The other attachment describes a larger double-hash run. This replay covers the two common ways of feeding the first digest into the second and does not rely on that larger run. The pasted speech, grid and three decoded envelopes agree with the local originals, including Cosmic Duality after the pasted string replacement.

The embedded word `enter` occurs after 64 base64 characters. OpenSSL 3.6.2 decoded the full 96-byte envelope from a single 128-character line with one final newline. Splitting it at 64 produced the same bytes. With no newline at all, the local default decoder emitted zero bytes. Thus the exact midpoint is compatible with ordinary encoder wrapping and remains available as a puzzle clue. [OpenSSL base64 BIO documentation](https://docs.openssl.org/3.6/man3/BIO_f_base64/#description)

From the Once workspace, run `.venv/bin/python puzzles/gsmg/tools/prime_balance.py` to reproduce the arithmetic, permutation control, and envelope counts. [Replay script](../tools/prime_balance.py)
