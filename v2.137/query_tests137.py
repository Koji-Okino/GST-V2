import json
from restart137 import load,classify,plus,changes
from counts137 import query
from inherited.tickets133 import laws,ORDERS
from collections import Counter
from budget import cap
cap()
d=load('restart137.json');g=lambda x:tuple(x.get(o,0) for o in ORDERS)
e=[]
for n in range(1,80):
 xs=[g(x) for x in laws(n)]
 u=sum(not any(changes(x,n)) and any(changes(x,n+1)) for x in xs)
 m,r=divmod(n-1,33)
 c=load('counts137.json')['coefficients'][r]['up_only']
 if sum(a*m**i for i,a in enumerate(c))!=u:e.append((n,u))
print('up_only corrections',e)
assert e==[(1,0),(4,3),(7,7)]
for m in [1,2,3,10,10**9]:
 for x in d['component_1']:
  y=plus(x,d['shift'],m-1)
  assert classify(y)==11+33*m-sum(y)
print('PASS classifier on 75 translated cases through m=10^9')
for n in [7,40,73,106,139,172,175]:
 q=query(n)
 c=Counter(classify(g(x)) for x in laws(n))
 assert [c[i] for i in [0,1,2,3,4,'isolated']]==list(q.values())
 print(n,q)
