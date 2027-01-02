"""Adaptive or fixed identification on the 70 histories, with substitutions and erasures."""
from fixed116 import *
import argparse
def classify(seq,values,e,r):
    if values.count('?')>r:raise ValueError('Too many erasures')
    left=[g for g in classes if sum(v!='?' and v!=actual(g[0],k,c) for (k,c),v in zip(seq,values))<=e]
    if len(left)!=1:raise ValueError('No unique solution within the budget')
    return left[0]
def execute(e,r,s=None,fixed=False,repeat=False,bad=(),erase=(),tags='DwI',verbose=True):
    step=0
    def get(k,c,opts=()):
        nonlocal step
        step+=1
        if s is None:return input(f'{step}. {k}({c}) > ').replace(' ','')
        x=v=actual(s,k,c)
        if step in erase:v='?'
        if step in bad:
            v=next((a for a in opts if a!=x and a!='?'),None)
            if v is None:v=','.join(str(int(t)+1) for t in x.split(','))
        if verbose:print(f'{step}. {k}({c}) -> {v}',f'(true {x})' if v!=x else '')
        return v
    if fixed:
        seq=plan(tags,2*e+r+1,repeat)
        vals=[get(k,c) for k,c in seq]
        group=classify(seq,vals,e,r)
    else:
        which='DI' if tags=='DI' and (e,r)==(1,0) else f'{e},{r}' if tags=='DwI' else ''
        trees=read('trees116')
        if which not in trees:raise ValueError('No adaptive tree for this request')
        u=trees[which]['tree']
        while type(u)!=int:
            k,c,children=u
            v=get(k,c,children)
            if v=='?' and v not in children:raise ValueError('Too many erasures')
            u=children.get(v,children[next(iter(children))])
        group=classes[u]
    if s is not None:assert s in group
    if verbose:print('Possible s:',group,'queries:',step)
    return group,step
def test():
    trees=read('trees116');count=0
    for key,row in trees.items():
        e,r=(1,0) if key=='DI' else map(int,key.split(','))
        info=validate(row['tree'],e,r)
        assert json.loads(json.dumps(info))==row['info']
        assert info['max_depth']==5+3*e+r
        if key=='DI':assert set(info['nodes'])==set('DI')
        count+=info['expanded_paths']
        print(key,info)
    assert len(trees)==7
    for e,r in [(0,0),(0,1),(0,2),(0,3),(1,0),(1,1)]:
        for g in classes:
            for s in g:
                execute(e,r,s,True,False,[1] if e else [],list(range(2,2+r)),verbose=False)
    print('PASS',count,'adaptive path checks, 420 fixed simulations.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    limit_pc()
    p=argparse.ArgumentParser(description=__doc__)
    for a,default in [('errors',1),('erasures',0),('simulate',None)]:p.add_argument('--'+a,type=int,default=default)
    for a in ('fixed','repeat','test'):p.add_argument('--'+a,action='store_true')
    for a in ('bad','erase'):p.add_argument('--'+a,type=int,nargs='+',default=[])
    p.add_argument('--tags',choices=sizes,default='DwI')
    z=p.parse_args()
    if z.test:test();sys.exit()
    if not 0<=z.errors or z.erasures<0 or len(z.bad)>z.errors or len(z.erase)>z.erasures or set(z.bad)&set(z.erase):p.error('Invalid error or erasure budget')
    if z.simulate is not None and not any(z.simulate in g for g in classes):p.error('Choose a valid predecessor')
    if (z.bad or z.erase) and z.simulate is None:p.error('Use --simulate to inject errors')
    if z.repeat and not z.fixed:p.error('Use --fixed for repeated designs')
    try:execute(z.errors,z.erasures,z.simulate,z.fixed,z.repeat,z.bad,z.erase,z.tags)
    except ValueError as exc:p.error(str(exc))
