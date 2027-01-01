"""Check certificate contents and provenance in addition to the package manifest."""
from budget import ROOT,cap
from hashlib import sha256
import json,re,sys,unicodedata
def txt(f):return (ROOT/f).read_text(encoding='utf8')
def load(f):return json.loads(txt(f))
def digest(f):return sha256((ROOT/f).read_bytes()).hexdigest()
def moves():
    path=load('data/trap137.json')['path_to_empty'];orders=load('data/serial137.json')['orders']
    out=[]
    for x,y in zip(path,path[1:]):
        delta=[b-a for a,b in zip(x,y)]
        assert sum(map(abs,delta))==1
        out.append(('+' if 1 in delta else '-')+orders[delta.index(sum(delta))])
    assert len(out)==17
    return out
def printed(en,ja):
    want=moves()
    for src in (en.split('then remove the copies')[1].split('Its unshifted peak')[0],
                ja.split('\u6b21\u306e\u7d4c\u8def\u306f\u6700\u592711\u679a\u3067\u7a7a\u306b\u7740\u304f\u3002')[1].split('\u72b6\u614b\u5217\u3082')[0]):
        assert re.findall(r'[+-][ABCD]{4}',src)==want
    poly=load('data/counts137.json')['coefficients']
    def value(x,m):
        terms=x.replace('\\(','').replace('\\)','').replace(' ','').split('+')
        return sum((int(t.split('m')[0] or 1)*m**(2 if '^2' in t else 1)) if 'm' in t else int(t) for t in terms)
    for source,keys in [(en.split('## 5.')[1].split('## 6.')[0],['total','isolated','one']),(ja.split('**\u5b9a\u74063')[1].split('## 3.')[0],['isolated'])]:
        seen=[]
        for l in source.splitlines():
            if not re.match(r'^\| \d',l):continue
            r,*cells=l.strip('|').split('|');r=int(r);seen.append(r)
            assert len(cells)==len(keys)
            for k,entry in zip(keys,cells):
                a,b,c=poly[r-1][k]
                for m in (0,1,2):assert value(entry,m)==a+b*m+c*m*m
        assert seen==[row['r'] for row in poly if any(any(row[k]) for k in keys if k!='total')]
def streams(a,b):
    assert a==b and len(a['parts'])==24 and a['lines_excluding_header']==236215980
    assert a['size_bytes']==85891509189==sum(x[2] for x in a['parts'])
    assert a['sha256']=='f5656d6368d3012a67a8e1d48b9cffd8865c550676cfe1a20e4e5ea699bc3f90'
    for i,(lo,hi,n,h) in enumerate(a['parts']):
        assert lo==9*i and hi==min(9*i+8,208) and 0<n<27500000000 and re.fullmatch('[0-9a-f]{64}',h)
def ray(d):
    assert (d['q'],d['base'],d['degreeBound'],d['adjacentPairs'])==(86,1574,184,86)
    assert [r['pos'] for r in d['quadrants']]==[[0,600],[1200,-184]]
    signs=[x for r in d['quadrants'] for x in r['signs']]
    assert len(signs)==4 and [x['edgeMin'] for x in signs[:2]]==[86,87]
    assert all(x['neg']==0 and x['pos']+x['zero']==156520 for x in signs)
    assert sum(x['pos'] for x in signs)==522846
    z=d['small']
    assert z['neg']==0 and z['fail']==[] and z['translated']==1484 and z['posBase']==[2394,2394] and z['signRows']==4788
def record(r,stage):
    js=stage in ('expanded209','pool209','ray87')
    prefix=['node','--max-old-space-size=4096'] if js else ['python','-B','-X','utf8']
    expected=prefix+[stage+('.mjs' if js else '.py')]+([] if stage=='ray87' else ['--write'])
    assert r['argv']==expected,stage
    assert r['exit_code']==0 and r['elapsed']>0
    assert r['stdout_sha256']==digest('checks/'+stage+'.log')
    assert r['max_child_rss_so_far_bytes']<27500000000
    assert set(r['inputs'])=={'budget.py','inherited/raw136.py','inherited/tickets133.py',*('continuation/'+k for k in ['direct_rows.py','exact_rows.py','pc_limit.py','rank56.py','timing.mjs']),stage+('.mjs' if stage in ['expanded209','pool209','ray87'] else '.py')}
    for f,h in r['inputs'].items():assert digest(f)==h,f
def main():
    cap()
    for stage in ('serial137','restart137','counts137','check_serial137','rank87','ray87','pool209','weights209','rotation137','expanded209','decode209'):
        record(load('checks/'+stage+'.json'),stage)
    assert load('checks/ray87.log')==load('data/ray87.json')
    ray(load('data/ray87.json'))
    streams(load('data/expanded209.json'),load('data/decoded209.json'))
    for stage in ['expanded209','decode209']:
        assert all(h in txt('checks/'+stage+'.log') for h in [load('data/expanded209.json')['sha256']]+[row[3] for row in load('data/expanded209.json')['parts']])
    meta=load('metadata137.json')
    assert meta['title']==txt('PROOF_en.md').splitlines()[0][2:]+' \u2014 '+txt('PROOF_en.md').splitlines()[2][3:]
    assert meta['doi']=='10.5281/zenodo.24975268' and meta['publication_date']=='2026-12-09'
    assert meta['description'] in txt('ZENODO.txt') and ', '.join(meta['keywords']) in txt('ZENODO.txt')
    for f in ['PROOF_en.md','PROOF_ja.md','ZENODO.txt']:
        assert meta['doi'] in txt(f) and all(ref in txt(f) for ref in meta['references'])
    assert txt('REFERENCES.txt').strip()=='\n\n'.join(meta['references'])
    printed(txt('PROOF_en.md'),txt('PROOF_ja.md'))
    sec=load('data/second137.json')
    assert [sec[k] for k in ('trap_states','trap_candidate_moves','translated_trap_states','side_translations')]==[14,672,15,30]
    pdf=load('checks/pdf137.json')
    assert pdf['pages']==8 and pdf['moves']==moves() and pdf['sha256']==digest('GST_v2.137_EN.pdf') and pdf['source_sha256']==digest('PROOF_en.md')
    for row in load('SOURCE137.json')['inherited_files']:assert digest(row['destination'])==row['sha256']
    print('PASS 11 stage records, ray, both streams, 24 parts, printed operations, count tables, PDF record and metadata')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
