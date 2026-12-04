#!/usr/bin/env python3
import sys
d = sys.argv[1]
b1 = open(d+'/rickroll_blob1.txt').read().strip()
b2 = open(d+'/rickroll_blob2.txt').read().strip()
def bin2asc(b):
    n = len(b) - len(b) % 8
    return ''.join(chr(int(b[i:i+8],2)) for i in range(0, n, 8))
a2 = bin2asc(b2)
print('blob2 layer1 len', len(a2), 'charset', sorted(set(a2)))
print('blob2 layer1 full:', a2)
for name, s in [('fwd', a2), ('rev', a2[::-1])]:
    if set(s) <= {'0','1'}:
        print('layer2(%s) len %d mod8 %d:' % (name, len(s), len(s)%8), repr(bin2asc(s)))
# caesar check on blob1 string
cz = 'hjdwvwahqhkwrwghhfrusrwwqlkwfhuurfhkwhyrphu'
dec = ''.join(chr((ord(c)-97-3)%26+97) for c in cz)
print('\ncaesar-3 of blob1 segment:', dec, '| reversed:', dec[::-1])
# blob1's embedded tail region: original blob1 after the text segments?
a1 = bin2asc(b1)
# segments: a1 = [X][caesar][|HOW...] all reversed; isolate leading region of a1 (which is tail of reversed)
txt = a1[::-1]
i = txt.find('hjdwvw')
print('\nreversed-a1 prefix (before caesar seg), len %d:' % i, repr(txt[:i]))
pre = txt[:i]
if set(pre) <= {'0','1'}:
    for name, s in [('fwd', pre), ('rev', pre[::-1])]:
        print('embedded layer2(%s):' % name, repr(bin2asc(s)))
