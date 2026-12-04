#!/usr/bin/env python3 -I
"""(a) Sliding 32-byte windows of base58(payload, I->J, drop O) as privkeys vs
prize/second (exact hash160 compare, selftest key=1).
(b) Monoalphabetic substitution hill-climb on payload256 / payload269(J) with
trigram+word objective, shuffle control. 60 restarts each.
Usage: payload_sub_climb.py <salphaseion-joined.txt>
"""
import sys, random, hashlib
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization

joined = open(sys.argv[1]).read().strip()
i1 = joined.index('abbabbababbaaaab')
rest = joined[i1+104:]
mid = rest[:rest.index('z')].upper()
def keyed_square(key):
    seen=[]
    for c in key+'ABCDEFGHIKLMNOPQRSTUVWXYZ':
        if c.isalpha() and c!='J' and c not in seen: seen.append(c)
    return seen
def bifid_dec(ct,key):
    sq=keyed_square(key); pos={c:(i//5,i%5) for i,c in enumerate(sq)}
    n=len(ct); s=[]
    for ch in ct:
        r,c=pos[ch]; s.extend((r,c))
    return ''.join(sq[s[i]*5+s[n+i]] for i in range(n))
pt=bifid_dec(mid,'DBIFHCEG')
payload=pt[1::2]
pj = payload.replace('I','J')
p269 = pj.replace('O','')
p256 = payload.replace('I','').replace('O','')

# ---------- (a) key windows ----------
B58='123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
def b58dec(s):
    n=0
    for c in s: n=n*58+B58.index(c)
    return n.to_bytes((n.bit_length()+7)//8,'big') if n else b''
blob = b58dec(p269)
def hash160(b): return hashlib.new('ripemd160', hashlib.sha256(b).digest()).digest()
N_ORDER = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
TARGET_H160 = {}
B58C='123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
def b58check_decode(addr):
    n=0
    for c in addr: n=n*58+B58C.index(c)
    raw=n.to_bytes(25,'big')
    return raw[1:21]
for a,lab in (('1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe','PRIZE'),
              ('17ucy1K9ZUAaoY6JVtM932W9jUp5LXfyHa','SECOND')):
    TARGET_H160[b58check_decode(a)] = lab
def check_key(kint, lab):
    if not (1 <= kint < N_ORDER): return False
    pub = ec.derive_private_key(kint, ec.SECP256K1()).public_key()
    for fmt in (serialization.PublicFormat.CompressedPoint, serialization.PublicFormat.UncompressedPoint):
        pb = pub.public_bytes(serialization.Encoding.X962, fmt)
        t = TARGET_H160.get(hash160(pb))
        if t:
            print(f'*** HIT {t} {lab} key={kint:064x}'); return True
    return False
# selftest: key=1 compressed h160 must equal known constant
assert hash160(ec.derive_private_key(1, ec.SECP256K1()).public_key().public_bytes(
    serialization.Encoding.X962, serialization.PublicFormat.CompressedPoint)).hex() \
    == '751e76e8199196d454941c45d1b3a323f1433bd6'
print('SELFTEST OK (key=1 h160)')
hits=0; n=0
cands = []
for off in range(len(blob)-31):
    w = blob[off:off+32]
    cands.append((f'win{off}', int.from_bytes(w,'big')))
    cands.append((f'win{off}.rev', int.from_bytes(w[::-1],'big')))
cands.append(('sha(blob)', int.from_bytes(hashlib.sha256(blob).digest(),'big')))
cands.append(('sha2(blob)', int.from_bytes(hashlib.sha256(hashlib.sha256(blob).digest()).digest(),'big')))
cands.append(('sha(p269)', int.from_bytes(hashlib.sha256(p269.encode()).digest(),'big')))
for lab,k in cands:
    n+=1; hits += check_key(k,lab)
print(f'(a) {n} window/hash keys checked, {hits} hits')

# ---------- (b) substitution hill-climb ----------
TRI = {'THE':8,'AND':5,'ING':5,'HER':4,'HAT':3,'HIS':3,'THA':3,'ERE':3,'FOR':3,
       'ENT':3,'ION':3,'TER':2,'WAS':2,'YOU':2,'ITH':2,'VER':2,'ALL':2,'WIT':2,
       'THI':2,'TIO':2,'NDE':1,'HAS':1,'NCE':1,'EDT':1,'TIS':1,'OFT':1,'STH':1,'MEN':1}
WORDS = ['PASSWORD','PRIVATE','YINYANG','MATRIX','PRIME','SEED','WARNING','FLOWER',
         'BITCOIN','KEY','THE','AND','YOU']
def tscore(t):
    s=0
    for g,w in TRI.items(): s += t.count(g)*w
    for w in WORDS:
        if len(w)>=5 and w in t: s += 50
        else: s += t.count(w)*(2 if len(w)==3 else 4)
    return s
EN_ORDER = 'ETAOINSHRDLCUMWFGYPBVKJXQZ'
def climb(ct, seed, iters=4000):
    rng = random.Random(seed)
    alpha = sorted(set(ct))
    # init: frequency-aligned mapping
    from collections import Counter
    freq = [c for c,_ in Counter(ct).most_common()]
    mapping = {}
    pool = [c for c in EN_ORDER]
    for i,c in enumerate(freq):
        mapping[c] = pool[i]
    best = ''.join(mapping[c] for c in ct); bs = tscore(best)
    cur_map = dict(mapping); cs = bs
    letters = list(cur_map.keys())
    for it in range(iters):
        a,b = rng.sample(letters,2)
        cur_map[a],cur_map[b] = cur_map[b],cur_map[a]
        t = ''.join(cur_map[c] for c in ct)
        s = tscore(t)
        if s >= cs:
            cs = s
            if s > bs: bs, best = s, t
        else:
            cur_map[a],cur_map[b] = cur_map[b],cur_map[a]
    return bs, best
def battery(ct, tag, restarts=40):
    bb, bt = -1, ''
    for r in range(restarts):
        s,t = climb(ct, r)
        if s > bb: bb, bt = s, t
    print(f'{tag}: best={bb}  {bt[:70]}')
    return bb
rng = random.Random(99)
for ct, tag in ((p256,'p256'), (p269,'p269(J)'), (p256[4:],'p256-body')):
    real = battery(ct, 'REAL '+tag)
    sh = list(ct); rng.shuffle(sh)
    ctrl = battery(''.join(sh), 'CTRL '+tag)
    print(f'  -> ratio {real/max(ctrl,1):.2f} (need >>1 for signal)')
