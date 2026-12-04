#!/usr/bin/env python3
"""Scan AppleLamps Telegram archive for the April 2019 rickroll puzzle. Path passed as arg."""
import json, sys, re
path = sys.argv[1]
data = json.load(open(path, encoding='utf-8'))
msgs = data.get('messages', data if isinstance(data, list) else [])
print('name:', data.get('name'), '| type:', data.get('type'), '| messages:', len(msgs))
def txt(m):
    t = m.get('text', '')
    if isinstance(t, list):
        return ''.join(x if isinstance(x, str) else x.get('text', '') for x in t)
    return t or ''
def ents(m):
    out = []
    t = m.get('text', '')
    if isinstance(t, list):
        for x in t:
            if isinstance(x, dict):
                out.append((x.get('type'), x.get('text', ''), x.get('href', '')))
    return out
first, last = msgs[0], msgs[-1]
print('first:', first.get('date'), '| last:', last.get('date'))
# window: 2019-03-25 .. 2019-04-30
win = [m for m in msgs if '2019-03-25' <= m.get('date', '')[:10] <= '2019-04-30']
print('window 2019-03-25..04-30:', len(win), 'messages')
pats = re.compile(r'E3eGWaVP|ewout|rick ?roll|rick astley|april fool|dQw4w9WgXcQ|pastebin|puzzle|prize|eth|solve', re.I)
hits = [m for m in win if pats.search(txt(m)) or any(pats.search(h or '') for _,_,h in ents(m))]
print('keyword hits in window:', len(hits))
for m in hits:
    print('---', m.get('id'), m.get('date'), m.get('from'), repr(txt(m))[:300])
    for e in ents(m):
        if e[0] in ('link','text_link'): print('      link:', e[1], e[2])
