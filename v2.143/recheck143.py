"""Second coefficient construction using convolution and exact radix packing."""
from budget import cap,ROOT
from math import comb
from hashlib import sha256
from collections import Counter
import json,sys
def load(n):return json.loads((ROOT/'data'/n).read_bytes())
def layers(j):
    tab=[{(0,0):1}]
    for k in range(1,j+1):
        w=Counter()
        for (a,b),v in tab[-1].items():
            for i,l,c in [(1,0,2),(0,1,4),(1,1,2),(0,2,3)]:
                if a+b+i+l<=j:w[a+i,b+l]+=c*v
        tab.append(w)
    return tab
def at(C,m):
    b=1;v=C[0]
    for i in range(1,len(C)):
        b=b*(m+1-i)//i;v+=C[i]*b
    return v
def shift(C,b):
    z=[comb(b,i) for i in range(len(C))]
    return [sum(x*y for x,y in zip(C[k:],z)) for k in range(len(C))]
def verify():
    groups=load('catalog141.json')['groups'];data=load('census143.json');tab=layers(len(data))
    all_forms=all_events=0;out=[];example=[];widths=[]
    for row in data:
        j=row['j'];m=j+1;V={}
        for y in range(m):
            for q in groups[0 if y==0 else 2 if y==j else 1]:
                C=tuple(sum(n*t.get((j-y-i-k,y+k),0) for i,k,n in q['terms']) for t in tab[:m])
                V.setdefault(C,(y,q['code']))
        seq=sorted(V,key=lambda x:x[::-1]);all_forms+=len(seq)
        assert len(seq)==row['forms']
        width=(max(max(v) for v in seq).bit_length()+m+7)//8
        fac=b''.join(comb(m,i).to_bytes(width,'little') for i in range(m+1))
        B=int.from_bytes(fac,'little')
        def packed(v):
            z=int.from_bytes(b''.join(x.to_bytes(width,'little') for x in v[::-1]),'little')
            s=(z*B).to_bytes((2*m)*width,'little')
            return [int.from_bytes(s[i*width:(i+1)*width],'little') for i in range(m-1,-1,-1)]
        a=[packed(v) for v in seq]
        sig=sha256(''.join(','.join(map(str,v))+'\n' for v in a).encode('ascii')).hexdigest()
        assert sig==row['translated_sha256']
        if j==12:
            e={V[v]:v for v in seq}
            for x in (14,15,21,22):
                lo=at(e[7,'10420'],x);hi=at(e[9,'10120'],x)
                example.append([x,lo,hi,hi-lo])
        for l,r,y,c,Y,C,v,flips,ties,end in row['events']:
            assert (y,c)==V[seq[l]] and (Y,C)==V[seq[r]] and v==2 and not ties
            diff=[q-p for p,q in zip(seq[l],seq[r])]
            d=[q-p for p,q in zip(a[l],a[r])]
            signs=[x>0 for x in d if x];assert sum(a!=b for a,b in zip(signs,signs[1:]))==2
            assert at(diff,m)>0 and at(diff,end)>0 and min(shift(diff,end))>=0
            if flips:
                f,g=flips
                assert m<f<g<=end and at(diff,f-1)>0>at(diff,f) and at(diff,g-1)<0<at(diff,g)
                widths.append((g-f,j,l,r,f,g))
            else:assert all(at(diff,k)>0 for k in range(m,end+1))
            all_events+=1
        out.append([j,len(seq),len(row['events']),sig])
        if j%16==0:print('through degree',j,all_forms,all_events,flush=True)
    print('degree 12',example);print('longest negative interval',max(widths))
    return dict(rows=out,degree12=example,longest=max(widths),events=all_events,forms=all_forms)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    dest=ROOT/'data/recheck143.json';raw=(json.dumps(verify(),indent=2)+'\n').encode()
    if sys.argv[1:]:dest.write_bytes(raw)
    else:assert raw==dest.read_bytes()
