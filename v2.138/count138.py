"""Exact tabulation by type and triangle. See the degree argument in PROOF_ja.md."""
from solve138 import *
def main():
    cap()
    with (D/'labels138.csv').open() as f:
        rr=csv.reader(f);next(rr);pairs=[tuple(map(int,r)) for r in rr]
    labels={v[:6]:v[6:] for v in pairs};rows=json.loads((D/'hist138.json').read_bytes());blocks=[]
    cnt=Counter();trades=set()
    for m in range(15):
        total=Counter()
        for r in range(1,34):
            n=33*m+r;z=Counter()
            for j,(out,y,S,L,J,Q) in enumerate(families(n)):
                for p in range(S+1):
                    for l in range(S+1-p):
                        w=S-p-l
                        if min(y,L+2*w+l,J+p,Q+p+l)<0:continue
                        key,term=signature(n,(j,p,l,w));h,g,c=labels[key]
                        z['total']+=1
                        if h<0:z['isolated']+=1;continue
                        cnt[h,g]+=int(m==11)
                        if g:trades.add(r)
                        a=term+c
                        assert a>=0
                        z['movable']+=1;z['monotone']+=a==0;z[str(h)+'_'+str(2*g)]+=1
                        z['sum_add']+=a
                        z['max_add']=max(z['max_add'],a);z['max_add_min_spare']=max(z['max_add_min_spare'],a+g)
                        if r==33:assert h==g==0 and a==2*max(0,p-(m+1))
            if n<=363:assert z==Counter({k:t for k,t in rows[n].items() if k!='N'})
            assert z['max_add']<=2*m+5 and z['max_add_min_spare']<=2*m+5
            assert (z['max_add']==2*m+5)==(r==7)
            assert (z['max_add_min_spare']==2*m+5)==(r==7)
            total+=z
        assert total['0_2']*2==31*m*m+89*m+56
        assert total['0_4']==4*m*m+12*m+6
        assert total['1_2']*2==3*m*m+9*m+4
        assert total['monotone']==342*m*m+834*m+532
        assert total['movable']==614*m*m+1477*m+925-34*(m==0)
        blocks.append(dict(m=m,**{k:total[k] for k in ('total','movable','monotone','0_2','0_4','1_2','sum_add')}))
    assert sum(1 for k in labels if k[0]==33 and k[-1]!=9)>0
    for (r,j,p,l,w,d),(h,g,c) in labels.items():
        if r==33 and d!=9:assert (h,g,c)==(0,0,-2*int(d>=1))
    assert sorted(trades)==[1,4,9,10,12,13,19,22,25,27,28]
    print('PASS 15 blocks. Tradeoff residues',sorted(trades))
    print('PASS counts, monotone law, sharp worst case, complete 33-multiple formula')
    put('counts138.json',dict(blocks=blocks,tradeoff_residues=sorted(trades),joint_types_at_m11={str(k):v for k,v in sorted(cnt.items())}))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
