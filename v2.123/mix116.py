"""Finite query alphabets for the 70 histories of GST v2.115."""
from pathlib import Path
from itertools import combinations
from collections import Counter,defaultdict
from functools import lru_cache
from collision113 import model
from phase import DATA,limit_pc
import json,sys
def read(k):return json.loads((DATA/(k+'.json')).read_bytes())
classes=read('design115')['classes'];n=len(classes);ALL=(1<<n)-1
def maskids(x):
    while x:
        z=x&-x;yield z.bit_length()-1;x-=z
def first(x):return (x&-x).bit_length()-1
def parts():
    data=read('changes115')
    assert len(classes)==42 and all(g==classes for g in data['classes'].values())
    rows={u['s']:u for u in data['rows']}
    for kind,key in zip('DwI',['increment_exceptions','count_offsets','offsets']):
        updates=defaultdict(dict)
        for i,z in enumerate(classes):
            seq=rows[z[0]][key]
            assert all(rows[s][key]==seq for s in z)
            for c,*v in seq:updates[c][i]=tuple(v)
        vals={};U=sorted(updates);dd={}
        for j,c in enumerate(U):
            if kind=='D':vals=dict.fromkeys(range(n),(0,))
            vals.update(updates[c]);m=defaultdict(int)
            for i in range(n):m[vals[i]]|=1<<i
            if len(m)<=1:continue
            blocks=tuple(sorted(m.values()))
            l,u=model(c);x,y=model(c+1)
            base={'D':(y-x-u+l,),'w':(u-l+1,),'I':(l,u)}[kind]
            a=[','.join(str(t+b) for t,b in zip(vals[i],base)) for i in range(n)]
            entry=dd.setdefault(blocks,dict(kind=kind,c=c,answers=a,blocks=blocks,runs=[]))
            stop=c if kind=='D' else U[j+1]-1 if j+1<len(U) else None
            entry['runs'].append([c,stop])
        assert len(dd)==dict(D=37,w=44,I=41)[kind]
        yield from dd.values()
Q=list(parts())
def labs(tags='DwI',h=None,dedup=True):
    used=set()
    for j,z in enumerate(Q):
        if z['kind'] not in tags or h is not None and z['c']>h:continue
        if dedup and z['blocks'] in used:continue
        used.add(z['blocks']);yield j
def separates(q,i,j):return Q[q]['answers'][i]!=Q[q]['answers'][j]
def split(S,j):return tuple(t for z in Q[j]['blocks'] if (t:=z&S))
def columns(tags='DwI',h=None):return list(labs(tags,h))
if __name__=='__main__':
    limit_pc()
    print('Type-labelled partitions',len(Q),'unlabelled',len(columns()))
