"""Round-22: test the certified 14x14 grid against Yin-Yang logic-puzzle rules.
Reproduce ChatGPT's counts (claims: 17 black regions, 19 white regions,
10 all-black 2x2, 10 all-white 2x2). Zero free parameters beyond binarization,
both obvious binarizations reported."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
klass = (ROOT / 'work/grid14_klass.txt').read_text().split()
assert len(klass) == 196
def analyze(name, is_black):
    g = [is_black(klass[r*14+c]) for r in range(14) for c in range(14)]
    seen = [False]*196
    def regions(val):
        n = 0
        for s in range(196):
            if seen[s] or g[s] != val: continue
            n += 1; st=[s]; seen[s]=True
            while st:
                u=st.pop(); r,c=divmod(u,14)
                for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                    rr,cc=r+dr,c+dc
                    if 0<=rr<14 and 0<=cc<14:
                        v=rr*14+cc
                        if not seen[v] and g[v]==val: seen[v]=True; st.append(v)
        return n
    nb = regions(True)
    for i in range(196): seen[i] = False
    nw = regions(False)
    b22=w22=0
    for r in range(13):
        for c in range(13):
            q=[g[r*14+c],g[r*14+c+1],g[(r+1)*14+c],g[(r+1)*14+c+1]]
            if all(q): b22+=1
            if not any(q): w22+=1
    print(f'{name}: black cells {sum(g)}, black regions {nb}, white regions {nw}, all-black 2x2 {b22}, all-white 2x2 {w22}')
analyze('black-vs-rest        ', lambda k: k=='black')
analyze('dark{black,blue}     ', lambda k: k in ('black','blue'))
analyze('nonwhite{bk,bl,ye,fe}', lambda k: k!='white')
