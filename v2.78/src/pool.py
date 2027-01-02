"""Shortest chains for any fixed pool on an odd unit-arm star (Python 3.10+)."""
import argparse
from boundary import profile as boundary_profile
from interior import profile as interior_profile
from span_weight import weight as interior_weight
from forward import profile as forward_profile
from start_weights import constants, family, removal_counts

def timing(k, u, v):
    """Introduction/removal counts after translating the prescribed start to 0."""
    kind, _ = family(k,u,v)
    if u>v>=1:
        if (v == 1) != (u == k-1):
            return boundary_profile(k, u-v)
        if v > 1 and u < k - 1:
            return interior_profile(k,u-v)
        m, c, _ = constants(k)
        return {(i,j): 2*c//m if i == 1 else 0
                for j in range(2,m+2) for i in range(1,j)}
    if 0<u<v:
        return forward_profile(k,v-u)
    if kind!='incident':
        raise ValueError('unclassified arc')
    removal = removal_counts(k,u,v)
    return {(i,j): removal[j-2] if i==1 else 0
            for j in range(2,k//2+2) for i in range(1,j)}

def query(k, start, tokens):
    _,c,_ = constants(k)
    if not 0 <= start < k:
        raise ValueError('invalid start')
    if len(tokens)==1 and tokens[0] in ('full','forward','backward','one_boundary','interior'):
        group=tokens[0]
        arcs={(u,v) for u in range(k) for v in range(k)
              if v not in (u,(u+1)%k) and
              (group=='full' or (group=='forward' and 0<u<v) or (group=='backward' and u>v>=1) or
               (group=='interior' and 2<=v<u<k-1) or
               (group=='one_boundary' and u>v>=1 and ((v==1) != (u==k-1))))}
    else:
        arcs=set()
        for token in tokens:
            u,v=map(int,token.split(','))
            family(k,u,v,start)
            arcs.add(((u-start)%k,(v-start)%k))
    total = 3 * c
    for u, v in arcs:
        if 2 <= v < u <= k-2:
            total += interior_weight(k, u-v)
        else:
            total += sum(timing(k, u, v).values())
    return total

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('arms',type=int)
    parser.add_argument('start',type=int)
    parser.add_argument('arcs',nargs='*',help='tail,head pairs, full, forward, backward, one_boundary, interior, or omit for empty')
    args=parser.parse_args()
    try:
        print(query(args.arms,args.start,args.arcs))
    except ValueError as exc:
        parser.error(str(exc))
