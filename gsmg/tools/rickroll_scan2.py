#!/usr/bin/env python3
import json, sys, re
msgs = json.load(open(sys.argv[1], encoding='utf-8'))['messages']
def txt(m):
    t = m.get('text','')
    if isinstance(t,list): return ''.join(x if isinstance(x,str) else x.get('text','') for x in t)
    return t or ''
def links(m):
    out=[]
    t=m.get('text','')
    if isinstance(t,list):
        for x in t:
            if isinstance(x,dict) and x.get('type') in ('link','text_link'):
                out.append(x.get('href') or x.get('text'))
    return out
# 1) whole-archive hits on sharp tokens
sharp = re.compile(r'E3eGWaVP|dQw4w9WgXcQ|rick\s?roll|rickroll|astley|april\s?fool|ewout', re.I)
print('=== whole-archive sharp-token hits ===')
for m in msgs:
    s = txt(m)
    if sharp.search(s) or any(sharp.search(l or '') for l in links(m)):
        print(m.get('id'), m.get('date'), m.get('from'), repr(s)[:260], links(m) or '')
# 2) April 1-23 2019: attachments, media, forwarded, pastebin/youtube links
print('\n=== 2019-04-01..23: media/attachments/links ===')
for m in msgs:
    d = m.get('date','')[:10]
    if not ('2019-04-01' <= d <= '2019-04-23'): continue
    interesting = {}
    for k in ('photo','file','media_type','forwarded_from','sticker_emoji'):
        if m.get(k): interesting[k]=m[k]
    ls = [l for l in links(m) if l and re.search(r'pastebin|youtu|gsmg\.io|imgur|t\.me', l, re.I)]
    if interesting or ls:
        print(m.get('id'), m.get('date'), m.get('from'), interesting, ls, repr(txt(m))[:150])
