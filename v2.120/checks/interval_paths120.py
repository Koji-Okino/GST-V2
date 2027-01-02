"""Exercise the global decoder on every reachable single-substitution input.
The extra two-error pass uses repertoire 3. Run separately from the main launcher.
"""
import sys
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from play120 import play,Q,horizon,limit_pc,PALETTES

def all_replies(e,ps):
    counts=Counter()
    for p in ps:
        for target in range(42):
            todo=[()]
            while todo:
                edits=todo.pop()
                last=edits[-1][0] if edits else 0
                faults=dict(edits)
                i=0
                def read(q,alphabet):
                    nonlocal i
                    i+=1
                    assert q in PALETTES[p] and (i>1 or q==91)
                    truth=Q[q]['answers'][target]
                    if i>last and len(edits)<e:
                        for symbol in alphabet:
                            if symbol!=truth:todo.append(edits+((i,symbol),))
                    result=faults.get(i,truth)
                    assert result in alphabet and (result==truth)==(i not in faults)
                    return result
                found,steps=play(p,e,0,read)
                assert last<=i==steps<=horizon(e) and found==target
                counts[len(edits)]+=1
    print('e',e,'repertoires',list(ps),'traces by actual substitutions',dict(sorted(counts.items())),'total',sum(counts.values()),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    all_replies(0,range(14))
    all_replies(1,range(14))
    if '--two' in sys.argv:all_replies(2,[3])

