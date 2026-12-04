# ROUND-44 — Joint synthesis: representation & invariance audit (2026-12-02)

Written BEFORE running tools/round44_invariance.py. Objective: separate creator-specific
information from construction-preserved information. Historical Bifid config frozen. No
passwords, no key derivation, no decryption of unresolved containers, no new payload
transformations. The alternative square is a matched counterfactual, not a candidate.

Independence rule: all claims re-derived from pinned dbbi.txt / faed.txt / bifid_full.txt
(sha256 re-verified) with a FRESH reference decoder written from the walkthrough's prose
description, not from ROUND-42/43 code. Both Claude ROUND-43 and Codex claims are challenged.

## Registered checks

- V1 (certification): fresh reference decoder reproduces pinned bifid_full.txt; exhaustive
  9! scan for out[:7]=="BTCSEED" — is the set EXACTLY the 8 squares Nik posted 2025-06-16
  (transcript L123519-123527)? Cross-check ROUND-42's list.
- V2 (equivalence structure): derive the cell-permutation group connecting the 8; test
  closure; identify generators; for each alternative square compute vs historical output:
  even-stream equality, odd-stream difference map (is it a global letter bijection?), I/O
  position preservation, I/O counts. Codex claim under test: ECGAHBDIF agrees except a
  global {H<->K, L<->M, Q<->R, V<->W} relabeling; 13 I + 16 O positions identical; and this
  pair is UNIQUE among the 8.
- V3 (ROUND-43 challenge): re-verify the digraph-pair decomposition against the fresh
  decoder on the REAL MID and random squares (not synthetic only); re-examine the ROUND-43
  multiplicity claim: is 8 exactly the orbit size of the header-preserving symmetry group?
- V4 (grammar-null battery, 1,000,000 trials): fix the certified 83-cell prime-slot parse
  skeleton (b/be markers at prime cells), shuffle only the 60 ordinary letters. Per trial:
  (a) fo-order spells BTCSEED on real FAED (fo in 8-set) — Codex reported 196/1e6;
  (b) fo-order == DBIFHCEGA exactly; (c) "be"-split interior fields: >=8 nonempty, all
  prime lengths — Codex reported 82,325/1e6; (d) b at string positions 2,3,5,7 (1-based);
  (e) 9-letter coverage window <= real HEAD's. Bonferroni over 5 properties: p* = 0.01.
- V5 (fo information accounting): preserved <= log2(9!) = 18.47 b (uniform-symmetry
  argument); empirical -log2 P under grammar null for (a),(b); discarded = multinomial
  entropy of the 60 ordinary letters; the 9 first-occurrence positions of real HEAD
  (how many of 91 letters the certified relation actually consumes).
- V6 (numerology fragility): the walkthrough's 256/23-symbol/16-O counts recomputed under
  all 8 header-equivalent squares — are they representation-stable?

Deliverable: one consolidated evidence table (inevitable / header-equivalent-shared /
historical-representation-specific / statistically unestablished), explicit disagreements
and overstatement corrections for: walkthrough "not realistic by accident", ROUND-9
"BTCSEED DOWNGRADED 4/40320", ROUND-43 "nearly forces BTC-compound" and its planted-header
multiplicity framing, and any Codex claim that fails reproduction.
