"""Audit saved provenance, generation receipts and cross-file numerical identities."""
from budget import ROOT,cap,BUDGET
from hashlib import sha256
from pathlib import Path
from math import comb
import json,re

def read(name):return json.loads((ROOT/name).read_bytes())
def digest(name):return sha256((ROOT/name).read_bytes()).hexdigest()
def main():
    cap();source=read('SOURCE149.json')
    assert source['source_version']=='v2148c'
    assert (source['source_manifest_rows'],source['source_zip_members'])==(92,93)
    assert source['source_zip_sha256']=='ff584bafba0df204e1980ddabc1b06f48caf7bb23520703554fd412c0ff0fead'
    assert len(source['rows'])==23 and len({r['target'] for r in source['rows']})==23
    assert sum(r['kind']=='retained' for r in source['rows'])==11
    for r in source['rows']:
        assert digest(r['target'])==r['target_sha256']
        assert (r['source_sha256']==r['target_sha256'])==(r['kind']=='retained')
    print('PASS source map: 11 retained, 12 adapted; source inventory 92/93')
    stages=['block149','product149','sharp149','boundary149','ray99','pool233','weights233','rotation149','expanded233','decode233']
    for name in stages:
        rec=read('checks/'+name+'.json')
        assert rec['exit_code']==0 and 0<rec['max_child_rss_so_far_bytes']<BUDGET
        assert digest('checks/'+name+'.log')==rec['stdout_sha256']
        for file,value in rec['inputs'].items():assert digest(file)==value,(name,file)
    print('PASS 10 generation receipts, saved input hashes and stdout digests')
    a=read('data/block149.json');t=a['totals']
    expected=dict(products=6741,blocks=122492,prime_tests=3062300,necessary_powers=1033804,prime_equivalences=2343377,valuation_bounds=2780116,large_valuations=2331416,positive_large_valuations=59777)
    assert t==expected
    for k,v in t.items():assert sum(r[k] for r in a['rows'])==v
    b=read('data/product149.json');assert (b['blocks'],b['nontrivial_parts'])==(17801,5632)
    c=read('data/sharp149.json');assert (len(c['sharp_gaps']),len(c['upper_equalities']),len(c['examples']),len(c['exceptional']),len(c['shorter_windows']))==(32,16,3,2,2)
    assert c['inherited_counterexample']==dict(C4=3572300,C5=64368720,gcd=20)
    print('PASS arithmetic counters, product identities and sharpness examples')
    r=read('data/ray99.json');assert (r['q'],r['base'],r['adjacentPairs'],r['degreeBound'])==(98,1792,98,208)
    signs=[s for Q in r['quadrants'] for s in Q['signs']]
    assert all(s['neg']==0 and s['pos']+s['zero']==comb(632,2) for s in signs)
    assert sum(s['pos'] for s in signs)==665910 and sum(s['zero'] for s in signs)==131674
    assert r['small']['signRows']==4788 and r['small']['translated']==1691 and r['small']['neg']==0 and not r['small']['fail']
    spans=read('data/spans99.json');assert (spans['total'],spans['mismatches'])==(25067,0)
    assert sum(v['spans'] for v in spans['rows'])==25067
    assert all(v['direct_sha256']==v['moments_sha256'] for v in spans['rows'])
    boundary=read('data/rank99.json');assert [v['arms'] for v in boundary]==list(range(3579,3592,2))
    assert [v['candidate_rank'] for v in boundary]==[100]*3+[99]*4
    assert [v['span_two_rank'] for v in boundary]==[99]*3+[100]*4
    print('PASS rank boundary and all-degree report, 797584 nonnegative coefficients')
    pool=read('data/pool233.json');s=pool['summary']
    assert (s['k'],s['nArcs'],s['profiles'],s['nBins'],s['nonzero'],pool['zero'],pool['integerEntries'])==(233,53823,921,365242878,357005543,8237335,6249906)
    assert digest('data/timing233_profiles.tsv')==pool['compressed_sha256']
    assert s['groups']['interior']['arcs']==26335
    assert read('data/rotation149.json')==dict(arms=233,optional_arcs=53823,start_arc_pairs=12540759)
    e=read('data/expanded233.json');d=read('data/decoded233.json');assert e==d
    assert e['lines_excluding_header']==365242878 and len(e['parts'])==26
    assert sum(v[2] for v in e['parts'])==e['size_bytes']
    assert all(v[2]<BUDGET for v in e['parts'])
    assert [(v[0],v[1]) for v in e['parts']]==[(i,min(i+8,232)) for i in range(0,233,9)]
    print('PASS compressed data, rotation and both complete streams, 26 parts')
    for file in ['PROOF_en.md','PROOF_ja.md','ZENODO.md']:
        text=(ROOT/file).read_text(encoding='utf8');assert '10.5281/zenodo.25003628' in text
        for doi in ['10.5281/zenodo.25003589','10.5281/zenodo.24575476','10.1016/S0195-6698(13)80122-9','10.4230/LIPIcs.CCC.2024.25']:assert doi in text
    assert not list(ROOT.rglob('*_JA.pdf')) and not list(ROOT.rglob('*_ja.pdf'))
    pdf=read('checks/pdf_delivery149.json')
    assert digest('pdf_audit149.py')==pdf['auditor_sha256']
    build=read('checks/build_pdf149.json')
    for name,value in build['inputs'].items():assert digest(name)==value
    assert build['generated_sha256']==pdf['generated']['sha256'] and build['pages']==11
    assert digest('GST_v2.149_EN.pdf')==pdf['delivered']['sha256']
    assert (ROOT/'GST_v2.149_EN.pdf').stat().st_size==pdf['delivered']['bytes']
    assert pdf['pages']==11 and pdf['text_equal'] and pdf['bookmarks_equal'] and pdf['links_equal']
    assert all(r['equal'] for r in pdf['render_checks']) and len(pdf['render_checks'])==22
    print('PASS metadata, English-only PDF and delivery comparison at two resolutions')
    rows=(ROOT/'checks/quick_inputs.txt').read_text(encoding='ascii').splitlines()
    names=[row.split('  ',1)[1] for row in rows]
    expected={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and (p.suffix in ('.py','.mjs') or p.parent==ROOT/'data')}
    assert len(names)==len(set(names)) and set(names)==expected
    for row in rows:
        value,name=row.split('  ',1);assert digest(name)==value,name
    quick=(ROOT/'checks/quick149.log').read_text(encoding='utf8')
    assert 'PASS quick (large reruns omitted)' in quick and 'FAIL' not in quick and 'Traceback' not in quick
    controls=read('checks/controls149.json');assert len(controls['cases'])==4 and all(v['detected'] and v['baseline']['exit_code']==0 and v['altered']['exit_code']!=0 for v in controls['cases'])
    print('PASS quick input snapshot and four changed-input controls')
    print('PASS evidence149; independent verification and comprehensive priority search remain OPEN')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
