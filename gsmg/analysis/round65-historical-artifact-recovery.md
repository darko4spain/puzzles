# Round 65 — Historical Artifact Recovery & Original April 2019 Puzzle Reconstruction

**Date:** 2026-12-07
**Methodology:** Historical, blockchain, archive, and textual forensics (Track A: Decentraland historical forensics; Track B: strict April 2019 closed-world reconstruction; Track C: zero speculative password/cipher sweeps).
**Epistemic Tagging Standard:** Every claim below is tagged strictly as **[VERIFIED FACT]**, **[STRONG DEDUCTION]**, **[HYPOTHESIS]**, or **[UNAVAILABLE EVIDENCE]**.

---

## Executive Summary

1. **Decentraland Historical Forensics (Track A — Closed with Exact Provenance Boundaries):**
   - **[VERIFIED FACT]** GSMG wallet `0x5D801b2B0B216790A49898b322246282547b546b` bought Decentraland **Estate `#955`** (parcels `(-41,-17)` and `(-41,-16)`) on **`2019-05-28T23:10:02Z`** (Ethereum block `7850892`) — **45 days after Bitcoin funding (`2019-04-13`)**, **39 days after the puzzle's public drop (`2019-04-19`)**, and **10 days after Jrk's `PT #881` (`2019-05-18`)**.
   - **[VERIFIED FACT]** On **`2019-05-29T14:14:44Z`** (block `7854984`), `0x5D80...` called `EstateRegistry.updateMetadata(955, '0,"gsmg.io magic puzzle piece","White Rabbits everywhere",""')` with an **empty 4th (`ipns`) field**. Zero `UpdateOperator`, `UpdateManager`, `AddLand`, `RemoveLand`, further `Update`, or `Transfer` events ever occurred on Estate `#955` or on either parcel thereafter.
   - **[VERIFIED FACT]** Resolved the `2019-06-07T20:07:04Z` (`1559938024000`) `updatedAt` anomaly on Decentraland's Atlas/Marketplace APIs: it was **not** a creator deployment, but an unrelated third-party wallet (`0x5d43656A...`) calling `ERC721Bid.cancelBid(EstateRegistry, 955)` in Ethereum block `7914053` (`tx 0x32144f47...`).
   - **[VERIFIED FACT]** Across 7 of 8 live DAO Catalyst nodes queried for all-time (`from=0&onlyCurrentlyPointed=false`) and strictly pre-Feb-20-2020 (`to=1582211536188`) history, **only one deployment exists**: `QmRK2YoLei9wrxLvHUKisywobxEvczTicXepPxKLKzN51v` at **`2020-02-20T15:12:16.189Z`** (Decentraland public launch day). Exactly **19 minutes and 42 seconds later** (`15:31:58Z`, `PT #1743`), Jrk posted `2020-02-20-decentraland.jpg` (`😎`) in Telegram. All 4 live Catalyst files match the local Feb 20, 2020 baseline **byte-for-byte**.
   - **[VERIFIED FACT]** npm registry timestamps prove `decentraland-ecs@6.4.4` (embedded inside `bin/game.js`) was published on **`2020-01-14T16:50:34.537Z`** (and `6.4.5` on `2020-02-26`), mathematically proving the surviving `game.js` was compiled between **Jan 14 and Feb 20, 2020** — not in 2019.
   - **[UNAVAILABLE EVIDENCE]** Legacy 2019 pre-Catalyst `content.decentraland.org` is offline (`NXDOMAIN`) and unarchived on Wayback. Thus, while no on-chain or Catalyst record of a 2019 scene exists, a transient off-chain 2019 pre-Catalyst upload cannot be ruled out with 100% certainty. No different MP3 was recovered; per Round 65 discipline, `puzzlepiece.mp3` was not re-analysed.

2. **Strict April 2019 Closed-World Reconstruction (Track B):**
   - **[VERIFIED FACT]** Wayback captures of `gsmg.io` (`2019-04-22` HTML, `2019-04-28` `app.js`, `2020-11-12` `theseedisplanted`, `2020-11-15` `follow_the_white_rabbit.png`) establish that:
     - `gsmg.io/puzzle` originally displayed `<h1>GSMG MEGANIGMA || 5 BTC</h1>` and the clean `350×350` grid `follow_the_white_rabbit.png` (`5` exact colors, including the single `#FEFEFE` tile at `(row=7, col=4)`) — **without** the `"GSMG.IO 5 BTC PUZZLE CHALLENGE 1GSMG1JC9..."` text that only appeared on the Telegram drop poster `puzzle.png` (`CG #28507`, `2019-04-19T17:36:30Z`).
     - Both `theseedisplanted` and `choiceisanillusion` were later migrated from Laravel CSRF-token pages (`2020-11-12`) to static HTML pages with added `<!-- ... Good luck little bunny hunter ;) -->` comments (by `2025-04-28`).
   - **[VERIFIED FACT]** Exact audit of mandated Telegram IDs corrects two lingering community/prior-round errors:
     - **`#10769` (`2023-08-22`)** is **not** a creator message; it was posted by solver `user5939972373` quoting Jrk's `#9599` (`2023-08-06`, edited `2024-02-11`) verbatim pre-edit, with solver speculation appended (`"ying yang is from the blob"`).
     - **`#39224` & `#39237` (`2025-04-28`)** do **not** verify that Yin Yang is inside Cosmic Duality: solver `#39233` (*"is yinyang found after decoding an AES ciphertext?"*) was **edited 4 months after** Jrk's `#39237` reply (`2025-08-26T20:32:45`), and `#39237` (*"It's the next phase..."*) never names Cosmic Duality or affirms AES.
     - **`#8566–#8569` (`2023-06-09/10`)**: Jrk's unedited `"Correct. - No. - Can't say anything about this."` confirms `p32_trailing` is genuinely unfinished and is **not** the hint for `SalPhaseIon` (noting `#8566` and `#8568` carry later Telegram edit dates `2025-09-22` and `2023-12-17`).
   - **[VERIFIED FACT]** Multi-source Architect speech diff separates online transcript variants (`although`, `also irrelevant`, `to sedulously avoid it`, `temporary` — correcting two false-positive edits in AppleLamps' `architect_substitution_audit.json`) from demonstrably intentional author modifications.
   - **[VERIFIED FACT]** Regarding `"hundred fourty"`, Jrk explicitly replied in **`PT #5960`** (`2021-03-01`, replying to Janusz Baran's `#5952` `104 = FEFEFE` theory): `"Ancient spelling 😅. One of the many many typos."` — undercutting typo-numerology. `"wise man above"` most directly refers to **Jacque Fresco** (introduced directly above in Phase 3 Riddle 1, reaffirmed in `PT #60298` `2026-03-03`).

---

## Track A — Decentraland Historical Forensics

### A.1 Complete Ethereum On-Chain Ownership, Estate & Operator Timeline

**Contracts & Identifiers `[VERIFIED FACT]`:**
- `LANDRegistry`: `0xF87E31492Faf9A91B02Ee0dEAAd50d51d56D5d4d`
- `EstateRegistry`: `0x959e104e1a4db6317fa58f8295f586e1a978c297`
- `Marketplace`: `0x8e5660b4ab70168b5a6feea0e0315cb49c8cd539`
- `ERC721Bid`: `0xe479dfd9664c693b2e2992300930b00bfde08233`
- `MANA`: `0x0f5d2fb29fb7d3cfee444a200298f468908cc942`
- Parcel `(-41,-17)` `tokenId`: `115792089237316195423570985008687907839246148508198666642466323794713160181679` (`0xffffffffffffffffffffffffffffffd7ffffffffffffffffffffffffffffffef`)
- Parcel `(-41,-16)` `tokenId`: `115792089237316195423570985008687907839246148508198666642466323794713160181680` (`0xffffffffffffffffffffffffffffffd7fffffffffffffffffffffffffffffff0`)
- **Estate `#955`** (`tokenId = 955`, hex `0x3bb`)
- **GSMG Owner Wallet**: `0x5D801b2B0B216790A49898b322246282547b546b` (complete lifetime history: **6 external transactions, 0 internal transactions**)

| UTC Timestamp | Eth Block | Contract / Actor | Event / Method | Distinction | Forensic Significance |
|---|---:|---|---|---|---|
| `2018-01-22T00:18:45Z` | `4949247` | `LANDRegistry` | Mint `(-41,-16)` → `0x0069...` | Ownership | Pre-GSMG genesis mint |
| `2018-01-22T01:59:49Z` | `4949660` | `LANDRegistry` | Mint `(-41,-17)` → `0xaC09...` | Ownership | Pre-GSMG genesis mint |
| `2018-09-14` – `2018-11-05` | — | `LANDRegistry` | Secondary transfers (`(-41,-17)` → `0xF16A...` → `0xb402...`; `(-41,-16)` → `0x6A35...` on `2018-10-11`) | Ownership | Pre-GSMG market trading |
| `2018-11-08T04:19:13Z` | — | `LANDRegistry` (`0xb402...`) | `Update(-41,-17)`: `0,"Near Genesis City!","",""` | Metadata | Only `LANDRegistry.Update` ever emitted on either parcel |
| `2018-11-08T11:36:45Z` | — | `LANDRegistry` | Transfer `(-41,-17)` → `0x6A35d29D8F63E4D8A8E5418Be9342A48c4C8eF07` | Ownership | Prior owner consolidates both parcels |
| `2018-11-08T11:45:06Z` | `6666088` | `EstateRegistry` (`0x6A35...`) | `createEstateWithMetadata` (`tx 0x7fbd99b4...`) → **Estate `#955`** (`(-41,-16)`, `(-41,-17)`) | Estate creation | Both parcels locked inside `EstateRegistry` (`owner = EstateRegistry`) |
| `2018-11-08` & `2018-11-27` | — | `EstateRegistry` (`0x6A35...`) | `Update(955)`: `"(-41, -16) Center Estate"`, then `"(-41, -16) Brighton"` | Metadata | Pre-GSMG estate descriptions |
| `2018-12-19T17:23:54Z` | `6916070` | `MANA` (Bittrex `0xFBb1...` → `0x5D80...`) | ERC-20 transfer `24,083.47808626 MANA` (`tx 0x2cd8e9e5...`) | Funding | GSMG wallet acquires MANA 4 months before puzzle launch |
| `2019-04-13T16:32:40Z` | *(BTC 571497)* | Bitcoin | `1GSMG1JC9...` funded with `5.00000000 BTC` | *(Context)* | Puzzle prize funded (`tx 73e48ff5...`) |
| `2019-04-19T17:36:30Z` | *(Telegram)* | `CG #28507` | Jrk posts `puzzle.png` publicly | *(Context)* | Public launch of GSMG 5 BTC puzzle |
| `2019-05-28T23:02:28Z` | `7850860` | ETH (Binance `0xD551...` → `0x5D80...`) | ETH gas funding (`tx 0x4bf48812...`) | Funding | First ETH received by `0x5D80...` |
| `2019-05-28T23:08:28Z` | `7850888` | `MANA` (`0x5D80...`) | `approve(Marketplace, ...)` (`tx 0xf4aade45...`) | Marketplace prep | Prepares purchase |
| **`2019-05-28T23:10:02Z`** | **`7850892`** | `Marketplace` (`0x5D80...`) | `safeExecuteOrder` (`tx 0x09f7413f0633d0760af3b0be57f46218e4635a14e5f9e72aa46f9eceb6f52dab`): buys **Estate `#955`** for `24,000 MANA` (`23,760` seller + `240` fee) | **Ownership** | **45 days post-BTC funding; 10 days after `PT #881`** |
| **`2019-05-29T14:14:44Z`** | **`7854984`** | `EstateRegistry` (`0x5D80...`) | `updateMetadata(955, '0,"gsmg.io magic puzzle piece","White Rabbits everywhere",""')` (`tx 0xc92fbc3a...`) | **Metadata (NOT content)** | **4th CSV field (`ipns`) is empty `""`.** Final contract call by `0x5D80...` on Estate `#955`. |
| **`2019-06-07T20:07:04Z`** | **`7914053`** | `ERC721Bid` (`0x5d43656A...`) | `cancelBid(EstateRegistry, 955)` (`tx 0x32144f4780e77909516351fb01c81fed3072eb3bcef5beaea9db8e81225e1d2d`) → `BidCancelled` | **Third-party bid cancel** | **Fully explains `updatedAt: 1559938024000` on Decentraland Atlas & Marketplace APIs!** Not a creator action. |
| **`2020-02-20T15:12:16.189Z`** | *(Off-chain Catalyst)* | Catalyst (`0x5D80...` signed) | Entity `QmRK2YoLei9wrxLvHUKisywobxEvczTicXepPxKLKzN51v` deployed to `[-41,-16, -41,-17]` | **Content deployment** | Decentraland public launch day. Contains `bin/game.js` (`decentraland-ecs@6.4.4`), `scene.json`, `sounds/puzzlepiece.mp3`. |
| `2020-02-20T15:26:13Z` | `9520900` | ETH (`0x9539f736...` → `0x5D80...`) | Plain ETH transfer (no contract call) | Funding | 13m57s after Catalyst deployment; 5m45s before `PT #1743` (`15:31:58Z`) |
| `2021-05-15T12:44:22Z` | — | ETH (`0x5D80...` → `0x672e97d5...`) | `0.10405 ETH` transfer (unrelated DeFi activity) | Wallet transfer | No Decentraland contract interaction |

**Operator & Manager Check `[VERIFIED FACT]`:**
- Queries across `LANDRegistry` and `EstateRegistry` logs for Estate `#955`, `(-41,-17)`, `(-41,-16)`, and `0x5D80...` show **zero** `UpdateOperator`, `UpdateManager`, `AddLand`, `RemoveLand`, or post-May-29-2019 `Update`/`Transfer` events. Only `0x5D80...` ever held deployment authority for Estate `#955` after `2019-05-28`.

### A.2 2019 Decentraland Publishing Architecture vs. Feb 2020 Catalyst

- **[VERIFIED FACT]** In May 2019, Decentraland had **not** launched its public world or its decentralized DAO Catalyst network. Scene uploads in 2019 used `decentraland` CLI `v3.0–v3.3` (`3.0.0` published `2019-04-26`, `3.1.0` `2019-06-03`, `3.3.0` `2019-11-01`) uploading off-chain ECDSA-signed scene bundles to the centralized legacy server `content.decentraland.org` (which did not write an Ethereum transaction or populate the deprecated `ipns` metadata field).
- **[VERIFIED FACT]** Catalyst launched alongside Decentraland's public opening on **February 20, 2020** (`decentraland@3.4.0` published `2020-02-10`, `3.4.1` `2020-02-16`).
- **[VERIFIED FACT — Compiler Release-Date Proof]** Decoded source inside `bin/game.js` (`164,915 B`, `sha256=d6ced07ecf05426bcc703810dca14c54d9052fe38f28d88fdfb87f9d706728b9`) is compiled with **`decentraland-ecs@6.4.4`**. npm registry timestamps (`registry.npmjs.org/decentraland-ecs`) verify:
  - `6.0.0`: `2019-04-25T20:18:51Z`
  - `6.1.0`: `2019-05-31T22:58:41Z`
  - `6.4.3`: `2019-11-14T18:18:49Z`
  - **`6.4.4`: `2020-01-14T16:50:34.537Z`** *(exact same date as Jrk's `PT #1710` "Roses" hint!)*
  - `6.4.5`: `2020-02-26T15:12:54.476Z`
  - Therefore, the deployed `bin/game.js` **could not have been built in 2019**; it was compiled between **2020-01-14** and **2020-02-20**.

### A.3 Catalyst Multi-Node Audit & Byte-Level Verification

- **[VERIFIED FACT]** Queried all 8 active DAO Catalyst nodes from `peer-ec1.decentraland.org/lambdas/contracts/servers` with both `?pointer=-41,-17&pointer=-41,-16&from=0&onlyCurrentlyPointed=false` and `&to=1582211536188`:
  - **7 nodes responded HTTP 200** (`interconnected.online`, `peer-ec1.decentraland.org`, `peer-ec2.decentraland.org`, `peer-eu1.decentraland.org`, `peer-ap1.decentraland.org`, `peer.uadevops.com`, `peer.dclnodes.io`): **every single node returned strictly 1 deployment (`QmRK2YoLei9wrxLvHUKisywobxEvczTicXepPxKLKzN51v`, timestamp `1582211536189`) and 0 deployments prior to `1582211536189`**.
  - **1 node failed**: `peer.melonwave.com` → `HTTP 522`.
- **[VERIFIED FACT]** Live Catalyst files downloaded (`peer-ec1` & `peer-eu1`) vs. local Feb 20, 2020 baseline (`data/downloads/applelamps-puzle/gsmgio-5btc-puzzle-master/artifacts/audio_audit/`):

| File | IPFS CID | Bytes | Live SHA-256 | Local Feb 2020 Match |
|---|---|---:|---|---|
| `entity.json` | `QmRK2YoLei9wrxLvHUKisywobxEvczTicXepPxKLKzN51v` | `881` | `2c2897dc3168dd6ea3e87c56584f8b7743dae967702357d8c3f19a8647a7d29d` | **Exact match** |
| `scene.json` | `QmdESuCguQMVXRKYwcXRJLdNcEcfi3ZXxTGPLEE3NC8czC` | `792` | `dd48778735cee440da425bddfae2bc8447deba38295fdce260dab9a7a6c1a5c9` | **Exact match** |
| `bin/game.js` | `QmcoAs6kCXynZksyNDB7RTgVYfTkxyrLb8nEU2RJepbhoE` | `164,915` | `d6ced07ecf05426bcc703810dca14c54d9052fe38f28d88fdfb87f9d706728b9` | **Exact match** |
| `sounds/puzzlepiece.mp3` | `QmeRy5MjmEZ2W6J3DwhQfht5HKBKXBFpoGzSkzmjeGKiDK` | `212,031` | `ef17a96dce37b4dd7cbf79f210c5cbaf37fcae60e5faf8004de4e0832bd0dfee` | **Exact match** |

- **Control on `api.decentraland.org/v2/tiles` (`x1=-50..y1=-25..x2=-30..y2=-5`, 441 tiles) `[VERIFIED FACT]`:** Only `-41,-17` and `-41,-16` carried `updatedAt = 1559938024000`, which matched `marketplace-api.decentraland.org/v1/nfts` for Estate `#955` and was proved above to originate from `ERC721Bid.cancelBid` in block `7914053`.

### A.4 Exact Unrecoverable Endpoints & Failure Log `[UNAVAILABLE EVIDENCE]`

| Resource / Endpoint | Exact Query | Observed Result / Error |
|---|---|---|
| Legacy 2019 Content Server | `https://content.decentraland.org/...` | DNS `NXDOMAIN` (`Errno 8`) — service permanently decommissioned |
| Legacy Decentraland v1 API | `https://api.decentraland.org/v1/estates/955`, `/v1/parcels/-41/-17` | `HTTP 404` |
| Catalyst Load Balancer | `https://peer.decentraland.org/...`, `https://peer-lb.decentraland.org/...` | Read timeout |
| Catalyst DAO Node #6 | `https://peer.melonwave.com/content/deployments?pointer=-41,-17&pointer=-41,-16&from=0&onlyCurrentlyPointed=false` | `HTTP 522` |
| Wayback CDX (Legacy Content Server) | `https://web.archive.org/cdx/search/cdx?url=content.decentraland.org/*&output=json&limit=50` | Read timeout |
| Wayback CDX (Legacy Mappings) | `https://web.archive.org/cdx/search/cdx?url=content.decentraland.org/mappings/*&output=json&limit=50` | `HTTP 200`, `[]` (0 captures) |
| Wayback CDX (Marketplace Estate 955) | `https://web.archive.org/cdx/search/cdx?url=market.decentraland.org/*955*&output=json&limit=50` | `HTTP 200`, `[]` (0 captures) |
| Wayback CDX (Atlas API) | `https://web.archive.org/cdx/search/cdx?url=api.decentraland.org/*&output=json&limit=50&from=20190101&to=20200601` | Read timeout |
| Wayback CDX (`play.decentraland.org`) | `...url=play.decentraland.org/*&from=20190101&to=20200601` | 50 captures returned (earliest `2020-02-29`), none targeting `-41,-17` |
| Public IPFS Gateway (`dweb.link`) | `https://dweb.link/ipfs/QmRK2YoLei9wrxLvHUKisywobxEvczTicXepPxKLKzN51v` | `HTTP 429` (CID already fetched directly from `peer-ec1` and `peer-eu1`) |

**Track A Conclusion `[STRONG DEDUCTION]`:** Estate `#955` was acquired and labeled `"gsmg.io magic puzzle piece" / "White Rabbits everywhere"` on May 28–29, 2019 (possibly triggering `PT #991` on `2019-05-31`: *"Apparently folks found a new piece"* and `PT #1487` on `2019-09-26`: *"There may indeed a piece be found outside the main puzzle"*). However, no on-chain content pointer existed, Decentraland was not publicly open in 2019, and the playable scene (`QmRK2Yo...`, compiled with Jan 2020 `decentraland-ecs@6.4.4`) was deployed on Decentraland's Feb 20, 2020 launch day — 19 minutes before Jrk announced it in Telegram (`PT #1743`) and later termed it *"a side quest"* (`PT #1895`). No earlier version is recoverable from any live Ethereum, Catalyst, or Wayback record.

---

## Track B — Strict April 2019 Closed-World Reconstruction

### B.1 Historical Artifact Inventory (Earliest Verifiable Dates, Hashes & Provenance)

| Artifact | Earliest Verifiable Date (UTC) | Classification | Bytes | SHA-256 | Provenance / Notes |
|---|---|---|---:|---|---|
| Prize BTC funding tx (`1GSMG1JC9...`, 5.0 BTC) | `2019-04-13T16:32:40Z` | **Original Apr 2019** | — | *(BTC blk 571497, tx `73e48ff5...`)* | Halved `2020-05-11` (blk `630001`, 2.5 BTC) & `2024-04-24` (blk `840725`, 1.25 BTC) |
| Promotional poster `puzzle.png` (`1048×1556`) | `2019-04-19T17:36:30Z` | **Original Apr 2019** | `29,931` | `38125bbdf1ea58b9b30b075bc6bf71e4089d04bba37098317e47097e2f2a1830` | Dropped by Jrk in `CG #28507` (*"Well, good luck I guess."*). Carries printed text `"GSMG.IO 5 BTC PUZZLE CHALLENGE"` + `1GSMG1JC9...` + QR code + 14×14 grid. |
| `gsmg.io/` homepage (Wayback) | `2019-04-22T13:16:27Z` | **Original Apr 2019** | `8,052` | `46888cdd6b1ce54e9f36bbb9585ec5427ffa552c37bdbdeceaf343a2938154e1` | Laravel/Vue trading-bot SPA; links `/js/app.js?id=7759b6b5c6ea4f2820bb`. |
| `gsmg.io/js/app.js` (Wayback) | `2019-04-28T23:47:07Z` | **Original Apr 2019** | `1,164,715` | `b96a6a49a236a1ba590750a07f1e40c8fd09b5035d34da38c5d288ed1dbeed12` | Route `/puzzle` (`v0o2`/`zPo3`) renders `<h1>GSMG MEGANIGMA || 5 BTC</h1>` + `<img src="/img/follow_the_white_rabbit.png">` (**no poster header/BTC text**). |
| Raw grid `follow_the_white_rabbit.png` (`350×350`) | `2019-04-28` *(ref in `app.js`)*; archived `2020-11-15T07:47:15Z` | **Original Apr 2019** | `1,958` | `5e8d84b88f8f829428df5d2a8bf36c7268346f169b799ac7570b6223990d204f` | Exact 5 colors (`#000000`, `#ffffff`, `#3f48cc`, `#fff200`, `#fefefe`); single `#FEFEFE` cell at `(row=7, col=4)` (`625 px = 25×25`). Proves `#FEFEFE` is in the raw grid asset. |
| `gsmg.io/theseedisplanted` (Laravel original) | Cracked `2019-04-20T16:18:49Z` (`PT #74`); archived `2020-11-12T02:19:36Z` | **Original Apr 2019** | `981` | `f7a2f701da364f53928c4bfa3318da06a0e0d8da6979c95f4730719667ea22eb` | 8 PNG rebus images + hidden `<form method="POST" action="https://gsmg.io/phase1verification">` with Laravel CSRF `_token` (explains `PT #87`/`#225`/`#231`). |
| `gsmg.io/theseedisplanted` (static rewrite) | Post-`2020-11-12` (local copy `data/gsmg.io/theseedisplanted.html`) | **Later server edit** | `832` | `7cb766d406008a397f8ae32b3a38ca68b42724bb07b3481deb84baad5c725183` | Removes Laravel CSRF token; **adds** `<!-- Nice to see you around! Good luck little bunny hunter ;) -->` (discussed in `PT #39221`/`#39235`). |
| Phase 1 answer hash checkpoint (`PT #225`) | `2019-04-22T19:48:52Z` | **Apr 2019 creator aid** | — | `5ac407837447fba24ba2802e4d1e9aecb4580aa29fef1088cc387c180b746f75` | Only creator-published SHA-256 digest in corpus; issued for CSRF errors. |
| `gsmg.io/choiceisanillusion...` (Laravel original) | Reached Apr 2019; archived `2020-11-12T01:54:39Z` | **Original Apr 2019** | `9,232` | `32a531bf8b03b5d1...` | Holds Phase 2 riddle, `ENV-phase2` (`910 B`, `5e583d5b...`), Parts 5–7 riddles, `ENV-phase3` (`5,569 B`, `bb357b4a...`). No bunny-hunter HTML comment. |
| `gsmg.io/choiceisanillusion...` (2026 copy) | `2026-04-05` | **Later server edit** | `9,902` | `7237ce18a62f16dc...` | Same ciphertexts; adds HTML comment + minor static wrapper changes. |
| `PT-phase2` (`phase2_plaintext.txt`) | Cracked Apr 2019 (`PT #594` May 1) | **Original Apr 2019** | `648` | `e2f9dd65604a3231f8b3301724e8d713a88fffc4b6c7c4aeeb20f58a582b593a` | Decrypted from `ENV-phase2` with `sha256("causality")`. |
| `PT-phase3` (`phase3_plaintext.txt`) | First reached `2019-05-08T13:20:21Z` (`PT #660`) | **Original Apr 2019** | `4,090` | `c4ad94559a44a927c1032cc0e024515f9510a0806a2d14458dbf4a360af9865f` | Contains 3 riddles (Jacque Fresco, `giveit` [typo noted `2019-05-17`], Heisenberg) + `ENV-phase32` (`3,316 B`, `a14a0efa...`). |
| `PT-phase32` (`phase32_plaintext.bin`) | First reached `2019-05-18` (`PT #879`); named `"3.2"` `2019-06-08` (`PT #1021`) | **Original Apr 2019** | `2,422` | `b82afeb86f9e50848220f9b64b744b821400308aea273a1c949b9d2d0e408a34` | Architect intro + CP1141/Beaufort speech (`1,539 B`, `90829b51...`) + 149-digit VIC (`91` letters) + **`p32_trailing`** (`128 B` b64, `b2e3f02f...`, salt `b45a5e3d827593ca`). |
| Decentraland Estate `#955` + metadata | `2019-05-28/29` | **Post-launch addition (May 2019)** | — | *(Eth blk `7850892` / `7854984`)* | Purchased 45 days after BTC funding; empty `ipns` field. |
| Roses Hint (`PT #1710`) | `2020-01-14T10:38:06Z` | **2020 creator hint** | — | — | Points back to first puzzle piece & multiple doors. |
| Decentraland Scene (`QmRK2Yo...`, `puzzlepiece.mp3`) | `2020-02-20T15:12:16.189Z` | **Feb 2020 addition / side quest** | `212,031` *(mp3)* | `ef17a96dce37b4dd...` *(mp3)* | `L-R` spectrogram yields `HASHTHETEXT`. |
| `SalPhaseIon` page (`gsmg.io/89727c59...`) | Reached privately `2020-08-12` (`PT #4694`) / `2020-10-01` (`PT #4771`); first named publicly `2021-02-16` (`PT #5801`); URL recipe posted by Deleted Account `2021-05-06/07` (`PT #7611–#7616`); Wayback `2024-11-23` | **Creation date unverified (between Apr 2019 and Aug 2020)** | `4,588` *(2024 WB)* | `0eeb42e361a27818...` | Holds `SOUP` (`DBBI`, `matrixsumlist`, `FAED`, `lastwordsbeforearchichoice`, `thispassword`, `shabefourfirsthintisyourlastcommand`, `salph_inner`, `shabefanstoo`) + `cosmic` (`1,792 B`, `92f9dddf...`). |

*(Note: The `2019-04-01` Rickroll puzzle predated the 5 BTC puzzle; `PT #325`/`#328` on `2019-04-23` confirm Ewout cracked the April 1 prank puzzle.)*

### B.2 Original April 2019 Dependency Graph

```mermaid
flowchart TD
    P0["Phase 0: puzzle.png (2019-04-19)<br/>14x14 CCW spiral bits (black/blue=1, white/yellow/#FEFEFE=0)"]
    P0 -->|"24 bytes + 4 zero bits"| P1["Phase 1: gsmg.io/theseedisplanted<br/>8 rebus PNGs -> Logic 'The Warning'"]
    P1 -->|"POST /phase1verification<br/>theflowerblossomsthroughwhatseemstobeaconcretesurface"| P2["Phase 2: gsmg.io/choiceisanillusion...<br/>Riddle 1 -> causality"]
    P2 -->|"SHA256(causality) -> AES-256-CBC (EVP-SHA256)"| P21["PT-phase2 (648 B)<br/>Mr Robot / SafeNet Luna HSM + #X2SH4Y0QB15#"]
    P2 -->|"Parts 5-7: Norton/JFK 11110 + rev Genesis hex + Chess Rc6 FEN"| P22["7-part 227-char password -> SHA256 -> AES-256-CBC"]
    P21 -->|"Parts 2-4: SafenetLunaHSM"| P22
    P22 --> P3["PT-phase3 (4,090 B)<br/>3 Riddles: jacquefresco + giveitjustonesecond + heisenbergsuncertaintyprinciple<br/>+ ENV-phase32"]
    P3 -->|"62-char password (note May 17 giveit=givetit typo) -> SHA256 -> AES-256-CBC"| P32["PT-phase32 (2,422 B)"]
    P32 -->|"Intro: Wake up, you + beautiful strategic position + One for one, four for one"| SPEECH["CP1141 -> Beaufort(thematrixhasyou)<br/>1,539-letter Architect Speech (SOLVED)"]
    P32 -->|"Riddle: fubcd/oracle/thingky/mvps sad board"| VIC["Straddling Checkerboard (149 digits -> 91 letters)<br/>'half and better half...' (SOLVED)"]
    P32 -->|"Final 128 b64 chars (salt b45a5e3d827593ca)"| P32T["p32_trailing (UNSOLVED ORIGINAL GATE)<br/>Confirmed unfinished & != SalPhaseIon hint (#8569)"]

    P0 -.->|"POST-LAUNCH / PARALLEL BRANCH:<br/>Printed poster text -> SHA256 (guided by 2020-01-14 Roses + 2020-02-20 DCL HASHTHETEXT)"| SALPH["SalPhaseIon (gsmg.io/89727c59...)<br/>SOUP (DBBI, FAED, salph_inner) + cosmic (ALL OPEN)"]
```

### B.3 Mandated Creator Message Context Audit (`#8568–#8569`, `#10769`, `#39224`, `#39237`) `[VERIFIED FACT]`

All timestamps below are converted to exact UTC via `date_unixtime` from `puzzle-telegram-transcript.json` (which stores local timestamps in UTC-4/UTC-5):

1. **`#8566–#8569` (`2023-06-09`–`2023-06-10`):**
   - `#8566` (`2023-06-09 18:58:54Z`, `PoW`, **edited `2025-09-22`**): *"As far as I understand, phase 3.2 is not totally solved, as the final block hasn't been decrypted: `U2FsdGVkX1+0Wl49...`"*
   - `#8567` (`2023-06-09 18:59:46Z`, `PoW`, unedited): *"Maybe there where the hint for SalPhaselon everybody was asking for"*
   - `#8568` (`2023-06-09 19:30:09Z`, `PoW`, **edited `2023-12-17`**): *"Furthemore, in phase 2 the \"Norton's theorem\" seems totally pointless in context. Phase 2 `# X 2 S H 4 Y 0 Q B 15 #` doesn't seem usefull as well to go to phase 3. Am I missing something?"*
   - `#8569` (`2023-06-10 06:39:07Z`, `Jrk Bgrt`, unedited): `"Correct.\n-\nNo.\n-\nCan't say anything about this."`
   - **What follows:** Confirms `p32_trailing` is unfinished and does **not** hold the hint to find `SalPhaseIon`. Because `#8566` and `#8568` were edited months/years later, minor wording changes in the questions cannot be excluded, though `#8567` is unedited.
2. **`#10769` (`2023-08-22T06:30:22Z`) — Attribution Correction:**
   - Posted by anonymous solver **`user5939972373`** (NOT Jrk!): `'"Once you hit a "ying yang", you\'ll be able to solve it the same day."\nying yang is from the blob'`
   - **Forensic value:** It quotes Jrk's `#9599` (`2023-08-06T12:12:13Z`, later flagged edited `2024-02-11`) **verbatim prior to `#9599`'s edit flag**, proving `#9599`'s text was stable. The second line (*"ying yang is from the blob"*) is **pure solver conjecture**, not a creator claim.
   - *(Bonus verification: The phrase `"Not all stages have been unlocked."` does **not** appear anywhere in `puzzle-telegram-transcript.json`, `sowut-data.json`, or `04_CREATOR_CLUES.md`; the only similar line is solver `x7x7x7x6` in `#14880` saying `"so, no new stages have been solved atm"`.)*
3. **`#39224` & `#39237` (`2025-04-28`):**
   - `#39224` (`2025-04-28T16:57:17Z`, `Jrk Bgrt`, edited +14s): *"Did anyone found yingyang? I don't think so, you guys are so smart, when yingyang is reached, 2 hours max."*
   - `#39233` (`2025-04-28T17:00:12Z`, `silver_anth`, **EDITED 4 MONTHS LATER on `2025-08-26T20:32:45`**): currently reads *"is yinyang found after decoding an AES ciphertext?"*
   - `#39237` (`2025-04-28T17:01:36Z`, `Jrk Bgrt`, reply to `#39233`, edited +19m): *"It's the next phase, but I await the day someone finally gets there."*
   - `#39249` (`2025-04-28T17:05:09Z`, `Gorden dev.`): *"So we dont need to search for yingyang in particular, cause its the next phase"*
   - **Strict epistemic verdict:** Because `#39233` was edited 4 months post-hoc and `#39237` never confirms "AES" or names `Cosmic Duality`, **"Yin Yang is inside Cosmic Duality" is strictly a `[HYPOTHESIS]`, NOT a verified fact.**

### B.4 Multi-Source Architect Speech Diff (Track B #5)

Compared both the plaintext intro (`PT-phase32[0:446]`) and the 1,539-letter Beaufort plaintext (`phase32_speech.txt`) against:
- **Source A:** Official theatrical film transcript (`matrixfans.net` / Wikiquote).
- **Source B:** Widely circulated early/online *Matrix Reloaded* transcripts (`massassi.net`, fan transcripts).
- **Source C:** AppleLamps' `architect_substitution_audit.json` (which diffed against `springfieldspringfield.co.uk`).

#### Category 1 — Source / Online-Transcript Variants (NOT Intentional Author Cipher Edits) `[VERIFIED FACT]`
| Location | Theatrical Film (Source A) | GSMG Text | Forensic Explanation |
|---|---|---|---|
| Intro | `"and though the process"` | `"and although the process"` | Standard online transcript variant (attested on `massassi.net` / Wikiquote mirrors) |
| Intro | `"it is also the most irrelevant"` | `"it is also irrelevant"` | Attested verbatim in online transcripts |
| Speech | `"I've been unable"` | `"ihavebeenunable"` | Contraction expansion (`I've` → `I have`) |
| Speech | `"remains a burden assiduously avoided"` | `"remainsaburdentosedulouslyavoidit"` | Known online transcript mishearing/variant (`sedulously` vs `assiduously`, widely circulated online since 2003); falsely treated as a puzzle substitution by AppleLamps edit #3 |
| Speech | `"allowing a temporary dissemination"` | `"allowingatemporarydissemination"` | **Matches the actual film verbatim!** AppleLamps edit #21 falsely flagged `TEMPORARY` as a puzzle insertion because `springfieldspringfield.co.uk` omitted the word |

#### Category 2 — Demonstrably Intentional Author Modifications `[VERIFIED FACT]`
| Film Source | GSMG `phase32_speech.txt` | Function / Semantic Role |
|---|---|---|
| `the Matrix` | `this puzzle` | Domain swap |
| *(dialogue turns)* | Inserted speaker tags `you` (`youhaventansweredmyquestion`) and `me` (`quiteright`) | Retains script dialogue headers `NEO:`/`ARCHITECT:` adapted to `YOU`/`ME` |
| `...others...` through `...eradicated.` (entire 6th-version / Oracle / Zion speech) | **370-char custom GSMG bridge:** *"please if you find a way to complete the last part of the puzzle take the private key youve earned it but please take this to heart that what a wiseman above hinted at is worth hundred fourty of the investment thats what us guys at gsmg are trying to accomplish in the end please just help us build it instead of just waisting your lifetime by hunting for worthless prices and throphies like this im sorry to tell you that youve come this far but youll never finish the last task i expect you to say"* | Direct author message referencing Phase 3 (`wiseman above`), GSMG's mission, and the final task |
| `Denial is...` | `well denial is...` | Conversational glue |
| `sixth time we have destroyed it and we have become` | `not be the last time i have destroyed a restless soul and i have become` | Domain/persona swap (`we` → `I`, Zion → `a restless soul`) |
| `function of the One` | `function of the you` | Neo → `you` (leaving awkward `"the you"`) |
| `return to the Source` | `return to the source codes` | **Puzzle instruction:** plural `"source codes"` |
| `code you carry` | `code you hopefully carry` | Adds `"hopefully"` |
| `reinserting the prime program` | `reinserting the prime basics` | **Puzzle instruction:** `"prime basics"` |
| `select from the Matrix 23 individuals, 16 female, 7 male, to rebuild Zion` | `select from over twenty three ciphers sixteen encryptions and or seven intertwined passwords to find the actual private key note that also brute forcing might be required` | **Explicit puzzle specification:** `23 / 16 / 7` + `"brute forcing might be required"` (replaces `23/16/7` film numbers with puzzle nouns) |
| `killing everyone connected to the Matrix... extermination of Zion... extinction of the entire human race` | `killing your willpower... extermination of your will to live and will ultimately result in the extinction of the entireness of yourself self` | Humorous stakes swap; note doubled `yourself self` and grammar slip `and will ultimately` |
| *(rest of Architect choice monologue)* | **Custom sign-off:** `good luck nevertheless i really hope youre the one ciao bella o` | Author farewell (note trailing `o` after `ciaobella` — typo or minor flourish) |

### B.5 Referent of `"wise man above"` and `"hundred fourty of the investment"` (Track B #6)

- **`"wise man above"` `[STRONG DEDUCTION]`:** Directly above in `PT-phase3` Riddle 1, the author writes: *"What instead of causality something else could be ours? Therefor, if so, the ...... is ours. The thinker's 1name behind all of that would grant you access to the next step (of humanity). Definitely look into his works might you have time."* That thinker is **Jacque Fresco** (*The Future Is Ours* / **The Venus Project**, advocating a Resource-Based Economy). The speech immediately links `"what a wiseman above hinted at"` to `"thats what us guys at gsmg are trying to accomplish in the end please just help us build it instead of just waisting your lifetime by hunting for worthless prices and throphies like this"`. Corroborated by Jrk's **`PT #60298`** (`2026-03-03`: *"Jacque was quite an inspiring lad I'd say"*) and GSMG's joking/visionary expansion `"Globally Supporting My Generation"` (`CG #15312`, `CG #43792`).
- **`"hundred fourty of the investment"`:**
  - **[VERIFIED FACT]** In **`PT #5960`** (`2021-03-01`), replying directly to Janusz Baran's `#5952` claim that `"hundred FOUR = 104 = FEFEFE"`, Jrk wrote: **`"Ancient spelling 😅. One of the many many typos."`** Combined with `PT #1806` (*"No clues to be found in those typos"*) and `PT #1729` (*"Would be nice, not required"*), this **refutes** the `104 / FEFEFE` spelling-numerology reading.
  - **[HYPOTHESIS 1 — Dutch-English interference for "hundredfold" (strongest linguistic fit)]:** Jrk is a native Dutch speaker (repeated calques throughout the puzzle: `"might you have time"` = *mocht je tijd hebben*, `"prices"` for *prizes*, `"waisting"`, `"throphies"`, `"3th"`, `"therefor"`). In English, `"worth hundred forty of the investment"` is ungrammatical, whereas Dutch *"het honderdvoudige van de investering waard"* = **"worth a hundredfold of the investment"** (a standard rhetorical hyperbole praising Fresco's vision as vastly more valuable than the 5 BTC prize). Under this hypothesis, `"fourty"` is an accidental malapropism/typo for `"fold"` (or an arbitrary exaggeration `"140×"`), carrying **zero** cryptographic parameter.
  - **[HYPOTHESIS 2 — Literal `140` referent (unverified, weak)]:** Prior tests of Fresco book page 140, 140-character substrings, Twitter 140, and FEFEFE-104 all failed. No primary GSMG website (`2019-04-22` HTML / `2019-04-28` `app.js`) or Venus Project source yields a validated `140` investment parameter.

### B.6 Was `p32_trailing` Solvable in April 2019? Did `SalPhaseIon` Bypass an Original Stage? (Track B #7 & #8)

- **April 2019 Solvability of `p32_trailing` `[STRONG DEDUCTION]`:**
  - `p32_trailing` (96 B decoded / 80 B ciphertext, salt `b45a5e3d827593ca`) sits inside `PT-phase32`, decrypted by May 18, 2019.
  - On **`2019-05-18T16:31:02Z`** (`PT #881`) — **10 days before `0x5D80...` bought Estate `#955`** — Jrk stated: *"In case the private key hasn't been found in 2019 we'll release a tiny hint at the start of 2020, that will be the final hint. Can the private key be retrieved without that hint? Yes."*
  - Therefore, by the author's own contemporaneous statement, the entire puzzle — including `p32_trailing` — was designed to be solvable **without** the Jan 2020 Roses hint and **without** the Feb 2020 Decentraland scene.
  - Furthermore, Jrk's **`PT #8569`** (`2023-06-10`) confirms `p32_trailing` is unfinished (`"Correct"`) and is **not** where the `SalPhaseIon` URL hint was hidden (`"No"`).
- **Did Discovering `SalPhaseIon` Bypass an Original Stage? `[STRONG DEDUCTION + OPEN STRUCTURAL QUESTION]`:**
  1. **Yes — the community bypassed `p32_trailing` as an open gate:** Solvers entered `SalPhaseIon` via Decentraland's `HASHTHETEXT` + poster text (`PT #7611–#7616`, May 2021) while leaving `p32_trailing` permanently unopened. Because `#8569` states `p32_trailing` was *not* merely a pointer to `SalPhaseIon`, `p32_trailing` remains a genuinely unconsumed April 2019 stage (either an independent branch whose output feeds a later combination, or a stage waiting on material from `SalPhaseIon` / April 2019 clues).
  2. **Important April 2019 Provenance Tension on `SalPhaseIon`'s URL `[VERIFIED FACT]`:** Our Wayback recovery of `gsmg.io/js/app.js` (`2019-04-28`) proves `gsmg.io/puzzle` served ONLY the clean `350×350` grid `follow_the_white_rabbit.png`, **not** the Telegram poster `puzzle.png` bearing `"GSMG.IO 5 BTC PUZZLE CHALLENGE 1GSMG1JC9..."`. Thus, `SalPhaseIon`'s URL `sha256("GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe")` depends specifically on the **Telegram poster** (`CG #28507`, `2019-04-19`), not on `/puzzle`'s hosted grid alone. This means either (a) `SalPhaseIon` existed from April 2019 using the Telegram poster text and solvers missed the "second door" until Decentraland's Feb 2020 `HASHTHETEXT` side quest, OR (b) `SalPhaseIon` was wired up between May 2019 and Aug 2020 (before `PT #4694`). No pre-2024 Wayback capture of `/89727c59...` exists to date its server creation.

### B.7 Ranked Inventory of Genuinely Unconsumed Original April 2019 Clues

Every original April 2019 instruction, artifact, anomaly, or textual reference **not required** to reach `PT-phase32`, ranked by evidential strength:

| Rank | Original April 2019 Clue / Artifact | Source Stage | Epistemic Status | Why It Remains Genuinely Unconsumed |
|---:|---|---|---|---|
| **1** | **`p32_trailing` AES container** (`96 B`, salt `b45a5e3d827593ca`) | `PT-phase32` | **[VERIFIED FACT]** | Creator-confirmed unfinished (`#8569: "Correct"`), creator-confirmed ≠ SalPhaseIon hint (`#8569: "No"`), embedded directly in original April 2019 ciphertext. Strongest unopened object in the entire puzzle. |
| **2** | **`#FEFEFE` anomaly tile** at `(row=7, col=4)` (spiral index `163`, row-major `102`) | `puzzle.png` & `follow_the_white_rabbit.png` | **[VERIFIED FACT]** | Confirmed present in the raw `350×350` `follow_the_white_rabbit.png` (exact 5-color palette). Treated as `0` to decode `theseedisplanted`, so its distinct `#FEFEFE` color was **never needed** to reach Phase 3.2. |
| **3** | **24 Yellow/Blue cells** (15 blue `#3F48CC`, 9 yellow `#FFF200`) at spiral indices `≡ 7 (mod 8)` + **4 trailing zero bits** | `puzzle.png` & `follow_the_white_rabbit.png` | **[VERIFIED FACT]** | Redundant for URL decoding (their parity equals each ASCII byte's LSB), yet explicitly referenced by later creator hints (`PT #1710` *"Yellow has a number and so does Blue"*, `PT #8446` `yellowblueprimes`). |
| **4** | **Speech operational block:** `"return to the source codes ... reinserting the prime basics ... select from over twenty-three ciphers, sixteen encryptions and or seven intertwined passwords ... note that also brute forcing might be required"` | `phase32_speech.txt` | **[VERIFIED FACT]** | Demonstrably intentional author rewrite of the Architect's `23/16/7` line. Not consumed to reach Phase 3.2; maps numerically onto later structures (`23/16/7`) but its exact operational consumer remains unverified. |
| **5** | **VIC plaintext:** `"incaseyoumanagetocrackthistheprivatekeysbelongtohalfandbetterhalfandtheyalsoneedfundstolive"` | `PT-phase32` | **[VERIFIED FACT]** | Decoded cleanly (`91` letters), never consumed as a key/instruction. Plural `"private keys"` + `"half and better half"` linked by Jrk (`PT #3902`) to the 2020 halving split (`2.5 BTC` → `17ucy...`), leaving open whether it is purely lore/halving foreshadowing or an operational clue. |
| **6** | **Phase 2 `# X 2 S H 4 Y 0 Q B 15 #` & `Norton's theorem` / `B, H, Q, S` definitions** | `choiceisanillusion` & `PT-phase2` | **[VERIFIED FACT]** | Only `SafenetLunaHSM` and `11110` were consumed by `ENV-phase3`. Community (`naddiseo`) resolved `#X2SH4Y0QB15#` as Rotterdam coordinates near SafeNet (`51°52'28.0"N 4°24'23.2"E`), and `Norton's theorem` leads to John McAfee (Norton's competition → Belize/Belikin → Presidents → JFK EO 11110). When asked if it was unused (`#8568`), Jrk replied `"Can't say anything about this."` (`#8569`) — low-to-moderate residual chance of secondary reuse. |
| **7** | **Phase 3.1 Jacque Fresco pointer:** `"Definitely look into his works might you have time"` + Speech `"wise man above ... worth hundred fourty of the investment"` | `PT-phase3` & `phase32_speech.txt` | **[VERIFIED FACT]** (text) / **[HYPOTHESIS]** (clue vs. ethos) | Likely author worldview/mission statement (`PT #5960` calls `fourty` a typo; `PT #60298` calls Jacque *"an inspiring lad"*), but remains unconsumed beyond `jacquefresco`. |
| **8** | **Minor textual quirks:** `"yourselfself"`, `"ciaobellao"`, `"Raising the stakes without extra chances of winning"`, `"as wide as the first one seen"` (14 vs 10 columns), `"Ok kid, on the highway, let put it in the worst gear"` | `PT-phase2` & `PT-phase32` | **[VERIFIED FACT]** (text) / **[HYPOTHESIS]** (noise vs. clue) | `"worst gear"` = reverse (for Genesis hex? or chess?); `"as wide as the first one seen"` was idle in the 10-column checkerboard (tested against 14-wide grids in Round 64 with 0 hits); `"yourselfself"` / `"ciaobellao"` likely rushed typos (`PT #1806`). |

---

## Track C — Test Discipline Assessment

- **Speculative sweeps executed in Round 65:** **0** (zero password lists, zero AES brute-force runs, zero cipher sweeps, zero numerology).
- **Why no new cryptographic experiment was launched:** Neither Track A nor Track B uncovered a new hidden binary, an earlier Decentraland scene, or a newly authorized decryption recipe satisfying all 5 Track C pre-registration gates.
- **Highest-Value Next Action (Track C-Compliant):**
  - Focus future design/structural analysis strictly on **`p32_trailing` under April 2019 closed-world inputs** (since `PT #881` on `2019-05-18` and `PT #8569` on `2023-06-10` jointly imply `p32_trailing` is an authentic, unfinished April 2019 container independent of Decentraland's `HASHTHETEXT`), **OR** wait to see if any independent provenance exists for pre-2021 `SalPhaseIon` server routes / Slack music-channel hint (`CG #28961`, `2019-04-22`: *"a tiny one in the music channel on slack for the rabbit phase"* — unarchived external source, recorded here as **[UNAVAILABLE EVIDENCE]**).
