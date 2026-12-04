#!/usr/bin/env python3
"""ROUND-45 — the complete paired representation (285 coupled records).
Prereg: analysis/notes-paired-round45-2026-12-02.md. No AES/passwords/keys.
Fresh decoder; pinned hashes re-verified."""
import collections, hashlib, math, os, random
random.seed(20261203)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda p: open(os.path.join(BASE, p)).read()
MID = R('data/testnetbtc/reproduction/results/faed.txt').strip().upper()
PIN = R('data/testnetbtc/reproduction/results/bifid_full.txt').strip()
assert hashlib.sha256(MID.lower().encode()).hexdigest().startswith('066191b4')
assert hashlib.sha256(PIN.encode()).hexdigest().startswith('0c5d984f')
H = 285

def sq_from(o):
    return o + ''.join(c for c in 'ABCDEFGHIKLMNOPQRSTUVWXYZ' if c not in o)

def records(sq25, text):
    """Return (E list, O list, idx list) for the 285 coupled records."""
    coord = {ch: (i // 5, i % 5, i) for i, ch in enumerate(sq25)}
    E, O, idx = [], [], []
    for k in range(H):
        r1, c1, i1 = coord[text[k]]
        r2, c2, i2 = coord[text[H + k]]
        E.append(sq25[5 * r1 + r2]); O.append(sq25[5 * c1 + c2]); idx.append((i1, i2))
    return E, O, idx

TRUE = 'DBIFHCEGA'
sqT = sq_from(TRUE)
E, O, IDX = records(sqT, MID)
# sanity: reassembling into full output matches pin
full = ''.join(a + b for a, b in zip(E, O))
print('certify: paired reassembly == pinned bifid_full.txt:', full == PIN)
print('header records 0-3: E(restricted)=%s  O(unrestricted)=%s'
      % (''.join(E[:4]), ''.join(O[:4])))

HEADER8 = ['DBIFGCEHA','DBIFHCEGA','DCGAHBEIF','DCHAGBEIF',
           'EBIFGCDHA','EBIFHCDGA','ECGAHBDIF','ECHAGBDIF']
def fo(s):
    seen=set(); out=[]
    for ch in s:
        if ch not in seen: seen.add(ch); out.append(ch)
    return ''.join(out)
freq=''.join(sorted(set('DBIBFBHCC'),key=lambda c:0))  # placeholder, real below
HEADdbbi = R('data/testnetbtc/reproduction/results/dbbi.txt').strip().upper()
GRAMMAR = [fo(HEADdbbi), fo(HEADdbbi)[::-1], fo(HEADdbbi[::-1]),
           ''.join(sorted(set(HEADdbbi), key=lambda c:(-HEADdbbi.count(c),c)))]

CKPTS = {253,256,237,285,479,484,490,497,570,3079,169,1225,472,963,1060}

# ---------- H3: restricted-class census + zeroing reconciliation ----------
cen = collections.Counter(E)
print('\nH3 restricted-class census (B,C,D,E):', dict(sorted(cen.items())))
print('  record total', H, '| after removing BTCSEED header (4 records):', H-4)
for x in 'BCDE':
    print('   zero class %s -> keep %d records' % (x, H-cen[x]),
          '(checkpoint!)' if (H-cen[x]) in CKPTS else '')
for a in range(4):
    for b in range(a+1,4):
        xa,xb='BCDE'[a],'BCDE'[b]; keep=H-cen[xa]-cen[xb]
        if keep in CKPTS: print('   zero {%s,%s} -> keep %d (checkpoint)'%(xa,xb,keep))
# also letter-level over the full 570 output
cen570 = collections.Counter(PIN)
print('  full-570 letter census top:', dict(cen570.most_common(6)))

# ---------- H1: row-partition bitstring + independence of the two row-bits ----------
def rowbits(sq25, text):
    row0 = set(sq25[:5][:]); # row0 letters are indices 0..4
    row0 = {sq25[i] for i in range(5)}
    return [0 if ch in row0 else 1 for ch in text], row0
bits, row0 = rowbits(sqT, MID)
# restricted symbol = (row_k, row_{285+k}); test independence via 2x2 chi-square
tab = collections.Counter((bits[k], bits[H+k]) for k in range(H))
n=H
r0=sum(v for (a,_),v in tab.items() if a==0); c0=sum(v for (_,b),v in tab.items() if b==0)
def chi2_2x2(tab,n,r0,c0):
    exp={(0,0):r0*c0/n,(0,1):r0*(n-c0)/n,(1,0):(n-r0)*c0/n,(1,1):(n-r0)*(n-c0)/n}
    return sum((tab.get(k,0)-exp[k])**2/exp[k] for k in exp)
chiT=chi2_2x2(tab,n,r0,c0)
# runs test on the 570-bit object
def runs(b):
    return 1+sum(1 for i in range(1,len(b)) if b[i]!=b[i-1])
print('\nH1 row-partition: row0 letters=%s | 570-bit ones=%d/%d'
      %(''.join(sorted(row0)&set('ABCDEFGHI') if False else sorted(row0)), sum(bits), len(bits)))
print('   two-half row-bit joint table %s  chi2(1df)=%.2f (crit 3.84)'%(dict(sorted(tab.items())),chiT))
print('   570-bit runs=%d (expect ~%.0f under independence)'%(runs(bits), 1+2*sum(bits)*(len(bits)-sum(bits))/len(bits)))

# ---------- H2: matrixsumlist index-sum of coupled cells ----------
s = [IDX[k][0]+IDX[k][1] for k in range(H)]
print('\nH2 index-sum list: total=%d'%sum(s), '(checkpoint)' if sum(s) in CKPTS else '',
      '| min=%d max=%d'%(min(s),max(s)))
# partial sums hitting checkpoints?
pref=0; hits=[]
for k,v in enumerate(s):
    pref+=v
    if pref in CKPTS: hits.append((k+1,pref))
print('   prefix-sum checkpoint hits:', hits[:10])
# coordinate-sum variant
rsum=sum(IDX[k][0]//5+IDX[k][1]//5 for k in range(H))
csum=sum(IDX[k][0]%5+IDX[k][1]%5 for k in range(H))
print('   row-coord total=%d  col-coord total=%d  (sum=%d)'%(rsum,csum,rsum+csum))

# ---------- H4: coupling I(E;O), with controls ----------
def mi(E,O):
    n=len(E); pe=collections.Counter(E); po=collections.Counter(O); pj=collections.Counter(zip(E,O))
    I=0.0
    for (a,b),v in pj.items():
        I+=v/n*math.log2((v/n)/((pe[a]/n)*(po[b]/n)))
    return I
def condO(E,O):
    # min over classes of H(O|E=x) in bits
    by=collections.defaultdict(collections.Counter)
    for a,b in zip(E,O): by[a][b]+=1
    out={}
    for a,cc in by.items():
        tot=sum(cc.values()); h=-sum(v/tot*math.log2(v/tot) for v in cc.values())
        out[a]=(tot,round(h,3))
    return out
IT=mi(E,O)
print('\nH4 coupling: I(E;O) true = %.4f bits'%IT)
print('   O|E class (count, H bits):', condO(E,O))
def stats_for(sq):
    e,o,_=records(sq,MID); return mi(e,o)
hdr_mis=[round(stats_for(sq_from(x)),4) for x in HEADER8]
gram_mis=[round(stats_for(sq_from(x)),4) for x in GRAMMAR]
print('   I(E;O) 8 header squares:', dict(zip(HEADER8,hdr_mis)))
print('   I(E;O) 4 grammar squares:', dict(zip([g for g in GRAMMAR],gram_mis)))
rand_mis=[]
letters='ABCDEFGHI'
for _ in range(200):
    o=''.join(random.sample(letters,9)); rand_mis.append(stats_for(sq_from(o)))
rank=sum(1 for m in rand_mis if m>=IT)
print('   I(E;O) 200 random squares: mean=%.4f max=%.4f ; true rank (>=): %d/200'
      %(sum(rand_mis)/200,max(rand_mis),rank))

# ---------- H2/H1 control: shuffled-FAED decoys under true square ----------
mids=list(MID); tot_ctrl=[]; chi_ctrl=[]
for _ in range(200):
    random.shuffle(mids); t=''.join(mids)
    e,o,idx=records(sqT,t)
    tot_ctrl.append(sum(idx[k][0]+idx[k][1] for k in range(H)))
    b=[0 if ch in row0 else 1 for ch in t]
    tb=collections.Counter((b[k],b[H+k]) for k in range(H))
    rr=sum(v for (a,_),v in tb.items() if a==0); cc=sum(v for (_,x),v in tb.items() if x==0)
    chi_ctrl.append(chi2_2x2(tb,H,rr,cc))
print('\nControls (200 shuffled FAED, true square): index-sum total mean=%.1f (true %d); '
      'row-bit chi2 mean=%.2f frac>=true=%.3f'
      %(sum(tot_ctrl)/200,sum(s),sum(chi_ctrl)/200,sum(1 for c in chi_ctrl if c>=chiT)/200))
print('\nDONE')
