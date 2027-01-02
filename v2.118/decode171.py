"""Separate decoder. Construct the labelled timing stream one arc at a time."""
from rectangles import ROOT,limit_pc
from pathlib import Path
from hashlib import sha256
from math import factorial
import csv,json,sys

def vector(v,n,c):
    if v=='-':return [0]*n
    x=0;w=[]
    for a in v.split(','):
        x+=int(a,36)*c;w.append(x)
    assert len(w)==n
    return w

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();lookup={};d=ROOT/'data'
    inp=d/'timing171_profiles.tsv';obj=json.loads((d/'pool171.json').read_bytes())
    assert sha256(inp.read_bytes()).hexdigest()==obj['compressed_sha256']
    for r in csv.DictReader(inp.read_text(encoding='ascii').splitlines(),delimiter='\t'):
        scale=int(r['gcd']);key=r['family'],int(r['span'])
        bins=vector(r['first_row'],85,scale);diag=vector(r['diagonal'],84,scale)
        slope=vector(r['slope_by_i'],83,scale);delta=vector(r['changes_at_i2'],83,scale)
        for i in range(2,86):
            b=diag[i-2]
            for j in range(i+1,87):
                bins.append(b)
                if j<86:b+=delta[j-3]+(i-2)*slope[j-3]
        assert len(bins)==3655 and min(bins)>=0 and key not in lookup
        lookup[key]=bins
    assert len(lookup)==673
    print('Decoded',sum(map(len,lookup.values())),'integers',flush=True)
    pairs=[(i,j) for i in range(1,86) for j in range(i+1,87)]
    suffix={k:[f'{i}\t{j}\t{x}\n'.encode('ascii') for (i,j),x in zip(pairs,bins)] for k,bins in lookup.items()}
    totals={k:(sum(b),sum(x>0 for x in b)) for k,b in lookup.items()}
    header=b'tail\thead\tintroduced\tremoved\tcount\n';h=sha256(header);size=len(header)
    C=factorial(170)//2**85;full=3*C;positive=0;lines=0;members=set()
    parts=[];part=sha256(header);size0=0
    for u in range(171):
        for v in range(171):
            if u==v or v==(u+1)%171:continue
            if u==0 or v==0:key=('incident',(v-u)%171)
            elif u<v:key=('forward',v-u)
            else:key=(('interior','single','double')[(u==170)+(v==1)],u-v)
            members.add(key)
            prefix=f'{u}\t{v}\t'.encode('ascii');chunk=prefix+prefix.join(suffix[key])
            part.update(chunk);h.update(chunk);size+=len(chunk);lines+=3655
            weight,nz=totals[key];full+=weight;positive+=nz
        if u%9==8:
            assert size-size0<27500000000
            parts.append([u-8,u,size-size0,part.hexdigest()])
            part=sha256();size0=size
    assert len(parts)==19
    assert members==lookup.keys() and full==int(obj['summary']['full'])
    assert positive==int(obj["summary"]["nonzero"]) and lines-positive==int(obj["zero"]) and lines==105625845
    result=dict(lines_excluding_header=lines,size_bytes=size,sha256=h.hexdigest(),parts=parts)
    if sys.argv[1:]==['--write']:(d/'decoded171.json').write_bytes((json.dumps(result,indent=2)+'\n').encode('ascii'))
    else:assert result==json.loads((d/'decoded171.json').read_bytes())==json.loads((d/'expanded171.json').read_bytes())
    print(result,flush=True)
if __name__=='__main__':main()
