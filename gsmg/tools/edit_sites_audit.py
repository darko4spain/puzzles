"""Round-16 task 2: Architect edit-operation sites vs the ordered poster prime schedule."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
speech = (ROOT/'data/testnetbtc/reproduction/results/phase32_speech.txt').read_text().strip()
assert len(speech) == 1539

def isprime(n):
    if n < 2: return False
    return all(n % d for d in range(2, int(n**0.5)+1))

# edit sites identifiable regardless of film-transcript variant:
# substitutions/insertions the creator made (film -> puzzle)
tokens = ['thispuzzle','sedulously','mequiteright','youyouhavent','hopefully',
          'primebasics','twentythreeciphers','sixteenencryptions',
          'sevenintertwinedpasswords','privatekey','bruteforcing','willpower',
          'entireness','yourselfself','ciaobella','wiseman','hundredfourty','gsmg']
offs = {}
for t in tokens:
    i = speech.find(t)
    offs[t] = i
    all_occ = []
    j = i
    while j != -1:
        all_occ.append(j); j = speech.find(t, j+1)
    print('%-26s off %5d  prime:%-5s  all:%s' % (t, i, isprime(i) if i>=0 else '-', all_occ))

# 25-block tiling boundaries from the poster schedule (colours in spiral order, primes 2..97)
klass = (ROOT/'work/grid14_klass.txt').read_text().split()
def spiral(n=14):
    top,bottom,left,right = 0,n-1,0,n-1; order=[]
    while top<=bottom and left<=right:
        for r in range(top,bottom+1): order.append((r,left))
        left+=1
        for c in range(left,right+1): order.append((bottom,c))
        bottom-=1
        if left<=right:
            for r in range(bottom,top-1,-1): order.append((r,right))
            right-=1
        if top<=bottom:
            for c in range(right,left-1,-1): order.append((top,c))
            top+=1
    return order
sched = [klass[r*14+c] for r,c in spiral() if klass[r*14+c] in ('blue','yellow','fefe')]
def primes(n):
    out,k = [],2
    while len(out)<n:
        if all(k%d for d in range(2,int(k**0.5)+1)): out.append(k)
        k+=1
    return out
P25 = primes(25)
bounds = [479]
for p in P25: bounds.append(bounds[-1]+p)
print('\nblock boundaries:', bounds)
hits = [(t,o) for t,o in offs.items() if o in bounds]
print('edit sites ON a tiling boundary:', hits)
near = [(t,o,min(abs(o-b) for b in bounds)) for t,o in offs.items() if o >= 479]
print('distance to nearest boundary (sites >=479):')
for t,o,d in sorted(near, key=lambda x:x[2]): print('  %-26s off %4d  dist %d' % (t,o,d))
