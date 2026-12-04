"""Round-11: EBCDIC-1141 structural tests (no passwords).

(1) Verify ChatGPT test-1 counts: zone populations of speech branches, forbidden
    A1 combinations when FAED digits are used as low nibbles of paired speech
    zones. (2) Replicate test-2 G2 drift diagnostic. (3) NEW: FAED as
    zone-stripped EBCDIC text = 26->9 class cryptogram (digit d <- letters whose
    EBCDIC low nibble is d) -- DP segmentation over English+Dutch vs shuffles.
    Certified grounding: phase-3.2 speech is CP1141-native (walkthrough 06).
"""
import math
import random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
soup = (ROOT / 'work/salphaseion-joined.txt').read_text().strip()
FAED = soup[195:765]
speech = (ROOT / 'data/testnetbtc/reproduction/results/phase32_speech.txt').read_text().strip()
spans = [(496, 507), (556, 608), (760, 807), (919, 1047), (1118, 1353), (1442, 1539)]
zero = ''.join(speech[a:b] for a, b in spans)
blue_spans_complement = []  # blue = speech[479:] minus zero spans
blue = ''
off = 479
for a, b in spans:
    blue += speech[off:a]
    off = b
blue += speech[off:]
assert len(zero) == 570 and len(blue) == 490

# EBCDIC lowercase: a-i 81-89, j-r 91-99, s-z A2-A9
ZONE = {}
LOW = {}
for i, c in enumerate('abcdefghi'):
    ZONE[c], LOW[c] = 8, i + 1
for i, c in enumerate('jklmnopqr'):
    ZONE[c], LOW[c] = 9, i + 1
for i, c in enumerate('stuvwxyz'):
    ZONE[c], LOW[c] = 0xA, i + 2

def zonepop(s):
    c = Counter(ZONE[ch] for ch in s)
    return c[8], c[9], c[0xA]

fe = speech[1118:1191]
print('zone populations: FE block %s  blue %s  zero %s' %
      (zonepop(fe), zonepop(blue), zonepop(zero)))

# forbidden A1: FAED digit 1 paired with zone-A speech char
fa_d = [ord(c) - 96 for c in FAED]
forb_full = sum(1 for d, s in zip(fa_d, zero) if d == 1 and ZONE[s] == 0xA)
fe_fa = fa_d[238:311]
forb_fe = sum(1 for d, s in zip(fe_fa, fe) if d == 1 and ZONE[s] == 0xA)
print('FE block: FAED digit-1 count %d, forbidden A1 %d; full FAED forbidden A1: %d'
      % (fe_fa.count(1), forb_fe, forb_full))

# ---- test 2 replication: G2 drift over the 10 predicted blocks ----
bounds = [0, 11, 34, 63, 110, 171, 238, 311, 390, 473, 570]

def g2(s, bnds):
    n = len(s)
    tot = Counter(s)
    g = 0.0
    for i in range(len(bnds) - 1):
        blk = s[bnds[i]:bnds[i + 1]]
        m = len(blk)
        c = Counter(blk)
        for L, obs in c.items():
            exp = tot[L] * m / n
            if obs:
                g += 2 * obs * math.log(obs / exp)
    return g

obs = g2(FAED, bounds)
rots = []
for k in range(570):
    rb = [(b + k) % 570 for b in bounds[:-1]]
    rb = sorted(rb)
    rb.append(rb[0] + 570)
    s2 = FAED + FAED
    rots.append(g2(s2[rb[0]:rb[-1]], [b - rb[0] for b in rb]))
ge = sum(1 for r in rots if r >= obs)
import statistics
print('G2 observed %.4f; circular-control median %.4f; %d/570 >= observed'
      % (obs, statistics.median(rots), ge))

# ---- NEW: zone-stripped-EBCDIC cryptogram DP on FAED ----
CLASSES = {d: [c for c in 'abcdefghijklmnopqrstuvwxyz' if LOW[c] == d] for d in range(1, 10)}
print('\nEBCDIC low-nibble classes:', {d: ''.join(v) for d, v in CLASSES.items()})

def load_words(path, minlen=3):
    out = set()
    for w in Path(path).read_text(errors='ignore').split():
        w = w.strip().lower()
        if w.isascii() and w.isalpha() and len(w) >= minlen:
            out.add(w)
    return out

def dp_reach(digs, words_by_code, allow_single=('a', 'i')):
    n = len(digs)
    reach = [False] * (n + 1)
    reach[0] = True
    best = 0
    for i in range(n):
        if not reach[i]:
            continue
        best = max(best, i)
        # single letters a/i (digit 1 covers a; 9 covers i)
        for L in allow_single:
            if LOW[L] == digs[i]:
                reach[i + 1] = True
        for ln in range(2, 21):
            if i + ln > n:
                break
            code = tuple(digs[i:i + ln])
            if code in words_by_code:
                reach[i + ln] = True
    return (n if reach[n] else best), reach[n]

def index_words(words):
    by_code = {}
    for w in words:
        code = tuple(LOW[c] for c in w)
        by_code.setdefault(code, []).append(w)
    return by_code

for tag, path in (('english', '/usr/share/dict/words'),
                  ('dutch', str(ROOT / 'data/wordlists/dutch.txt'))):
    words = load_words(path)
    bc = index_words(words)
    for sname, s in (('FAED570', fa_d), ('FAEDrev', fa_d[::-1]),
                     ('DBBI91', [ord(c) - 96 for c in soup[:91]]),
                     ('payload60', [ord(c) - 96 for c in 'difhccgihaeeihggegebgehhehhfafdhffcdbfcccgfeggecdcifffgigeea']),
                     ('tail74', [ord(c) - 96 for c in soup[17:91]])):
        reach, full = dp_reach(s, bc)
        # 10 shuffle controls
        rnd = random.Random(42)
        ctl = []
        for _ in range(10):
            sh = list(s)
            rnd.shuffle(sh)
            r, f = dp_reach(sh, bc)
            ctl.append((r, f))
        cfull = sum(1 for _, f in ctl if f)
        cmax = max(r for r, _ in ctl)
        print(f'{tag} {sname}: reach {reach}/{len(s)} full={full} | controls: {cfull}/10 full, max reach {cmax}')
