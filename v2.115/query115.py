"""Walk a minimax tree on the known (354,1,0) fibre. Query values, not offsets."""
from phase import DATA,limit_pc,history,advance
from count_code import choose
from recover114 import prefix
import argparse,json
KEYS={'delta':'increment_exceptions','count':'count_offsets','interval':'offsets'}
def actual(h,kind,c):
    l,u=choose(*advance(*h,c),1)
    if kind=='interval':return f'{l},{u}'
    if kind=='count':return str(u-l+1)
    x,y=choose(*advance(*h,c+1),1)
    return str(y-x-u+l)
def walk(tree,kind,h=None,verbose=True):
    steps=0
    while 'c' in tree:
        c=tree['c']
        if h is None:
            a=input(f'{kind}, c={c} > ').replace(' ','')
        else:
            a=actual(h,kind,c)
            if verbose:print(f'{kind}, c={c} -> {a}')
        if a not in tree['branches']:raise ValueError('Answer inconsistent with remaining histories')
        tree=tree['branches'][a];steps+=1
    if verbose:print('Possible s:',tree['predecessors'],'queries:',steps)
    return tree['predecessors'],steps
def run():
    limit_pc()
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('kind',choices=KEYS,nargs='?',default='delta')
    g=ap.add_mutually_exclusive_group()
    g.add_argument('--simulate',type=int,metavar='S')
    g.add_argument('--test',action='store_true')
    args=ap.parse_args()
    A=json.loads((DATA/'design115.json').read_bytes())
    candidates={s:group for group in A['classes'] for s in group}
    if args.test:
        if not __debug__:raise RuntimeError('Enable assertions')
        for k,key in KEYS.items():
            z=A[key];worst=0;fixed={};lengths=[]
            for s,group in candidates.items():
                h=history(prefix(s,1003944))
                result,t=walk(z['adaptive']['tree'],k,h,False)
                assert result==group
                worst=max(t,worst)
                vec=tuple(actual(h,k,c) for c in z['fixed']['example'])
                assert fixed.setdefault(vec,group)==group
                if k=='delta':
                    assert ((actual(h,k,2),actual(h,k,2122))==('0','1'))==(485 in group)
            assert len(fixed)==42 and worst==z['adaptive']['minimum']
            print(k,'70 histories, 42 leaves, worst',worst,'fixed',len(z['fixed']['example']))
        return
    if args.simulate is not None and args.simulate not in candidates:
        ap.error('Choose a predecessor from the 70 candidates in full115.json')
    h=None if args.simulate is None else history(prefix(args.simulate,1003944))
    walk(A[KEYS[args.kind]]['adaptive']['tree'],args.kind,h)
if __name__=='__main__':run()
