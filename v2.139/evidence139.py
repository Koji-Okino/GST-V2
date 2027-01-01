"""Audit the portable commands, selected inputs, support data and complete continuation reports."""
from budget import ROOT,cap,BUDGET
from hashlib import sha256
from math import comb
import json,re,csv
def load(f):return json.loads((ROOT/f).read_bytes())
def digest(f):return sha256((ROOT/f).read_bytes()).hexdigest()
stages='peaks139.py local139.py census139.py cuts139.py bfs139.py shapes139.py query139.py boundary139.py ray89.mjs pool213.mjs weights213.py rotation139.py expanded213.mjs decode213.py'.split()
def main():
    cap()
    for f in stages:
        stem=f.split('.')[0];js=f.endswith('mjs');a=load('checks/'+stem+'.json')
        args=(['node','--max-old-space-size=4096'] if js else ['python','-B','-X','utf8'])+[f]+([] if stem=='ray89' else ['--write'])
        assert a['argv']==args and a['exit_code']==0 and a['elapsed']>0
        assert a['stdout_sha256']==digest('checks/'+stem+'.log')
        assert 0<a['max_child_rss_so_far_bytes']<BUDGET
        inputs={f,'budget.py',*[p.relative_to(ROOT).as_posix() for p in (ROOT/'continuation').glob('*.*') if p.is_file()],*[p.relative_to(ROOT).as_posix() for p in (ROOT/'inherited').glob('*.py')]}
        assert a['inputs']=={k:digest(k) for k in inputs}
    src=load('SOURCE139.json')
    for a in src['inherited_files']:assert digest(a['destination'])==a['sha256']
    for f,a in src['adapted'].items():assert digest(f)==a['sha256']
    r=load('data/ray89.json');assert r==load('checks/ray89.log')
    assert [r[k] for k in ['q','base','adjacentPairs','degreeBound']]==[88,1610,88,188]
    assert [v['pos'] for v in r['quadrants']]==[[0,600],[1200,-188]]
    assert [s['edgeMin'] for s in r['quadrants'][0]['signs']]==[88,89]
    t=[s for q in r['quadrants'] for s in q['signs']]
    assert len(t)==4 and all(s['neg']==0 and s['first'] is None and s['pos']+s['zero']==comb(572,2) for s in t)
    assert [sum(s[k] for s in t) for k in ('pos','zero')]==[545490,107734]
    v=r['small'];assert v['signRows']==4788 and v['translated']==1519 and v['posBase']==[2394,2394] and not v['neg'] and not v['fail']
    a=load('data/spans89.json');assert a['total']==sum(v['spans'] for v in a['rows'])==22519
    assert all(v['direct_sha256']==v['moments_sha256'] for v in a['rows'])
    a=load('data/expanded213.json')
    assert a==load('data/decoded213.json') and a['lines_excluding_header']==254871753 and a['size_bytes']==94793403433
    assert a['sha256']=='7d5dc1cb70f83b87ea8ea5925c6715bd4d13a96019e949588dce295eb50958ce'
    parts=a['parts'];assert len(parts)==24 and sum(v[2] for v in parts)==a['size_bytes']
    assert max(v[2] for v in parts)==4071499045
    for i,(u,v,n,h) in enumerate(parts):
        assert (u,v)==(9*i,min(9*i+8,212)) and 0<n<BUDGET and re.fullmatch('[a-f0-9]{64}',h)
    for k in ['expanded','decode']:
        log=(ROOT/('checks/'+k+'213.log')).read_text()
        assert all(h in log for h in [a['sha256']]+[v[3] for v in parts])
    db=load('data/pool213.json')
    assert db['compressed_sha256']==digest('data/timing213_profiles.tsv')
    assert db['summary']['nonzero']==248592683 and db['zero']==6279070 and db['integerEntries']==4769311
    assert load('data/rotation139.json')['start_arc_pairs']==213*44943
    a=load('data/layers139.json');ex=load('data/examples139.json')
    assert len(ex)==10
    for s,x in ex.items():
        assert x['N']==min(row['N'] for row in a if row['supports'].get(s))
    assert sum(r['movable'] for r in a[1:])==load('data/local139.json')['movable']==327766
    assert load('data/shapes139.json')['size_history_classes']==59734
    print('PASS 14 generation receipts, inherited inputs, peak classes, rank signs and whole plus 24 part digests')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
