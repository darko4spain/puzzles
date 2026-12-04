#!/usr/bin/env python3
import json, sys
msgs = json.load(open(sys.argv[1], encoding='utf-8'))['messages']
def txt(m):
    t = m.get('text','')
    if isinstance(t,list): return ''.join(x if isinstance(x,str) else x.get('text','') for x in t)
    return t or ''
lo, hi = int(sys.argv[2]), int(sys.argv[3])
for m in msgs:
    i = m.get('id', -1)
    if lo <= i <= hi:
        extra = {k: m[k] for k in ('photo','file','media_type','forwarded_from','reply_to_message_id') if m.get(k)}
        print(i, m.get('date'), (m.get('from') or '?')[:20], '|', repr(txt(m))[:400], extra or '')
