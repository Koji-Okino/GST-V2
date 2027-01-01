from pathlib import Path
import sys,json,math
from inherited.tickets133 import families,ORDERS,CORE
U=(0,1,-1,0,-1,1,0);V=(0,0,-1,1,1,0,-1)
u=tuple(U[CORE.index(o)] if o in CORE else 0 for o in ORDERS)
v=tuple(V[CORE.index(o)] if o in CORE else 0 for o in ORDERS)
IP=ORDERS.index('ACBD');IW=ORDERS.index('ADCB')
def templates(n):
 out=[]
 for outside,y,S,L,M,R in families(n):
  z=(y,0,S,0,L+S,M,R+S)
  base=tuple(z[CORE.index(o)] if o in CORE else outside.count(o) for o in ORDERS)
  out.append(base)
 return out
def voltage(n,b):
 base=[templates(n+k) for k in range(b+1)];offset=[];vs=[]
 for layer in base:offset.append(len(vs));vs.extend(layer)
 adj=[[] for _ in vs];edges=[]
 for k in range(b):
  for i,x in enumerate(base[k]):
   for j,y in enumerate(base[k+1]):
    for o in range(24):
     diff=tuple(x[t]-y[t]+int(t==o) for t in range(24));a,c=diff[IP],diff[IW]
     if all(u[t]*a+v[t]*c==diff[t] for t in range(24)):
      ii,jj=offset[k]+i,offset[k+1]+j
      adj[ii].append((jj,a,c));adj[jj].append((ii,-a,-c));edges.append((ii,jj,a,c,o))
 potential={};components=[]
 for i in range(len(vs)):
  if i in potential:continue
  potential[i]=(0,0);todo=[i];members=[];cycles=[]
  while todo:
   z=todo.pop();members.append(z);p,w=potential[z]
   for j,a,c in adj[z]:
    q=(p+a,w+c)
    if j not in potential:potential[j]=q;todo.append(j)
    else:
     delta=(q[0]-potential[j][0],q[1]-potential[j][1])
     if delta!=(0,0):cycles.append(delta)
  cycles=sorted(set(cycles));rank=int(bool(cycles))
  gcd=0
  for a,c in cycles:
   for d,e in cycles:gcd=math.gcd(gcd,a*e-c*d)
  if gcd:rank=2
  components.append(dict(members=members,base_members=[j for j in members if j<len(base[0])],rank=rank,index=gcd,cycles=cycles))
 return dict(n=n,buffer=b,layer_sizes=list(map(len,base)),edges=edges,potential=potential,components=components)
