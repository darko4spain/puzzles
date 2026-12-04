#!/usr/bin/env python3
import json, sys
msgs = json.load(open(sys.argv[1], encoding='utf-8'))['messages']
def txt(m):
    t = m.get('text','')
    if isinstance(t,list): return ''.join(x if isinstance(x,str) else x.get('text','') for x in t)
    return t or ''
blobs = {m['id']: txt(m) for m in msgs if m.get('id') in (25986, 25987, 25988)}
open(sys.argv[2] + '/rickroll_announce.txt','w').write(blobs[25986])
open(sys.argv[2] + '/rickroll_blob1.txt','w').write(blobs[25987])
open(sys.argv[2] + '/rickroll_blob2.txt','w').write(blobs[25988])
b1, b2 = blobs[25987], blobs[25988]
print('blob1 len', len(b1), '| blob2 len', len(b2), '| mod8:', len(b1)%8, len(b2)%8)
def bin2asc(b):
    return ''.join(chr(int(b[i:i+8],2)) for i in range(0, len(b)-len(b)%8, 8))
a1, a2 = bin2asc(b1), bin2asc(b2)
print('\nblob1 as ASCII:', repr(a1))
print('\nblob1 reversed:', repr(a1[::-1]))
print('\nblob2 as ASCII (first 120):', repr(a2[:120]))
# blob2 decodes to '0'/'1' chars -> second layer; creator: apply REVERSE to 2nd binary
if set(a2) <= {'0','1'}:
    layer2 = bin2asc(a2)
    print('\nblob2 layer2:', repr(layer2))
    print('blob2 layer2 reversed:', repr(layer2[::-1]))
    r = a2[::-1]
    layer2r = bin2asc(r)
    print('blob2 REVERSED then layer2:', repr(layer2r))
