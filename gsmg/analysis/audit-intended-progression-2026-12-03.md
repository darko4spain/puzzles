# ROUND-50 — Intended progression vs the public route: did the community bypass something?
2026-12-03. Reading-only (one ledger lookup, zero decryptions/sweeps). Sources: full
"GSMG Puzzle Solvers" transcript (58,476 msgs → 2026-08-05, AppleLamps repo), sowut
creator corpus (510 msgs → 2026-09-01), 04_CREATOR_CLUES register, testnetbtc
walkthrough 03/07/12, our ROUND-14/16/26/36 results. Ids: bare numbers = transcript/
sowut message ids (they coincide for creator messages).

**Question: is the public solution complete up to SalPhaseIon, or merely sufficient
to reach it?** Verdict at §8: *merely sufficient* is the better-supported reading —
the route is real and creator-endorsed, but it is the creator-confirmed **second**
route, it consumes none of Phase 3.2's contents, and no creator statement ever
declared the bypassed material redundant. Strong counter-evidence exists and is
listed in §8.

---

## 1. The intended Phase 3.2 progression, from pre-SalPhaseIon material only

Phase 3.2's plaintext (2,422 B, proven byte-lossless in ROUND-16) contains exactly:
an English intro ending "One for one, four for one."; the 1,539-letter Architect
speech; the 149-digit VIC record (decoding to the Half/Better-Half funds message);
a riddle; and **2×64 base64 chars = p32_trailing, a 96-byte OpenSSL envelope**. In
every earlier phase, the decrypted plaintext itself carries the next stage's
material (phase 2 plaintext → riddles for phase 3; phase 3 plaintext → riddles +
the 3.2 envelope). By that in-band grammar, 3.2's sole forward edge is p32_trailing.

The 2019 record shows the designed continuation was *not* purely in-band:

- 1484 (2019-09-25, solver): "Where did @SoWut say that we need to find a missing
  piece somewhere not referenced in the puzzle text" — the claim predates the
  message; the creator had already said it somewhere.
- **1485 (2019-09-25, Ewout): "Last cipher, need some more code/puzzle"** — the
  crew was at a last cipher and material-starved.
- **1487 (2019-09-26, Jrk Bgrt): "There may indeed a piece be found outside the
  main puzzle."** — creator confirmation, direct reply context.
- 1488 (solver): is it "referenced somewhere in all the texts leading up to and
  including 3.2 or is it a whole new part requiring luck to find?" → 1489
  (UNATTRIBUTED sender): "it's referenced in the matrix"; 1491: "Think of matrix as
  in the Greek meaning of the word" (matrix = womb/origin → the first piece). Not
  creator-attributable; sender dropped in export.
- **881 (2019-05-18, Jrk): "In case the private key hasn't been found in 2019 we'll
  release a tiny hint at the start of 2020, that will be the final hint. Can the
  private key be retrieved without that hint? Yes."** — the 2020 hint (Roses,
  2020-01-14) is by declaration NOT a dependency.
- 7165 (2021-04-07, RB, research summary): the Decentraland parcel's ETH address
  was set up **May 2019**, last changed **July 2019**, publicly opened 2020 — the
  out-of-band piece is launch-era design, not a post-hoc rescue.

Reconstruction: the designed route from 3.2's wall runs through the out-of-band
Decentraland audio (HASHTHETEXT) applied to the first puzzle piece's text, i.e.
the route the crew actually took. **But** the designed route must have an in-band
reference (else 881's "Yes" is false), and that reference has never been publicly
identified. Candidates, all unconfirmed: the phase-2 plaintext's `# X 2 S H 4 Y 0
Q B 15 #` block (Saber, 4853 2020-10-20, read it as Decentraland coordinates; a
second-hand creator relay says "#...# wasn't used"); the unattributed "referenced
in the matrix" (1489). **This is a real gap in the public reconstruction: nobody
has shown how the audio was findable without the 2020-02-20 screenshot.**

## 2. Exact chronology of the discoveries

| Date | Event | Evidence |
|---|---|---|
| 2019-04-20 | launch; poster cracked same day | 74–77 |
| 2019-05-17/18 | givetit typo acknowledged; "final hint" promised for 2020 and declared non-required | 867, 871, 881 |
| May–Jul 2019 | Decentraland parcel deployed (ETH setup May, last change Jul) | 7165 (RB) |
| by 2019-09-25 | crew at 3.2's "last cipher", needs more material | 1485 (Ewout), 1488 names "3.2" |
| 2019-09-26 | creator: "a piece … outside the main puzzle" | **1487** |
| 2020-01-14 | Roses hint: "Go back to the first puzzle piece…" | 1710 |
| 2020-02-20/22 | Decentraland screenshot; "Only -41,-17 matters" | 1743, 1837 |
| 2020-03-23 | trailing envelope recognized: "the encrypted text at the end of 3.2 is the pk, but not 100% sure" / "That 2 strings of base64 text at the end?" / "JrkBgrt confirm this. its a pk." (alleged PM, unverifiable) | 2780 (nieods), 2781 (Froz), 2786 |
| 2020-03-24 | community records the audio ("whitenoise", audacity); creator asked to confirm PK-in-last-cipher: "Answering that would be too much of a hint." … "There must at least be something hidden in there." (**referent ambiguous**: the 3.2 question at 2911, or the phase-0 rabbit chat at 2913–2917 in between) | 2799, 2910, 2911, 2918 |
| 2020-03-24 | on-chain commitment set incl. the "Good job, Neo!" pair — preimages are the poster URL's raw bytes and its bit-reversed bytes (ROUND-25): the creator was binding **poster re-consumption** on-chain that same week | opreturn inventory; floflo CSV |
| 2020-04-06 | EBCDIC/IBM-1141 reading public | 3301 |
| 2020-04-08 | creator: "one team managed to find something... something others haven't yet found (unless they didn't tell us)" — in direct reply to an audio-hint question; also "1 crew even managed to pass it while the typo was unknown" | **3338**, 3386 |
| 2020-05-11 | halving spend exposes prize pubkey; "who knows what you'll find after opening the 2nd door. The price is in half" | 3902, 3923 |
| 2020-05-19 | "Any ideas about HASHTHETEXT and the 7 passwords?" — HASHTHETEXT public, and **"7 passwords" (speech content) circulating 8 months before any speech passage appears publicly** | 4022 |
| 2020-06-07 | VrsN names SalPhaseIon in Discord (earliest held reference to the destination) | held screenshot; Discord sweep 2026-12-01 |
| 2020-08-02 | creator: "Really nobody managed to find the extra door..." | 4590 |
| 2020-08-12 | **creator: "There's 1 club that passed but they are stuck in the next phase." → Froz: "Is it the next stage of the second route?" → creator: "Correct"** | **4694–4696** |
| 2020-10-20/26 | Saber engages the audio decode; VIC sentence leaks (crew had kept it private) | 4853; ROUND-26 |
| 2020-12-19 | Saber: "check what you found against these two address instead of attacking server" — one is the Neo bit-reversed-URL commitment | 5241 |
| 2021-01-28 | speech 23/16/7 sentence first quoted in Telegram | 5747 |
| 2021-02-16 | "SalPhaseIon" name reaches Telegram from Discord: "someone mentioned 'SalPhaseIon' once and the new mystery was born" | 5801 |
| 2021-03-01/05 | 479-region speech passage quoted; "prime part" slip; Beaufort named | 6100, 5966, 6215 |
| 2021-03-14 | creator adopts the phase by name: "When people progress in salphation it might be cracked pretty soon. Breaking salphation, should be giving the feeling of the phase's name. Won't be easy… probably before next halving." | **6497** |
| 2021-05-06/07 | public recipe: "Hashing the text?" → nieods "yes" → "Sha256" / "and then gsmg/the hash" / "SHA-256(GSMGIO5BTC…)" (deleted-account senders); next day nieods: "**We** did say to hash the text.." | 7610–7616, 7620 |
| 2022-05-27 | full SalPhaseIon URL first posted in Telegram | 8152 |

Ordering of the four asked-about objects: **the unopened envelope was recognized
first** (2020-03-23), HASHTHETEXT decoded ~2020-04/05, SalPhaseIon reached by the
crew between 2020-04-08 ("found something") and 2020-06-07 (VrsN), and the public
only completed the same route 2021-05-06.

## 3. Did the creator ever confirm the route made the envelope redundant?

**No such statement exists in either corpus.** What exists points the other way:

- **4695–4696 (2020-08-12): "Is it the next stage of the second route?" — "Correct."**
  The creator classified the club's SalPhaseIon progression as the *second* route.
  (Caveat: "second route" is the solver's phrase; the creator's one-word assent is
  the weakest form of confirmation, and he jokes freely elsewhere.)
- **8354 (2023-01-12): "Focussing on the theory of everything is also still a valid
  path to reaching the private key."** — "also still a valid path" presupposes at
  least two live paths *four years in*.
- 7830–7834 (2021-08-10/11): assents that an "encrypted private key stored online"
  exists, "The one to be found by solving the puzzle yes", "the solver will find a
  way to 'decrypt' it" — an unopened creator container matters; which one is unnamed.
- 23151 (2024-03-26): some hints are obsolete ("Technically yes but Nope") — never
  says which; the envelope is not a hint, so this cannot retire it.

The creator *did* legitimize the destination: 6497 names "salphation" (twice) and
ties progress in it to the whole solve. Legitimate destination ≠ complete route.

## 4. Evidence the envelope carries instruction / context / an intermediate

- **Grammar**: every prior decrypted plaintext carries the next stage's material;
  p32_trailing is 3.2's only such object, and it has "the strongest provenance of
  the four" open containers (inside creator-encrypted text, ROUND-14).
- **Contemporaneous belief with an alleged creator PM**: 2780/2786 (2020-03-23) —
  "the encrypted text at the end of 3.2 is the pk" … "JrkBgrt confirm this. its a
  pk." Unverifiable; reported as belief, not fact. The on-record creator reply the
  next day (2918, "There must at least be something hidden in there") is supportive
  only if it answers 2911 — the intervening rabbit chat makes the referent ambiguous.
- **Independent community articulation of this round's exact thesis**: RB, 17114
  (2023-12-02): the Decentraland hint "cannot be essential to solve the puzzle, but
  it was essential to reach Salphation … **i presume the original instruction is
  behind the unsolved 3.2.3 AES, but was considered too hard to solve, so the
  hint**…" — the shortcut-around-a-hard-lock reading, stated in-community.
- **Capacity**: 96 B envelope → 64–79 B plaintext: exactly a 64-hex key/password or
  a one-line instruction. (Our binary-output check: zero exact-64-byte outputs in
  129,224 trials over 32k candidates — so no *tested* password yields a key-shaped
  payload; the envelope remains unopened, not disproven.)
- **Against**: the only claimed "opening" (WIF of chain1[0:32]) yields 79 random
  bytes — padding-luck tier (ROUND-30); no creator statement names the object; it
  could be flavor or a decoy. Note: the entry digest 89727c59… as its password is
  already a logged negative (cands1 round-1 + self-hash battery), so the two routes
  do not trivially reunite there.

## 5. Fit with doors, obsolete hints, ToE, yinyang

- **Doors**: Roses (1710, 2020-01-14) says the *nest/poster* "may contain a whole
  lot more" doors; 3923 (2020-05-11) "2nd door… price is in half"; **4590
  (2020-08-02) "Really nobody managed to find the extra door…" — said while the
  club had been inside SalPhaseIon for ≥2 months**, so the extra door ≠ the
  SalPhaseIon entry (creator knew the club's position: 4694 ten days later);
  7914/8000 (Dec 2021): door still unfound, "prime numbers… definitely required to
  proceed", "we can't check that". The door thread is a *third* thing: not the main
  line, not the salph route — consistent with ROUND-14's reading (a poster-side
  operation, plausibly feeding the bypassed envelope, since the door must be
  verifiable offline per 16624 "internet… Nope" and unwatchable per #8000).
- **Obsolete hints** (23151): the natural obsolete candidates are the route-finders
  (Roses' "go back", the Decentraland pointer) — their function completed when the
  route went public. Tension: Roses' line "Yellow has a number and so does Blue"
  still has no confirmed consumer (walkthrough 07 §6), so Roses is probably *not*
  fully spent.
- **ToE** (8354): an explicitly creator-named alternative path, never
  operationalized by anyone — the architecture has parallel paths by the creator's
  own words.
- **Yinyang**: "It's the next phase" (39237, 2025-04-28), unreached — a milestone
  ahead on the *current* (second) route. Nothing ties yinyang to the envelope; if
  the envelope's content were required *at* yinyang, "solve same day once you hit
  it" would be false unless the envelope's key becomes obvious there. Unresolvable
  from the record.

## 6. The launch puzzle vs supplemental material

Original dependencies (all launch-era): poster → URL → form → phase 2 (causality +
7 parts) → phase 3 (3 riddles) → 3.2 (speech + VIC + trailing envelope), plus the
Decentraland parcel (deployed May–Jul 2019) as the designed out-of-band piece, and
the on-chain commitment layer (2020-03-24, incl. poster-byte preimages — early, but
created pre-hint-era as validation infrastructure).

Subsequently discovered shortcuts/aids, in order of introduction: givetit typo
correction (2019-05); Roses (2020-01, promised as optional, 881); Decentraland
pointer (2020-02); "Only -41,-17 matters" (1837); the public which-text recipe
(2021-05-06, community); the name "salphation" (2021-03-14, creator adoption);
everything 2021-12 onward (door/primes/zeroed-out, roadmap, ToE, yinyang timing) is
hint-stack, not structure. **The launch puzzle's own pointer to the out-of-band
piece is unidentified** — the single structural unknown in the pre-hint design
(§1). Under 881, it must exist.

## 7. What the earliest solvers had that the public record lacks

1. **Speech content early**: "the 7 passwords" discussed 2020-05-19 (4022), eight
   months before any speech passage is public (5747, 2021-01-28); Beaufort not
   named until 2021-03-05 (6215). Someone decoded (or was told) speech content far
   ahead of the public record.
2. **VIC sentence**: crew-private until the 2020-10-26 leak (ROUND-26).
3. **The entry itself**: crew-held from ≈Apr–Jun 2020 (3338; VrsN 2020-06-07);
   public 2021-05-06. nieods' "**We** did say to hash the text.." (7620) confirms
   the old guard held the recipe.
4. **An unspecified find**: 3338 "one team managed to find something... (unless
   they didn't tell us)" — never publicly identified beyond the entry inference.
5. **A PM channel**: 6497 — the creator learns progress through PMs; 2786 alleges
   a PM confirmation ("its a pk"). PM content is structurally absent from every
   archive.
6. **Partial salvation progress**: "Partly." (9629, 2023-08-06) — the register
   reads it as answering "Has anyone passed the salvation part?"; the sowut note
   reads it as "a solver's claim is partly right". Either way, *some* acknowledged
   progress exists with no public record of its content.
7. Pattern, noted without attribution: deleted-account senders deliver key public
   steps (the Decentraland decode relay 5335, the which-text recipe 7610–7616, the
   roadmap decode 8448). Unverifiable; could be departed solvers.

Items 1–3 are now public (the solution reproduces them). Items 4–6 are *not* in
the public solution and cannot be reconstructed from the archives.

## 8. Verdict — complete, or merely sufficient?

**Merely sufficient, with named caveats.** For: the creator himself classed the
community's position as "the next stage of the second route" (4696); the route
consumes nothing of Phase 3.2's plaintext (speech operative content, VIC, and the
trailing envelope are all unconsumed — the entry hash re-consumes the *poster*);
the envelope was recognized before the route and never retired; multi-path
language recurs across six years (1487, 4696, 8354); and the launch design's
in-band pointer to the out-of-band piece is still unidentified, so the public
reconstruction cannot even show the intended *finding* of the route it took.

Against (contradictory evidence, stated with equal weight): the route is
creator-built end-to-end (audio artifact + Roses pointer + his adopted name for
the destination), so "bypass" overstates — it is a sanctioned path, and 6497 shows
the creator treating salphation progress as progress toward the solve, full stop;
881 declares the hint non-required, implying the second route (or its trigger) is
in-band findable and thus part of the design rather than a workaround; "You have
all the info" (9607, 2023-08-06) and the yinyang same-day timing place the
endgame on the current line, not behind a skipped lock; "second route" wording was
the solver's, assented with one word by a creator who jokes; and 2918's referent
is ambiguous. Nothing proves the envelope gates anything.

Net: the public solution is a verified path to a creator-endorsed stage, but the
record supports — and never once contradicts — the possibility that the *first*
route's continuation (most plausibly through p32_trailing) was skipped and its
content (an instruction or intermediate) is what the SalPhaseIon frontier has been
missing. This converges with ROUND-49's assumption-minimal frontier: the unopened
creator envelopes are the only objects both routes leave standing.

**Reading-only leads produced (no experiments run):** (a) identify the launch-era
in-band reference to the Decentraland piece (source analysis of phase 2/3
plaintexts and page assets; X2SH's Decentraland-coordinate reading is the only
candidate on record and is unconfirmed); (b) the envelope-password families
already swept are logged in tested.md (incl. entry digest, 32k-candidate binary
check) — any future p32_trailing attempt must be disjoint from those.
