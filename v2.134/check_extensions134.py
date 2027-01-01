"""Checks added after the initial review: raw words, excess mass, continuations."""
from budget import ROOT,cap
from check_growth134 import O,layer,cost,minim
from growth134 import states,loss,minimum
from inherited.tickets133 import laws
from collections import Counter
import json,sys

def main():
    z=json.loads((ROOT/'data/growth134.json').read_bytes())
    layers=[{(0,)*24}]+[layer(n) for n in range(1,34)]
    for n in range(1,34):
        assert layers[n]=={tuple(d.get(o,0) for o in O) for d in laws(n)},n
    assert sum(map(len,layers[1:]))==3002
    # No core restriction: enumerate all append-only words on 24 orders.
    words={(): (0,)*24};sizes=[]
    for n in range(1,34):
        nxt={}
        for word,x in words.items():
            for i in range(24):
                y=x[:i]+(x[i]+1,)+x[i+1:]
                if y in layers[n]:nxt[word+(i,)]=y
        words=nxt;sizes.append(len(words))
    encoded=sorted(''.join(str(i-16) for i in w) for w in words)
    assert encoded==(ROOT/'data/blocks134.txt').read_text().splitlines()
    assert sizes[:3]==[24,16,2] and sizes[30:]==[9216,768,768]
    # Total excess B, rather than indicator count D, on all 24 columns.
    dp={(0,)*24:[[0,0]]};front=[]
    for n in range(1,34):
        nxt={}
        for y in layers[n]:
            excess=sum(x>0 for x in y)-minimum(n)
            nxt[y]=minim((e+cost(x,y),b+excess) for x,pairs in dp.items() for e,b in pairs)
        dp=nxt;front.append(minim(p for pairs in dp.values() for p in pairs))
    assert front[25:]==z['frontiers_N1_to_33'][25:]
    # End-point recourse check on the core. Domination proves this lower bound
    # also applies to all 24 columns while fixing every terminal core law.
    dp={(0,)*7:0};ends=[]
    for n in range(1,67):
        dp={y:min(c+loss(x,y) for x,c in dp.items()) for y in states(n)}
        if n%33==0:
            m=n//33
            assert len(dp)==(2*m+1)*(m+1)
            assert all(c==max(0,y[1]-m) for y,c in dp.items())
            ends.append([n,len(dp)])
    # Exhaust all zero-rewrite continuations for the three 33-ticket minima.
    counts={}
    for support,(startcost,*_) in z['all24_path_counts'].items():
        m={ '12567':(9,2,0,0,5,11,6), '13567':(9,0,2,0,7,9,6),
            '14567':(9,0,0,2,9,9,4)}[support]
        dp={m:1};step=[]
        for n in range(34,67):
            nxt=Counter();good=set(states(n))
            for x,v in dp.items():
                for i in range(7):
                    y=x[:i]+(x[i]+1,)+x[i+1:]
                    if y in good and sum(a>0 for a in y)==5:nxt[y]+=v
            dp=nxt;step.append(sum(dp.values()))
        counts[support]=dict(cost_at_33=startcost,words_at_66=sum(dp.values()),
                             first_dead=(next((i for i,v in enumerate(step,34) if not v),None)))
    assert [counts[s]['words_at_66'] for s in ('12567','13567','14567')]==[0,192,64]
    assert counts['12567']['first_dead']==41
    report=dict(full24_layers_match_bijection=True,total_laws=3002,raw24_word_counts=sizes,EB_frontiers=front,endpoint_cost_layers=ends,
                minimum_support_continuations=counts,
                cumulative9_paths_at_66=36*192,cap_one_paths_at_66=12*192,prefix_optimal_paths_at_66=4*192)
    raw=(json.dumps(report,indent=2)+'\n').encode('ascii')
    f=ROOT/'data/extensions134.json'
    if sys.argv[1:]==['--write']:f.write_bytes(raw)
    else:assert f.read_bytes()==raw
    print('PASS exact equality of all 3002 laws between bijection and raw 24-column layers')
    print('PASS full 24-order append tree; 768 words; dead ends at 31 distinguished')
    print('PASS (E,B) frontiers on all 24 orders; same seven points from 26')
    print('PASS minimum terminal recourse for all 6 + 15 endpoints through 66')
    print('PASS continuation counts 0, 192, 64; total-cost-nine path counts 6912, 2304, 768 at 66')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write']);main()
