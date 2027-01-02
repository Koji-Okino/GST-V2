"""Optional search only. Verification of all witnesses uses no numerical solver."""
from mix116 import *
from scipy.optimize import linprog,milp,Bounds,LinearConstraint
import numpy as np
pairs=list(combinations(range(n),2))
def load(tags,k,h=None,repeat=False):
    js=list(labs(tags,h,False));x=np.arange(len(js))
    A=np.array([[int(separates(j,a,b)) for j in js] for a,b in pairs],int)
    bound=np.array([k if repeat else min(k,sum((min(b or 10**9,h or 10**9)-a+1) for a,b in Q[j]['runs'] if h==None or a<=h)) for j in js])
    return js,A,bound

from adapt116 import strong
from fractions import Fraction
def build():
    out={}
    for tags in ['D','w','I','Dw','DI','wI','DwI']:
        for k in range(1,len(tags)+1+int('D'in tags)):
            js,A,U=load(tags,k)
            obj=np.ones(len(js))
            sol=milp(obj,integrality=1,bounds=Bounds(np.zeros(len(U)),U),constraints=LinearConstraint(A,k,np.inf),options={'mip_rel_gap':0})
            plan=[j for j,x in zip(js,sol.x) for _ in range(round(x))]
            p=dict(plan=plan)
            if k>=2:
                lp=linprog(obj,-A,-np.ones(len(A))*k,bounds=list(zip(np.zeros(len(U)),U)),method='highs')
                p['dual']=[[a,b,str(Fraction(float(-v)).limit_denominator(10000))] for (a,b),v in zip(pairs,lp.ineqlin.marginals) if v< -1e-7]
            out[tags+str(k)]=p
    for tags in ['w','I']:
        ids=strong(tags);E=constraints(ids)
        mat=np.array([[int(e>>q&1) for e in E] for q in ids])
        z=milp(-np.ones(len(E)),integrality=1,constraints=LinearConstraint(mat,0,1))
        out[tags+'1']['packing']=[list(maskids(e)) for e,x in zip(E,z.x) if x>.5]
    return out
if __name__=='__main__':
    limit_pc();z=build()
    print(json.dumps(z,indent=1))
