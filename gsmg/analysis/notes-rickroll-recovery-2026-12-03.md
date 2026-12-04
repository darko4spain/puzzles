# ROUND-48 — April 1, 2019 Rickroll puzzle: FULL RECOVERY (2026-12-03)

Acquisition task, no new GSMG cryptographic experiments. The ROUND-13 "information-bound pending
archive.org" verdict is now RESOLVED: the original puzzle is recovered verbatim and solved
end-to-end from the AppleLamps community-group Telegram export.

## Sources (pinned)

- `data/downloads/applelamps-telegram-2026-12-03/CommunityGroup_2026-09-10_result.json`
  (21,084,048 bytes; "GSMG - Community & support group", public_supergroup, 52,913 messages,
  2018-04-17 → 2026-09-10) from
  https://raw.githubusercontent.com/AppleLamps/GSMG-CLEAN/main/telegram/CommunityGroup_2026-09-10_result.json
- `data/downloads/applelamps-telegram-2026-12-03/creator_attachments_2019.txt` — repo's
  `newest-puzzle-9.15.26-creator-attachments/telegram_by_year/2019.txt` = text render of the
  SOLVERS-group export ("GSMG Puzzle Solvers", 1,561 msgs, starts 2019-04-20). Independent
  corroboration: msg 325 (2019-04-23, Jrk Bgrt): "Ewout managed to crack the april 1st puzzle.
  He was the first to solve it."; msg 328 (Ewout): "hahah got rick rolled".
- Extracted artifacts (verbatim creator material):
  `extracted/rickroll_announce.txt`, `extracted/rickroll_blob1.txt` (4096 bits),
  `extracted/rickroll_blob2.txt` (1272 bits).
- MEDIA_REVIEW.md: does NOT exist in AppleLamps/GSMG-CLEAN (404; absent from 1,502-file tree).
- pastebin.com/E3eGWaVP (solver Bavo's writeup): page 404; Wayback CDX (back online 2026-12-03)
  returns ZERO snapshots → the writeup is definitively unarchived. Not needed: creator's own
  in-channel explanation (msgs 26083/26108/26113) + our independent decode replace it.

## The original puzzle (creator material, verbatim locations)

Posted by **Jrk Bgrt** in the community group, 2019-03-31 20:55 UTC:

- msg 25986: "Here is the GSMG Puzzle! First to crack the code and retrieve a private key may
  keep the hidden bitcoins. Good luck to you all!"
- msg 25987: binary blob 1, 4096 bits (text message, no media).
- msg 25988: binary blob 2, 1272 bits (text message, no media).

Timeline (community group): 26063 (Apr 1 07:38) Jrk "nobody solved it so far"; 26065 (07:59)
first external hint lmgtfy "How did caesar send his messages?"; 26067 "Next hint in 6 hours";
**26072 (08:30) Ewout posts https://www.youtube.com/watch?v=dQw4w9WgXcQ as reply to 26067 —
the solve**; 26074 Jrk "NICE 👍👍👍"; 26102 (09:27) Bavo posts the (now lost) pastebin
E3eGWaVP writeup; 26141 Jrk "@EwoutM was the quickest"; 26143 Jrk: "Next time we'll anounce it
earlier and put an actualy private key in there." (no real key existed — April Fools).

## Full independent decode (reproduced with our own code, tools/rickroll_decode*.py)

1. **Blob 1** → 8-bit ASCII → the string is REVERSED. Reversed it reads, in order:
   (a) 376 bits of embedded second-layer binary (see step 4);
   (b) Caesar(+3) segment `hjdwvwahqhkwrwghhfrusrwwqlkwfhuurfhkwhyrphu` — shift back 3 and
       reverse → **`removethecorrecthinttoproceedtothenextstage`**;
   (c) plain text `|HOW_DID_CAESAR_SEND_HIS_MESSAGES?AND_WHAT_IF_13_IS_DEFAULT_AND_THE_NUMBER_C_IS_THE_2ND_HINT?`
   (In-band hint: ROT is 13 by default, "number c" → 3.)
2. **Blob 2** → 8-bit ASCII → 152 binary chars + suffix `hvuhyhu`; Caesar(-3) of the suffix =
   `esrever` = "reverse" reversed — the instruction for the binary before it. (Creator: "'esrever'
   in the bottom. Use that hint on the 2nd binary code." — msg 26083.)
3. Blob 2's 152 bits REVERSED → ASCII `BASE64aHR0cHM6Ly93d`.
4. Blob 1's embedded 376-bit layer (forward) → ASCII `3cueW91dHViZS5jb20vd2F0Y2g/dj1kUXc0dzlXZ1hjUQ==`.
5. Concatenate 3+4 → `BASE64` + `aHR0cHM6Ly93d3cueW91dHViZS5jb20vd2F0Y2g/dj1kUXc0dzlXZ1hjUQ==`
   → base64 decode → **`https://www.youtube.com/watch?v=dQw4w9WgXcQ`** (Rick Astley). QED.

Creator's own description of the intended path (msg 26108): caesar-rotate to unlock
"removethecorrecthinttoproceedtothenextstage" → 'esrever' at the bottom → reverse → apply to the
2nd binary part. Ewout skipped one hint (msg 26090). Our decode reproduces both the intended
chain and the final payload exactly; solver recollections (solvers group, Apr 23) are consistent.

## Creator conventions established (the Rosetta payoff — one year before SalPhaseIon)

1. **Layered encodings with the decoding label in-band**: the literal tag `BASE64` prefixes the
   payload; the operation word (`esrever`) is placed "in the bottom" of the data, itself encoded.
2. **Caesar convention stated by the author**: "13 is default. number c -> 3. rotate with 3 means
   re-rotating with 23 (alphabet has 26 chars)." — letters-as-rotation-amounts.
3. **Reversal** as a first-class operation, signalled by a reversed instruction word.
4. **Payload split across two objects, out of order**: the final string's HEAD lives in blob 2
   (reversed) and its TAIL inside blob 1; the solver must join pieces across messages.
5. **"Remove the correct hint to proceed"**: hint-segments are embedded in the data and must be
   removed/stripped to expose the payload — removal semantics, resonant with C-25 "zeroed out".
6. **Final payload = a URL, base64-encoded.** No key material despite "retrieve a private key"
   framing (April Fools); creator explicitly promised a real key "next time".
7. Hints delivered as questions INSIDE the ciphertext; external hints time-released (6-hour cadence).

Matches Naddiseo's issue-#122 instinct that the SalPhaseIon 96-byte blob "follows the pattern that
jrk did in his rickroll puzzle (embedding hints)". The conventions most transferable to the
frontier: in-band operation labels, hint-removal before decode, cross-object payload splits, and
letter→number Caesar amounts.

## Status

- Original puzzle: RECOVERED verbatim (creator material, both blobs, announcement, all hints).
- Solution: RECONSTRUCTED independently and verified against the creator's own explanation;
  distinction creator-material vs solver-recollection maintained throughout.
- Pastebin writeup: permanently lost (no Wayback snapshot), but fully superseded.
