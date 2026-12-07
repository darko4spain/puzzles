#!/usr/bin/env python3
"""Round 72 (Tracks A & B) — Strict Chronological Snapshots & Causal Creator Context.

Reads the local Puzzle Telegram (PT) transcript, Puzzlehunt GitHub issues/comments,
and reference ledgers to reconstruct exact uncontaminated state before:
  - Snapshot 1: PT #8352 (2023-01-12T06:07:00)
  - Snapshot 2: PT #8446 (2023-02-23T18:20:03)
  - Snapshot 3a: PT #8796 (2023-08-03T16:34:24)
  - Snapshot 3b: PT #9599 (2023-08-06T08:12:13)
  - Snapshot 4: PT #32579 (2024-11-29T05:28:47)
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PT_PATH = ROOT / "data/downloads/applelamps-puzle/transcripts/puzzle-telegram-transcript.json"
ISSUES_PATH = ROOT / "data/testnetbtc/sources/discussions/puzzlehunt/raw/issues_p001.json"
COMMENTS_DIR = ROOT / "data/testnetbtc/sources/discussions/puzzlehunt/raw"
README_PATH = ROOT / "data/testnetbtc/sources/puzzlehunt/README.md"


def txt(m: dict) -> str:
    t = m.get("text", "")
    if isinstance(t, list):
        return "".join(x["text"] if isinstance(x, dict) else str(x) for x in t)
    return str(t)


def load_pt() -> tuple[list[dict], dict[int, dict]]:
    msgs = json.load(PT_PATH.open())["messages"]
    by_id = {m["id"]: m for m in msgs if isinstance(m, dict) and "id" in m}
    return msgs, by_id


def load_github() -> tuple[list[dict], dict[int, list[dict]]]:
    issues = json.load(ISSUES_PATH.open())
    by_issue: dict[int, list[dict]] = {}
    for p in sorted(COMMENTS_DIR.glob("issue_comments_p00?.json")):
        for c in json.load(p.open()):
            inum = int(c["issue_url"].rsplit("/", 1)[-1])
            by_issue.setdefault(inum, []).append(c)
    return issues, by_issue


def decode_roadmap_8446(body: str) -> tuple[str, str]:
    bits = "".join(body.split())
    rev_bits = bits[::-1]
    chars = [chr(int(rev_bits[i : i + 8], 2)) for i in range(0, len(rev_bits), 8)]
    decoded = "".join(chars)
    sha = hashlib.sha256(decoded.encode()).hexdigest()
    return decoded, sha


def print_window(by_id: dict[int, dict], ids: list[int], label: str) -> None:
    print(f"\n--- {label} ---")
    for mid in ids:
        m = by_id.get(mid)
        if not m:
            continue
        dt = m.get("date", "")
        fr = m.get("from", m.get("actor", "?"))
        rep = m.get("reply_to_message_id", "")
        media = m.get("photo") or m.get("file") or m.get("media_type") or ""
        t = txt(m).replace("\n", " \\n ")
        prefix = f"[MEDIA:{media}] " if media else ""
        print(f"  #{mid} {dt} [{fr}] (re:{rep}): {prefix}{t[:260]}")


def main() -> None:
    msgs, by_id = load_pt()
    issues, by_issue = load_github()

    print("=== 1. CHRONOLOGICAL MILESTONES ACROSS PT TRANSCRIPT ===")
    milestones = [
        ("SalPhaseIon first PT mention", 5801),
        ("matrixsumlist first PT mention", 6508),
        ("Jrk 'unforseen hint' (#6509 -> #5969)", 6509),
        ("dbbib / faed first PT mention", 6775),
        ("Private group hint gap (#7513)", 7513),
        ("shabef first PT mention", 7572),
        ("lastwordsbeforearchichoice / thispassword decoded in PT", 7667),
        ("DBBI prime-slot b/be pattern discovered in PT", 7957),
        ("Jrk Christmas mini-hint ('primes... zeroed out')", 8000),
        ("semaj/barrystyle 'scary specific' (#8311/#8315)", 8311),
        ("Jrk #8352 (Snapshot 1 cutoff)", 8352),
        ("Jrk #8446 (Snapshot 2 cutoff — 161-byte binary)", 8446),
        ("Jrk #8483 (reply pointing at decoded #8448)", 8483),
        ("Jrk #8796 (Snapshot 3a cutoff)", 8796),
        ("silver_anth SafeNet coords decode", 9334),
        ("Jrk #9599 (Snapshot 3b cutoff — ying yang)", 9599),
        ("VrsN Discord private pass mentioned (#10398)", 10398),
        ("Bryan Smith links DBBI primes to poster Blue/Yellow (#12932)", 12932),
        ("9 Yellow / 15 Blue / 1 FEFEFE counted (#13203)", 13203),
        ("Internet no longer required (#16624)", 16624),
        ("Regular Bitcoin Private key (#20223)", 20223),
        ("FAED reposted cleanly (#28739)", 28739),
        ("Jrk #32579 (Snapshot 4 cutoff — 1 microstep)", 32579),
        ("Sycorax BTCSEED / Bifid (#43247/#43248)", 43247),
    ]
    for desc, mid in milestones:
        m = by_id.get(mid)
        if m:
            print(f"  #{mid:5d} {m['date']} [{m.get('from','?')}]: {desc} | {txt(m).replace(chr(10),' ')[:95]}")

    # Verify #8446 decode
    dec8446, sha8446 = decode_roadmap_8446(txt(by_id[8446]))
    print(f"\n#8446 decoded ({len(dec8446)} bytes, sha256={sha8446}):\n  {dec8446}")

    print("\n=== 2. GITHUB PUZZLEHUNT STATE PER SNAPSHOT CUTOFF ===")
    cutoffs = [
        ("Before #8352", "2023-01-12T06:07:00"),
        ("Before #8446", "2023-02-23T18:20:03"),
        ("Before #8796", "2023-08-03T16:34:24"),
        ("Before #9599", "2023-08-06T08:12:13"),
        ("Before #32579", "2024-11-29T05:28:47"),
    ]
    for label, cut in cutoffs:
        vis = [it for it in issues if it["created_at"] < cut]
        print(f"  {label} ({cut}): {len(vis)} issues/PRs visible (#1..#{max(it['number'] for it in vis)})")
        for it in vis[-5:]:
            kind = "PR" if "pull_request" in it else "Issue"
            print(f"    - {kind} #{it['number']} {it['created_at'][:10]} [{it['user']['login']}]: {it['title']}")

    print(f"\npuzzlehunt/README.md lines={len(README_PATH.read_text().splitlines())}")

    print("\n=== 3. EXACT CAUSAL WINDOWS (TRACK B) ===")
    print_window(by_id, [8308, 8309, 8310, 8311, 8315, 8328, 8329, 8330, 8342, 8345, 8349, 8350, 8352, 8353, 8354, 8358, 8360], "Window 1: #8352 ('certain GitHub / getting close / theory of everything')")
    print_window(by_id, [8415, 8423, 8425, 8433, 8434, 8436, 8438, 8440, 8441, 8446, 8447, 8448, 8450, 8483], "Window 2: #8446 (roadmap binary) & #8483 reply")
    print_window(by_id, [8771, 8773, 8774, 8776, 8779, 8784, 8787, 8791, 8795, 8796], "Window 3a: #8796 ('hardest part is done')")
    print_window(by_id, [9334, 9335, 9337, 9438, 9440, 9594, 9595, 9599, 9605, 9607, 9609, 9610, 9615, 9621, 9625, 9626, 9627, 9628, 9629], "Window 3b: #9599 ('ying yang') & #9627/#9629")
    print_window(by_id, [32528, 32535, 32556, 32560, 32573, 32577, 32579, 32583, 32593, 32600, 32613, 32615], "Window 4: #32579 ('1 microstep further')")

    print("\n=== 4. PRIVATE SOLVING GROUP & PRIOR KNOWLEDGE EVIDENCE ===")
    for mid in [5801, 7513, 7646, 10398, 10423]:
        m = by_id.get(mid)
        if m:
            print(f"  #{mid} {m['date']} [{m.get('from','?')}]: {txt(m).replace(chr(10),' ')}")


if __name__ == "__main__":
    main()
