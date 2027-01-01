"""Initial boundary comparisons and a 207-arm summary; no persistence claim."""
from budget import ROOT,cap
from hashlib import sha256
import json,subprocess,sys
from continuation.direct_rows import direct
from continuation.exact_rows import errors
from continuation.rank56 import window,HEADER

def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    rows=[]
    for m in range(1553,1560):
        a=list(direct(m));b=list(errors(m));assert a==b and len(a)==2*m-3
        z=window(m,86)
        assert z[3:6]==((87,86,85) if m<1556 else (86,87,86))
        assert (z[-2]<0 if m<1556 else z[-2]>0)
        digest=sha256(''.join(f'{i}\t{x.numerator}\t{x.denominator}\n'
                            for i,x in enumerate(a,1)).encode('ascii')).hexdigest()
        rows.append(dict(spans=len(a),signed_digest=digest,**dict(zip(HEADER,z))))
        print('PASS boundary',z[:6],len(a),flush=True)
    assert sum(row['spans'] for row in rows)==21763
    pool=json.loads(subprocess.check_output(['node',str(ROOT/'continuation/summary207.mjs')],cwd=ROOT))
    zero=pool.pop('zero')
    report=dict(version='v2.136 initial study',boundary_candidate=3113,previous_rank=3077,
                increment=36,boundary_only=True,spans=21763,windows=rows,
                timing_summary=pool,zero=zero,full_stream_recomputed=False)
    raw=(json.dumps(report,indent=2)+'\n').encode('ascii');p=ROOT/'data/boundary136.json'
    if sys.argv[1:]:p.write_bytes(raw)
    else:assert p.read_bytes()==raw
    print('PASS 21763 direct/moment comparisons; candidate 3113; all-larger proof pending')
    print('PASS timing summary',pool['nArcs'],pool['profiles'],pool['nBins'],pool['nonzero'],zero)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
