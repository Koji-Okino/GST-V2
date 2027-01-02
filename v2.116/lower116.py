"""Check an adversarial lower-bound certificate using every partition, including coarsenings."""
from adapt116 import *
def weak(s,t,d):
    if (s|t).bit_count()<=1:return False
    if not d:return True
    if (s.bit_count()>=2 and d<=2) or (s and d==1):return True
    return (s|t).bit_count()>7**d
def build():
    failed=set()
    for err,depth in [(0,4),(1,7)]:
        q,h,oracle=adaptive('DwI',err,limit=depth)
        assert q==-2
        def lose(s,t,d):
            if weak(s,t,d) or (s,t,d) in failed:return
            assert oracle(s,t,d)==-2
            failed.add((s,t,d))
            for j in strongids:
                opts=[(s&b,(t&b)|(s&~b),d-1) for b in Q[j]['blocks'] if (s|t)&b]
                opts.sort(key=lambda a: (weak(*a),a in failed,a[0].bit_count()*d+a[1].bit_count()),reverse=True)
                for a in opts:
                    if weak(*a) or a in failed:break
                    if oracle(*a)==-2:
                        lose(*a);break
                else:raise AssertionError('no losing child')
        strongids=strong('DwI')
        lose(ALL if err else 0,0 if err else ALL,depth)
        oracle.cache_clear()
    return [list(x) for x in sorted(failed,key=lambda x:(x[2],x[0],x[1]))]
def check(cert):
    # A previously proved losing substate suffices. Compare only identical
    # or refined partitions, with the refinement map reconstructed afresh.
    proven=set()
    masks=list({tuple(sorted(sum(1<<i for i,x in enumerate(q['answers']) if x==v)
                              for v in set(q['answers']))) for q in Q})
    assert len(masks)==117
    rich=[p for p in masks if not any(p!=r and all(any(a&b==a for b in p) for a in r) for r in masks)]
    assert len(rich)==36 and all(any(all(any(a&b==a for b in p) for a in r) for r in rich) for p in masks)
    for s,t,d in cert:
        assert 1<=d<=7 and s>=0 and t>=0 and not (s&t) and (s|t)<=ALL and (s|t).bit_count()>1
        for P in rich:
            for b in P:
                a=(s&b,(t&b)|(s&~b),d-1)
                if weak(*a) or a in proven:break
            else:raise AssertionError((s,t,d,P))
        proven.add((s,t,d))
    assert (ALL,0,7) in proven and (0,ALL,4) in proven
    print('PASS losing states',len(proven),'disproving depths 4 and 7, tests',36*len(proven))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    limit_pc();p=DATA/'lower116.json'
    if sys.argv[1:]==['--write']:
        rows=build();check(rows);p.write_bytes((json.dumps(rows,separators=(',',':'))+'\n').encode('ascii'))
    else:check(read('lower116'))
