"""Audit the tabulated thresholds, coefficient counts, endpoint rows and degree claims."""
import csv
from collections import Counter
from fractions import Fraction
from certificate import CORNERS, LARGE, OFFSET, ROOT, THRESHOLD
from runner import DEGREE

def records(name):
    with (ROOT/'data'/(name+'.tsv')).open(encoding='ascii', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def totals(rows):
    return tuple(sum(int(r[key]) for r in rows) for key in ('positive','zero'))

def audit():
    quadrant=records('quadrants')
    keys=[(int(r['a']),int(r['h']),r['sign'],int(r['t'])) for r in quadrant]
    assert keys==[(a,h,sign,t) for a,h in CORNERS for sign in '+-' for t in range(DEGREE+1)]
    assert all(sum(map(int,(r['positive'],r['zero'])))==DEGREE+1 for r in quadrant)
    assert totals(quadrant)==(83250,115666)
    translated=records('translated_rows')
    assert [(int(r['s']),r['sign']) for r in translated]==[(s,sign) for s in range(4,LARGE) for sign in '+-']
    for r in translated:
        s,base=map(int,(r['s'],r['base']))
        assert base==max(THRESHOLD,(s+OFFSET+1)//2)
        assert int(r['constant_sign'])==int(r['sign']=='+' or s!=2*base-OFFSET)
    assert totals(translated)==(3790721,7877)
    with (ROOT/'verification/endpoint_linear.tsv').open(encoding='ascii') as f:
        linear=list(csv.DictReader(f,delimiter='\t'))
    zero_rows=[r for r in translated if r['constant_sign']=='0']
    assert len(linear)==len(zero_rows)==381
    for r,v in zip(linear,zero_rows):
        assert (r['s'],r['base'],r['sign'],r['row_sha256'])==(v['s'],v['base'],v['sign'],v['sha256'])
        assert int(r['constant'])==0 and int(r['linear'])>0
    shift=records('shifted_gap')
    assert [(r['polynomial'],int(r['power'])) for r in shift]==[(p,i) for p,n in [('numerator',41),('denominator',45)] for i in range(n)]
    assert all(int(r['coefficient'])>0 for r in shift)
    assert [int(shift[i]['coefficient']) for i in (40,-1)]==[130023424,33554432]
    two=records('span_two')
    assert Counter((r['sign'],r['polynomial']) for r in two)=={
        ('+','numerator'):40,('+','denominator'):42,('-','numerator'):39,('-','denominator'):41}
    assert all(int(r['coefficient'])>0 for r in two)
    spacings=records('spacings')
    bases={r['quantity']:2*int(r['base'])+1 for r in spacings if r['order']=='0'}
    assert (len(bases),len(spacings))==(60,8806)
    assert all(int(r['coefficient'])>0 for r in spacings)
    assert [bases[f'g31-g{i}'] for i in range(1,31)]==[1149]*9+[
        1173,1205,1235,1267,1297,1329,1359,1389,1419,1449,1481,1511,1541,1569,1599,1629,1659,1689,1719,1747,1777]
    assert bases['g31']==1149 and all(bases[f'T{r}_{31-r}']==1149 for r in range(2,31))
    boundaries={int(r['arms']):r for r in records('boundaries')}
    for k,field,scale,low,high in [(1147,'E_endpoint_minus_abs_E2',12,-89,-88),
                                   (1149,'E_endpoint_minus_abs_E2',12,1237,1238),
                                   (1775,'g31_minus_g30',18,-3433,-3432),
                                   (1777,'g31_minus_g30',18,2599,2600)]:
        assert low<Fraction(boundaries[k][field])*10**scale<high
    print('Four 223 x 223 grids: 83,250 positive, 115,666 zero coefficients.')
    print('3,748 translated rows: 3,790,721 positive, 7,877 zero; 381 positive endpoint linear coefficients.')
    print('Reduced gap difference: 41/45 positive coefficients. Span two: 40/42 (+) and 39/41 (-).')
    print('60 spacing polynomials: all 8,806 coefficients positive; all crossing bases and four rational enclosures match.')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    audit()
