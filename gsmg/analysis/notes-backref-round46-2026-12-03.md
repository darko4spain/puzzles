# ROUND-46 — BTCSEED as backward reference (2026-12-03)

Written BEFORE running tools/round46_backref.py. No passwords, no AES, no key material,
no token-chain descendants. Hypothesis under test: BTCSEED is a complete meaningful result
(a label/pointer identifying an already-encountered object), not a header over a payload.

## Pre-registered predictions of the pointer hypothesis

- B1 (lexical necessity): under the ROUND-43 channel constraints, natural seed references
  (SEED, THESEED, SEEDPLANTED, THESEEDISPLANTED, BITCOINSEED, GENESISSEED, SEEDBTC...) are
  NOT representable as output prefixes; BTCSEED is (near-)uniquely the representable way to
  write a seed reference. If many alternatives were representable, the BTC qualifier loses
  its "forced disambiguator" status.
- B2 (minimal interference): the header pins EXACTLY 8 input letters (0-3, 285-288) given
  BTCSEED + the free 8th output letter; verify the pinned values are faed/aied and that
  562/570 letters are unconstrained. Pointer hypothesis requires the construction to cost
  the designer almost nothing of the seed content.
- B3 (feasibility for a FIXED seed): compute exactly P(a random a-i stream admits at least
  one of 362,880 squares spelling BTCSEED) by square-side enumeration of admissible
  8-tuples. If this probability is substantial (order 10%), a designer holding a FIXED
  569-ish-letter seed could usually find a square and then compose DBBI with that
  first-occurrence order — i.e. the pointer story is mechanically workable WITHOUT
  modifying the seed. If it is tiny (~1e-4), the designer must have altered the seed's
  pinned letters, which weakens "FAED = untouched seed".
- B4 (seed-candidate inventory + unused functions): authenticated-artifact census of every
  object describable as "the original seed", its BTC qualification, and any explicitly
  indicated unused function (Roses hint colour numbers; URL bit-columns), citing certified
  ledger rounds only (9/10/14). Positional note: where the 8 pinned FAED letters fall in
  the ROUND-10 zero-class block partition (post-hoc, flagged as such).

Consistency check (no new compute): ROUND-41/45 found zero structure in the remainder and
coupling BELOW random — the pointer hypothesis PREDICTS exactly this (free filler), while
the payload hypothesis predicted structure that repeatedly failed to appear.
