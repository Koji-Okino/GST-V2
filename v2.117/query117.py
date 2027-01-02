"""Mixed adaptive decoder with repeated readings, error and erasure injection."""
from plans117 import *
from uniform117 import play
import argparse,random
@lru_cache(1)
def plan(e):return load(e)
def guided(e,get):
    nodes=plan(e)
    i=len(nodes)-1
    z=(0,)*e+(ALL,)
    while i>=0:
        j,*kids=nodes[i];row=Q[j]
        current=sum(z)
        opts={row['answers'][first(b&current)]:b for b in row['blocks'] if b&current}
        v=get(j,list(opts))
        if v not in opts:v=next(iter(opts))
        b=opts[v];i=kids[list(opts).index(v)]
        z=tuple((x&b)|(y&~b) for x,y in zip(z,z[1:]+(0,)))
    assert sum(z)==1<<(-1-i)
    return -1-i
def execute(e,u,s=None,bad=(),erase=(),uniform=False,verbose=True):
    if e<0 or u<0 or any(x<=0 for x in list(bad)+list(erase)) or len(bad)>e or len(erase)>u or set(bad)&set(erase):raise ValueError('Bad budgets or fault positions')
    if s is not None and not any(s in g for g in classes):raise ValueError('Unknown predecessor')
    if s is None and (bad or erase):raise ValueError('Fault positions require a simulation')
    steps=erased=0
    def get(j,opts):
        nonlocal steps,erased
        t,c=Q[j]['kind'],Q[j]['c']
        while True:
            steps+=1
            if s is None:v=input(f'{steps}. {t}({c}) > ').replace(' ','')
            else:
                x=actual(s,t,c)
                v='?' if steps in erase else next((w for w in opts if w!=x),'other') if steps in bad else x
                if verbose:print(f'{steps}. {t}({c}) -> {v}',f'(true {x})' if v!=x else '')
            if v!='?':return v
            erased+=1
            if erased>u:raise ValueError('Too many erasures')
    fun=play if uniform or e>=len(read('plans117')) else guided
    k=fun(e,get)
    if s is not None:assert s in classes[k]
    if verbose:print('Possible s:',classes[k],'queries:',steps)
    return k,steps
def test():
    rng=random.Random(117);tests=0
    for e in [*range(7),8,12,25,50]:
        for g in classes:
            for s in g:
                for uniform in ([False,True] if e<len(read('plans117')) else [True]):
                    for u in [0,2]:
                        L=3*e+(9 if uniform else 5+int(e>=2))+u
                        idx=rng.sample(range(1,L+1),e+u)
                        _,cnt=execute(e,u,s,idx[:e],idx[e:],uniform,False)
                        assert cnt<=L
                        tests+=1
    print('Simulation checks',tests)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();p=argparse.ArgumentParser(description=__doc__)
    for a,d in [('simulate',None),('errors',2),('erasures',0)]:p.add_argument('--'+a,type=int,default=d)
    for a in ('bad','erase'):p.add_argument('--'+a,type=int,nargs='+',default=[])
    for a in ('uniform','test'):p.add_argument('--'+a,action='store_true')
    z=p.parse_args()
    if z.test:test()
    else:
        try:execute(z.errors,z.erasures,z.simulate,z.bad,z.erase,z.uniform)
        except ValueError as ex:p.error(str(ex))
