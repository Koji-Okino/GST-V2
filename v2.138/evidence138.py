"""Cross-check the delivered evidence and publication fields using standard libraries."""
from budget import ROOT,cap,BUDGET
from hashlib import sha256
from math import comb
import json,re,csv
def read(f):return (ROOT/f).read_text(encoding='utf8')
def load(f):return json.loads(read(f))
def digest(f):return sha256((ROOT/f).read_bytes()).hexdigest()
stages='types138.py ceiling138.py solve138.py local138.py check138.py count138.py cells138.py witness138.py boundary138.py ray88.mjs pool211.mjs weights211.py rotation138.py expanded211.mjs decode211.py'.split()
def receipt(f,a):
    stem=f.split('.')[0];js=f.endswith('mjs')
    args=(['node','--max-old-space-size=4096'] if js else ['python','-B','-X','utf8'])+[f]+([] if stem=='ray88' else ['--write'])
    assert a['argv']==args and a['exit_code']==0 and a['elapsed']>0
    assert a['stdout_sha256']==digest('checks/'+stem+'.log')
    assert 0<a['max_child_rss_so_far_bytes']<BUDGET
    inputs={f,'budget.py',*[p.relative_to(ROOT).as_posix() for p in (ROOT/'continuation').glob('*.*') if p.is_file()],*[p.relative_to(ROOT).as_posix() for p in (ROOT/'inherited').glob('*.py')]}
    assert a['inputs']=={k:digest(k) for k in inputs}
def ray(r):
    assert [r[k] for k in ['q','base','adjacentPairs','degreeBound']]==[87,1592,87,186]
    assert [v['pos'] for v in r['quadrants']]==[[0,600],[1200,-186]]
    assert [s['edgeMin'] for s in r['quadrants'][0]['signs']]==[87,88]
    t=[s for q in r['quadrants'] for s in q['signs']]
    assert len(t)==4 and all(s['neg']==0 and s['first'] is None and s['pos']+s['zero']==comb(566,2) for s in t)
    assert [sum(s[k] for s in t) for k in ('pos','zero')]==[534108,105472]
    v=r['small']
    assert v['signRows']==4788 and v['translated']==1501 and v['posBase']==[2394,2394] and not v['neg'] and not v['fail']
def stream(a,b):
    assert a==b and a['lines_excluding_header']==245410935 and a['size_bytes']==90260361457
    assert a['sha256']=='c49ffa5724395548be71f2ac2c7c1ffe1d6296f39106cdc462abb18d1c033256'
    parts=a['parts'];assert len(parts)==24 and sum(v[2] for v in parts)==a['size_bytes']
    assert max(v[2] for v in parts)==3914078840
    for i,(u,v,n,h) in enumerate(parts):
        assert (u,v)==(9*i,min(9*i+8,210)) and 0<n<BUDGET and re.fullmatch('[a-f0-9]{64}',h)
    for k in ['expanded','decode']:
        log=read('checks/'+k+'211.log')
        assert all(h in log for h in [a['sha256']]+[v[3] for v in parts])
def main():
    cap()
    from ceiling138 import main as capped_search
    capped_search()
    edge=load('data/ceiling138.json')
    assert [(z['start'],z['ceiling'],z['comparisons'],z['finite']) for z in edge]==[(361,366,35015,7406),(362,367,276,276),(363,368,276,276)]
    for f in stages:receipt(f,load('checks/'+f.split('.')[0]+'.json'))
    src=load('SOURCE138.json')
    for r in src['inherited_files']:assert digest(r['destination'])==r['sha256']
    for f,h in src['initial_unchanged'].items():assert digest(f)==h
    for f,v in src['adapted'].items():assert digest(f)==v['current_sha256']
    r=load('data/ray88.json');ray(r);assert r==load('checks/ray88.log')
    a=load('data/spans88.json');assert a['total']==sum(v['spans'] for v in a['rows'])==22267
    assert all(v['direct_sha256']==v['moments_sha256'] for v in a['rows'])
    stream(load('data/expanded211.json'),load('data/decoded211.json'))
    db=load('data/pool211.json')
    assert db['compressed_sha256']==digest('data/timing211_profiles.tsv')
    assert db['summary']['nonzero']==239308579 and db['zero']==6102356 and db['integerEntries']==4635645
    assert load('data/rotation138.json')['start_arc_pairs']==211*44099
    en=read('PROOF_en.md');ja=read('PROOF_ja.md');z=read('ZENODO.txt');meta=load('metadata138.json')
    assert meta['title']==en.splitlines()[0][2:]+' — '+en.splitlines()[2][3:]==z.splitlines()[1]
    assert meta['description'] in z and ', '.join(meta['keywords']) in z
    assert meta['doi']==src['doi']=='10.5281/zenodo.24975330'
    assert meta['version']==src['version']=='v2.138' and meta['publication_date']==src['date']=='2026-12-09'
    assert meta['creators']==[{'name':'Okino, Koji','affiliation':'SD Lab LLC','orcid':'0009-0003-9273-9813'}]
    refs=read('REFERENCES.txt').strip();assert refs=='\n\n'.join(meta['references'])
    for s in (en,ja,z):assert s.strip().endswith(refs) and meta['doi'] in s
    for s in (en,ja):
        for v in ['6,828,342','534,108','105,472','1,501','90,260,361,457','245,410,935','21/614','171/307','1105','2623','1610','361,815']:assert v in s,v
    pdf=load('checks/pdf138.json');deliv=load('checks/pdf_delivery138.json')
    assert pdf['sha256']==digest('GST_v2.138_EN.pdf')==deliv['delivered'] and pdf['pages']==len(deliv['matched_pages'])==9
    assert pdf['pdf_title']==meta['title'] and pdf['source_sha256']==digest('PROOF_en.md')
    assert pdf['moves']==[load('data/examples138.json')[i]['operations'] for i in (0,4)]
    assert re.findall(r'[+-][ABCD]{4}(?![A-Z])',en.split('The path from [1] below')[1])==sum(pdf['moves'],[])
    print('PASS 15 receipts, sources, rank signs, two complete timing reports, publication fields and archived PDF')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
