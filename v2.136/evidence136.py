"""Validate the shape, cross-links and exact totals of recorded numerical evidence."""
from pathlib import Path
import json,re

def collect(root):
    names=('reconfigure136','second136','structure136','rank86','spans86','ray86','pool207','expanded207','decoded207','rotation136')
    return {k:json.loads((Path(root)/'data'/(k+'.json')).read_bytes()) for k in names}

def validate(e):
    rc=e['reconfigure136'];ss=e['second136'];st=e['structure136'];ray=e['ray86'];pool=e['pool207']
    assert rc['version']=='v2.136' and rc['author_side_only'] is True
    assert len(rc['rows'])==132 and [r['n'] for r in rc['rows']]==list(range(1,133))
    assert sum(r['states'] for r in rc['rows'])==72363
    assert (rc['rewrite_certificate_edges'],rc['serial_certificate_edges'])==(27870,1914)
    assert (ss['matched_laws'],ss['abstract_edges'],ss['affine_invariants'])==(72363,472,13)
    assert ss['imports_construction_code'] is False and ss['author_side_only'] is True
    assert st['type_totals']==[1,4,10,28,127,341] and st['sharp_threshold']==83
    assert len(st['uncovered_at_82'])==3 and st['induction_minima']==[21,4,11,22,9]
    assert len(e['rank86'])==7 and e['spans86']['total']==21763 and e['spans86']['mismatches']==0
    assert [r['arms'] for r in e['rank86']]==list(range(3107,3120,2))
    assert [r['candidate_rank'] for r in e['rank86']]==[87]*3+[86]*4
    for r in e['spans86']['rows']:assert r['direct_sha256']==r['moments_sha256']
    assert (ray['q'],ray['base'],ray['adjacentPairs'],ray['degreeBound'])==(85,1556,85,182)
    assert [x['pos'] for x in ray['quadrants']]==[[0,600],[1200,-182]]
    for q in ray['quadrants']:
        assert len(q['signs'])==2
        for s in q['signs']:
            assert s['neg']==0 and s['first'] is None and s['pos']+s['zero']==153181
    assert [s['edgeMin'] for s in ray['quadrants'][0]['signs']]==[85,86]
    a=ray['small'];assert a['signRows']==4788 and a['neg']==0 and a['fail']==[]
    assert a['zeroBase']==[0,0] and a['posBase']==[2394,2394]
    s=pool['summary'];assert (s['k'],s['nArcs'],s['profiles'],s['nBins'])==(207,42435,817,227281860)
    assert s['nonzero']==221522923 and pool['zero']==5758937
    assert pool['integerEntries']==4375852 and pool['affine_reconstruction_checked'] is True
    assert pool['decoder_report']=='decoded207.json' and pool['direct_stream_report']=='expanded207.json'
    assert pool['checks']['checkedArms']==207 and pool['checks']['distinctInteriorWeights207']==203
    assert e['expanded207']==e['decoded207']
    x=e['expanded207'];assert x['lines_excluding_header']==227281860 and len(x['parts'])==23
    assert re.fullmatch('[0-9a-f]{64}',x['sha256']) and x['size_bytes']==sum(p[2] for p in x['parts'])
    for i,p in enumerate(x['parts']):
        assert p[:2]==[9*i,9*i+8] and 0<p[2]<27500000000 and re.fullmatch('[0-9a-f]{64}',p[3])
    assert e['rotation136']==dict(arms=207,optional_arcs=42435,start_arc_pairs=8784045)
    return dict(laws=72363,affine_edges=472,newton_entries=612724,signed_rows=4788,
                timing_entries=4375852,labelled_bins=227281860,stream_parts=23,rotation_pairs=8784045)
