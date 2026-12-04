#!/usr/bin/env python3 -I
"""Generate round-1 candidate passwords for the three unsolved GSMG blobs.

Hypothesis basis (see analysis/attack-plan.md): the SalPhaseIon decoded fragments
are instructions — matrixsumlist, enter, lastwordsbeforearchichoice, thispassword,
shabef(=sha256), 'our first hint is your last command' (first hint = HASHTHETEXT),
trailing 'shabef ans too' (= sha256 the answer too; the sweep already hashes every
candidate). Round 1 = the full combinatorial closure of those fragments plus the
matrix-sum readings and the puzzle's own prior passwords.

Usage: gen_candidates.py <salphaseion-joined.txt> <out.txt>
"""
import sys, itertools, hashlib

sal_joined = open(sys.argv[1]).read().strip()

MATRIX = """
0 0 1 1 0 1 0 0 1 0 1 1 0 0
1 1 1 1 0 0 1 1 1 0 1 0 1 1
1 1 0 1 1 1 0 1 0 0 1 0 0 1
0 1 1 0 1 0 0 0 0 1 1 1 0 1
0 1 1 0 0 0 1 1 0 0 0 1 1 0
1 0 0 1 1 0 0 0 1 0 0 0 1 1
1 0 0 1 1 1 0 0 0 1 0 0 0 0
1 1 1 0 0 0 0 0 0 0 1 0 0 0
0 0 0 1 1 1 0 1 1 1 1 1 0 1
1 1 1 1 1 1 0 0 1 1 0 0 0 1
1 1 0 1 0 0 0 0 0 1 1 0 1 1
1 1 1 1 0 0 1 0 1 0 1 1 0 0
0 1 0 1 1 1 0 1 0 0 0 1 1 0
0 1 1 0 1 1 0 1 1 0 1 0 1 1
""".strip()
rows = [[int(x) for x in line.split()] for line in MATRIX.split('\n')]
row_sums = [sum(r) for r in rows]
col_sums = [sum(c) for c in zip(*rows)]
total = sum(row_sums)

cands = set()

def add(*words):
    for w in words:
        if w:
            cands.add(w)
            cands.add(w.lower())
            cands.add(w.upper())

# --- decoded fragments and literal readings ---
frags = ['matrixsumlist', 'enter', 'lastwordsbeforearchichoice', 'thispassword',
         'shabef', 'anstoo', 'shabefanstoo', 'hashthetext',
         'ourfirsthintisyourlastcommand', 'yourlastcommand', 'lastcommand',
         'salphaseion', 'cosmicduality', 'SalPhaseIon', 'CosmicDuality']
add(*frags)

# --- matrix sum readings ---
def joins(nums):
    yield ''.join(str(n) for n in nums)
    yield ' '.join(str(n) for n in nums)
    yield ','.join(str(n) for n in nums)
    yield ''.join(f'{n:02d}' for n in nums)
    yield ''.join(format(n, 'x') for n in nums)
    yield ''.join(format(n, 'X') for n in nums)

for base in (row_sums, col_sums, row_sums + col_sums, col_sums + row_sums,
             list(reversed(row_sums)), list(reversed(col_sums))):
    for j in joins(base):
        add(j)
        add('matrixsumlist' + j)
add(str(total), f'matrixsumlist{total}')

# --- prior passwords / key strings of the puzzle (recursion family) ---
add('causality', 'theflowerblossomsthroughwhatseemstobeaconcretesurface',
    'jacquefresco', 'giveitjustonesecond', 'heisenbergsuncertaintyprinciple',
    'jacquefrescogiveitjustonesecondheisenbergsuncertaintyprinciple',
    'THEMATRIXHASYOU', 'thematrixhasyou',
    'GSMGIO5BTCPUZZLECHALLENGE1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe',
    '1GSMG1JC9wtdSwfwApgj2xcmJPAwx7prBe',
    'theseedisplanted', 'gsmg.io/theseedisplanted',
    'choiceisanillusioncreatedbetweenthosewithpowerandthosewithout',
    'averyspecialdessertiwroteitmyself',
    'causalitySafenetLunaHSM11110',
    'eb3efb5151e6255994711fe8f2264427ceeebf88109e1d7fad5b0a8b6d07e5bf',
    '1a57c572caf3cf722e41f5f9cf99ffacff06728a43032dd44c481c77d2ec30d5',
    '250f37726d6862939f723edc4f993fde9d33c6004aab4f2203d9ee489d61ce4c',
    '89727c598b9cd1cf8873f27cb7057f050645ddb6a7a157a110239ac0152f6a32')

# --- HASHTHETEXT applied to this page's own text ---
add(hashlib.sha256(sal_joined.encode()).hexdigest())

# --- Matrix-lore "last words before the Architect choice" guesses ---
add('hope', 'Hope', 'wewont', "wewon't", 'ciaobella', 'ciaobellao', 'CIAOBELLAO',
    'ifiwereyouiwouldhopethatwedontmeetagain', 'youhaventansweredmyquestion',
    'thedoortoyourright', 'thedoortoyourleft', 'thesource', 'returntothesource',
    'thereisnospoon', 'followthewhiterabbit', 'knockknockneo', 'wakeupneo',
    'iknowkungfu', 'freeyourmind', 'thereisnospoonneo', 'temetnosce', 'knowthyself',
    'theproblemischoice', 'choice', 'theanomaly', 'theprimeprogram', 'theone',
    'neo', 'trinity', 'morpheus', 'architect', 'thearchitect', 'oracle', 'theoracle',
    'persephone', 'merovingian', 'themerovingian', 'keymaker', 'thekeymaker',
    'sati', 'seraph', 'niobe', 'thetrainman', 'ramakandra', 'deusexmachina')

# --- pairwise/triple concatenations of the core fragments ---
core = ['matrixsumlist', 'enter', 'lastwordsbeforearchichoice', 'thispassword',
        'hashthetext', 'causality', 'thematrixhasyou', 'hope', 'ciaobellao']
for a, b in itertools.permutations(core, 2):
    add(a + b)
for a, b, c in itertools.permutations(core, 3):
    cands.add(a + b + c)

with open(sys.argv[2], 'w') as f:
    for c in sorted(cands):
        f.write(c + '\n')
print(f'{len(cands)} candidates; row_sums={row_sums} col_sums={col_sums} total={total}')
