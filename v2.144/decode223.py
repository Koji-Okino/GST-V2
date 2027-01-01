"""Separate decoder. Construct the labelled timing stream one arc at a time."""
from budget import ROOT,limit_pc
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
    inp=d/'timing223_profiles.tsv';obj=json.loads((d/'pool223.json').read_bytes())
    assert sha256(inp.read_bytes()).hexdigest()==obj['compressed_sha256']
    for r in csv.DictReader(inp.read_text(encoding='ascii').splitlines(),delimiter='\t'):
        scale=int(r['gcd']);key=r['family'],int(r['span'])
        bins=vector(r['first_row'],111,scale);diag=vector(r['diagonal'],110,scale)
        slope=vector(r['slope_by_i'],109,scale);delta=vector(r['changes_at_i2'],109,scale)
        for i in range(2,112):
            b=diag[i-2]
            for j in range(i+1,113):
                bins.append(b)
                if j<112:b+=delta[j-3]+(i-2)*slope[j-3]
        assert len(bins)==6216 and min(bins)>=0 and key not in lookup
        lookup[key]=bins
    assert len(lookup)==881
    print('Decoded',sum(map(len,lookup.values())),'integers',flush=True)
    pairs=[(i,j) for i in range(1,112) for j in range(i+1,113)]
    suffix={k:[f'{i}\t{j}\t{x}\n'.encode('ascii') for (i,j),x in zip(pairs,bins)] for k,bins in lookup.items()}
    totals={k:(sum(b),sum(x>0 for x in b)) for k,b in lookup.items()}
    header=b'tail\thead\tintroduced\tremoved\tcount\n';h=sha256(header);size=len(header)
    C=factorial(222)//2**111;full=3*C;positive=0;lines=0;members=set()
    parts=[];part=sha256(header);size0=0;start0=0
    for u in range(223):
        for v in range(223):
            if u==v or v==(u+1)%223:continue
            if u==0 or v==0:key=('incident',(v-u)%223)
            elif u<v:key=('forward',v-u)
            else:key=(('interior','single','double')[(u==222)+(v==1)],u-v)
            members.add(key)
            prefix=f'{u}\t{v}\t'.encode('ascii');chunk=prefix+prefix.join(suffix[key])
            part.update(chunk);h.update(chunk);size+=len(chunk);lines+=6216
            weight,nz=totals[key];full+=weight;positive+=nz
        if u%9==8 or u==222:
            assert size-size0<27500000000
            parts.append([start0,u,size-size0,part.hexdigest()])
            part=sha256();size0=size;start0=u+1
    assert len(parts)==25
    assert members==lookup.keys() and full==int(obj['summary']['full'])
    assert positive==int(obj["summary"]["nonzero"]) and lines-positive==int(obj["zero"]) and lines==306343128
    result=dict(lines_excluding_header=lines,size_bytes=size,sha256=h.hexdigest(),parts=parts)
    if sys.argv[1:]==['--write']:(d/'decoded223.json').write_bytes((json.dumps(result,indent=2)+'\n').encode('ascii'))
    else:assert result==json.loads((d/'decoded223.json').read_bytes())==json.loads((d/'expanded223.json').read_bytes())
    print(result,flush=True)
if __name__=='__main__':main()
