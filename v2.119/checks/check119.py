"""Negative controls and cross-file checks for GST v2.119."""
from pathlib import Path
import json,sys
from math import factorial
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from optimal119 import schedule,FORCED,PAIRS,IDS,number,support_polynomial
from mix116 import Q
from uniform119 import PALETTES,install
from weights173 import C,formula,label

ROOT=Path(__file__).resolve().parents[1]
def require_rejection(fn):
    try:fn()
    except (AssertionError,ValueError,StopIteration):return
    raise AssertionError('A deliberately corrupted case was accepted')

def main():
    rejected=0
    for args in ((0,0,0,0,0),(3,0,0,0,0),(3,4,1,1,1),(3,0,-1,3,3)):
        require_rejection(lambda:schedule(*args));rejected+=1
    def valid(x,k):
        assert sum(x.values())==17*k
        assert all(sum(x[q] for q in IDS if Q[q]['answers'][i]!=Q[q]['answers'][j])>=k
                   for i in range(42) for j in range(i+1,42))
    x=schedule(3,1,1,1,1);valid(x,3)
    for q in FORCED:
        y=x.copy();y[q]-=1;y[85]+=1
        require_rejection(lambda:valid(y,3));rejected+=1
    # Keep length fixed while violating only the final triple condition.
    y=x.copy();y[100]-=1;y[99]+=1
    require_rejection(lambda:valid(y,3));rejected+=1
    for p in range(14):
        for offset in range(17):
            save=PALETTES[p][:];PALETTES[p].pop(offset)
            try:
                assert any(all(Q[q]['answers'][i]==Q[q]['answers'][j] for q in PALETTES[p])
                           for i in range(42) for j in range(i+1,42))
                require_rejection(lambda:install(p));rejected+=1
            finally:PALETTES[p][:]=save
    # Check the 173-arm formula and both residue conventions directly.
    weights={}
    import csv
    for row in csv.DictReader((ROOT/'data/arcs.tsv').read_text(encoding='utf-8').splitlines(),delimiter='\t'):
        weights[int(row['tail']),int(row['head'])]=int(row['weight'])
    assert weights[0,2]*14706==C
    assert weights[172,1]!=weights[170,1]  # u=0,v=2,b=1 with mod 173 vs 171
    # For the inherited 171-arm i=2,j=3,d=1 bin, the wrong P gives a negative count.
    z=167;good=4*(167-z)+8*z*(167-(z-1))+8*167
    bad=4*(165-z)+8*z*(165-(z-1))+8*167
    assert good==2672 and bad==-8
    # Same specialization check at 173 arms, compared with the separately decoded table.
    bins=list(formula('interior',1))
    expected=16*169*factorial(168)//2**86
    assert bins[86]==expected and bins[86]>0
    # The table formulas and both complete stream encodings agree.
    a=json.loads((ROOT/'data/decoded173.json').read_bytes())
    b=json.loads((ROOT/'data/expanded173.json').read_bytes())
    assert a==b and a['size_bytes']==31754487553 and len(a['parts'])==20
    assert a['lines_excluding_header']==110670003
    assert a['parts'][0][0]==0 and a['parts'][-1][1]==172
    assert all(a['parts'][i][1]+1==a['parts'][i+1][0] for i in range(19))
    assert sum(x[2] for x in a['parts'])==a['size_bytes']
    assert a['sha256']=='7911723d9ac740b057a90fb9c72610c21b86444ba98438915518072c6c6baf8f'
    assert sum(support_polynomial(3))==number(3)==216
    en=(ROOT/'PROOF_en.md').read_text(encoding='utf-8');ja=(ROOT/'PROOF_ja.md').read_text(encoding='utf-8')
    assert 'P=f(169,d)' in en and 'mod173' in en and 'K(69)=2495' in en
    assert 'K(69)=2,495' in ja and '12,824' in ja
    print('PASS:',rejected,'deliberate invalid designs/repertoire deletions rejected; formula and residue controls; document and stream checks.')

if __name__=='__main__':main()
