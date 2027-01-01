"""Additional finite checks and optional comparison with the reviewed archive."""
from budget import ROOT,cap
from itertools import permutations,combinations
from collections import Counter
from hashlib import sha256
from zipfile import ZipFile
from pathlib import Path
import csv,json,argparse

def digest(b):return sha256(b).hexdigest()

def verify_catalogues():
    orders=[''.join(x) for x in permutations('ABCD')]
    def hits(o):
        pair=''.join(sorted(o[:2]))
        triple=''.join(sorted(o[:3]))
        return (int(o[0]=='A'), {'AC':2,'AB':3,'AD':4,'BC':4}[pair],
                5+int(triple=='ACD'))
    # Both counts have zero slack, so every used order must score at all three stages.
    usable=[o for o in orders if o[0] in 'AC' and ''.join(sorted(o[:2])) in
            ('AC','AB','AD','BC') and o[3] in 'BD']
    assert len(usable)==7
    def minimum(n):
        a=2*n//3
        b=max(j for j in range(n+1) if j+(j+1)//2+(j+2)//3<=n)
        target=(a,(a+1)//2,b,(b+1)//2,(b+2)//3,a,(a+1)//2)
        assert sum(target[:2])==sum(target[2:5])==sum(target[5:])==n
        def visit(k,left,used):
            if k==len(usable):
                if not any(left):yield frozenset(used)
                return
            o=usable[k]; ix=hits(o)
            for m in range(min(left[j] for j in ix)+1):
                z=list(left)
                for j in ix:z[j]-=m
                if any(z[j] and all(j not in hits(t) for t in usable[k+1:]) for j in range(7)):continue
                yield from visit(k+1,z,used+([o] if m else []))
        solutions=list(visit(0,target,[]))
        assert Counter(map(len,solutions))==({4:1,5:2} if n==8 else {5:3,6:3})
        return [x for x in solutions if len(x)==min(map(len,solutions))]
    f,g=minimum(8),minimum(33)
    sets=[frozenset(c) for c in combinations(orders,5)]
    A={s for s in sets if any(t<=s for t in f)}
    B={s for s in sets if any(t<=s for t in g)}
    assert (len(sets),len(A),len(B))==(42504,20,3)
    assert A&B=={frozenset('ABCD ACBD CABD CADB CBAD'.split())}
    print('PASS 42504 five-element sets, 20 at eight, 3 at 33, one common set')
    print('PASS unique common set',' '.join(sorted(next(iter(A&B)))))

def check_minima():
    with (ROOT/'data/templates133.csv').open(encoding='ascii',newline='') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==1081
    fields=['y','S','L','J','R0']
    delta=[9,2,5,9,4]
    for start,expect in [(14,(2,-1,0,2,0)),(25,(5,0,2,6,2)),(47,(11,1,5,11,4))]:
        points=[];counts=Counter()
        for t in rows:
            r=int(t['r']);m=(start+32-r)//33;n=33*m+r
            counts[n]+=1
            z=tuple(int(t[k])+m*d for k,d in zip(fields,delta))
            points.append(z)
            if start==25:assert z[1]>0 or int(t['h'])>=1
        assert set(counts)==set(range(start,start+33))
        assert tuple(min(v) for v in zip(*points))==expect
        print('PASS coordinate minima',start,start+32,expect)
    with (ROOT/'data/quasipolynomials133.csv').open(encoding='ascii') as f:
        lead={int(t['r']):int(t['c2']) for t in csv.DictReader(f) if t['support']=='all'}
    assert lead=={r:2*sum(int(x['r'])==r for x in rows) for r in range(1,34)}
    assert [r for r in lead if lead[r]==max(lead.values())]==[13] and lead[13]==682
    print('PASS unique maximum leading coefficient at residue 13')

def check_reviewed(path):
    v=json.loads((ROOT/'REVISION133b.json').read_bytes())
    old=v['reviewed_members']
    if path:
        assert digest(path.read_bytes())==v['reviewed_zip_sha256']
        with ZipFile(path) as z:
            assert z.testzip() is None and len(z.namelist())==len(old)==68
            assert {n:digest(z.read(n)) for n in z.namelist()}==old
        print('PASS reviewed archive identity and 68 members')
    files={p.relative_to(ROOT).as_posix():digest(p.read_bytes()) for p in ROOT.rglob('*')
           if p.is_file() and '__pycache__' not in p.parts}
    assert set(old)<=set(files)
    changed={n for n in old if old[n]!=files[n]}
    assert changed==set(v['changed']) and set(files)-set(old)==set(v['added'])
    assert len(old)-len(changed)==64
    print('PASS 64 unchanged members including the PDF, both proofs, metadata, code and data')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    ap=argparse.ArgumentParser()
    ap.add_argument('--reviewed-zip',type=Path)
    ap.add_argument('--study-zip',type=Path)
    args=ap.parse_args()
    verify_catalogues();check_minima()
    if args.study_zip:
        src=json.loads((ROOT/'INHERITED133.json').read_bytes())
        assert digest(args.study_zip.read_bytes())==src['archives']['init']['sha256']
        with ZipFile(args.study_zip) as z:
            early=json.loads(z.read('data/boundary133.json'))['timing_summary']
        now=json.loads((ROOT/'data/pool201.json').read_bytes())
        assert 'zero' not in now['summary'] and now['zero']==5268351
        assert early==dict(now['summary'],zero=now['zero'])
        print('PASS timing summary and relocated zero count')
    check_reviewed(args.reviewed_zip)
