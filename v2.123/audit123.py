"""Targeted consistency checks for the v2.123 paper and the pool rotation."""
import json
import tempfile
from collections import Counter
from pathlib import Path
from game122 import Q, cut, finer, partition, limit_pc
from classify123 import allowed
from weights181 import C, query

ROOT=Path(__file__).resolve().parent

def check():
    I=set(range(81,122))
    missing={q for q in I if not any(finer(partition(q),cut(k)) for k in range(3,21))}
    assert missing=={82,83,87,96,99}
    assert [[r.bit_count() for r in partition(q)] for q in sorted(missing)]==[[23],[23],[21,2],[1,22],[2,21]]
    assert [r.bit_count() for r in partition(113)]==[7,13,3]
    assert partition(113)==partition(114)
    assert {q for q in I if Q[q]['answers'][21]!=Q[q]['answers'][22]}=={81,119,120,121}
    assert {q for q in I if max(x.bit_count() for x in partition(q))<=16}==allowed(I,0)
    print('PASS cut exceptions',sorted(missing),'and local partitions, including pair (21,22)')
    d=json.loads((ROOT/'data/repertoires123.json').read_bytes())
    for c in d['clauses']:
        a,b=c['pair']
        assert b==a+1
        assert c['types']==sorted(q for q in I if Q[q]['answers'][a]!=Q[q]['answers'][b])
    assert len(d['clauses'])==22
    boundary=[p for p in d['minimal_sets'] if not set(p)&{119,120,121}]
    assert Counter(map(len,boundary))=={18:28,19:92,20:80,21:16}
    assert all({81,118}<=set(p) for p in boundary)
    a,b=(d['reports'][x] for x in ('all','strong'))
    assert a['count']-b['count']==d['forced81']==13559040
    assert a['incidences']-b['incidences']==367991040
    assert b['count']-d['old_covered']==d['new_strong']==207470592
    e,f=(next(v['polynomial'] for v in t['components'] if 121 in v['types']) for t in (a,b))
    # In the reduced group 81 is now a free bit.
    assert len(e)==len(f)+1
    assert [x-y-z for x,y,z in zip(e,f+[0],[0]+f)]==[0,0,0,2,5,4,1,0,0,0]
    print('PASS all 22 adjacent witnesses, boundary polynomial, 216 minimal sets and scope totals')
    starts=json.loads((ROOT/'data/starts123.json').read_bytes())
    for q,extra in ((96,[113,114]),(99,[104,116,117])):
        p=set(starts['examples'][str(q)])
        assert p&{119,120,121} and all(p&set(c['types']) for c in d['clauses'])
        assert q in p and q not in allowed(p,2)
        assert all(x not in p and q in allowed(p|{x},2) for x in extra)
        print('PASS start',q,'cost 13 to 12 by any single addition from',extra)
    for name in ('TIMING181.md','PROOF_en.md','PROOF_ja.md','GST_v2.123_EN.tex'):
        s=(ROOT/name).read_text(encoding='utf-8').replace(' ','')
        assert r'(u-b)\bmod181' in s and r'(v-b)\bmod181' in s
        assert r'\bmod179' not in s
    print('PASS both endpoint residues in timing note, English and Japanese proofs and TeX')
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'pool.tsv'
        for b in range(181):
            v=(b+2)%181
            path.write_text(f'tail\thead\n{b}\t{v}\n{b}\t{v}\n',encoding='ascii')
            assert 16110*(query(path,b)-3*C)==C
    print('PASS all 181 starting leaves for the rotated singleton (0,2), including duplicate input')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    check()
