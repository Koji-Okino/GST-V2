"""Audit provenance, execution receipts, certificate counts, metadata and delivery."""
from budget import ROOT,cap,BUDGET
from hashlib import sha256
from math import comb
import json,re

def read(n):return json.loads((ROOT/n).read_bytes())
def digest(n):return sha256((ROOT/n).read_bytes()).hexdigest()
def main():
    cap();source=read('SOURCE150.json')
    assert source['source_version']=='v2149b'
    assert (source['source_manifest_rows'],source['source_zip_members'],source['source_zip_bytes'])==(84,85,11884421)
    assert source['source_zip_sha256']=='07fda7050fdc4cc1d068a6351ad5f93c05c624faf1a0b4ce7517f822c502340b'
    assert len({r['target'] for r in source['rows']})==len(source['rows'])
    for r in source['rows']:
        assert digest(r['target'])==r['target_sha256'],r['target']
        assert (r['source_sha256']==r['target_sha256'])==(r['kind']=='retained')
    print('PASS source inventory 84/85 and',len(source['rows']),'source mappings')
    stages=['period150','lattice150','boundary150','ray100','pool235','weights235','rotation150','expanded235','decode235']
    for name in stages:
        rec=read('checks/'+name+'.json')
        assert rec['exit_code']==0 and 0<rec['max_child_rss_so_far_bytes']<BUDGET
        assert digest('checks/'+name+'.log')==rec['stdout_sha256']
        for n,h in rec['inputs'].items():assert digest(n)==h,(name,n)
    print('PASS nine generation receipts, all recorded input hashes and stdout digests')
    a=read('data/period150.json');b=read('data/lattice150.json')
    assert a['counts']==dict(periods=11520,proper_divisor_failures=10536,window_values=76405,exceptional_families=1152,large_exponent_windows=20)
    assert a['digest']=='48bb4436fbcda6e3ae41f7ff915796bc70045972e0d8f91775d0520dac19bad7'
    assert (b['cases'],b['exponent_vectors'],b['cluster_cases'])==(116,171636,294)
    assert len(b['rows'])==116 and sum(x['exponent_vectors'] for x in b['rows'])==171636
    assert all(x['kernel']*x['distinct_products']==x['exponent_vectors'] for x in b['rows'])
    assert b['digest']=='5049ebb638f0f6154019410e15a6ba182980c8e21549573f63d341a803de1c23'
    assert all(x['valuation']==1 and x['gcd']==3 for x in a['examples'])
    print('PASS period, lattice, window and exceptional-family counters and digests')
    r=read('data/ray100.json');assert (r['q'],r['base'],r['adjacentPairs'],r['degreeBound'])==(99,1810,99,210)
    signs=[s for Q in r['quadrants'] for s in Q['signs']]
    assert all(s['neg']==0 and s['pos']+s['zero']==comb(638,2) for s in signs)
    assert sum(s['pos'] for s in signs)==678612 and sum(s['zero'] for s in signs)==134200
    assert r['small']['signRows']==4788 and r['small']['translated']==1709 and r['small']['neg']==0 and not r['small']['fail']
    spans=read('data/spans100.json');assert (spans['total'],spans['mismatches'])==(25319,0)
    assert sum(x['spans'] for x in spans['rows'])==25319
    assert all(x['direct_sha256']==x['moments_sha256'] for x in spans['rows'])
    edge=read('data/rank100.json');assert [x['arms'] for x in edge]==list(range(3615,3628,2))
    assert [x['candidate_rank'] for x in edge]==[101]*3+[100]*4
    assert [x['span_two_rank'] for x in edge]==[100]*3+[101]*4
    print('PASS K(100) boundary and all-degree report, 812812 nonnegative coefficients')
    pool=read('data/pool235.json');s=pool['summary']
    assert (s['k'],s['nArcs'],s['profiles'],s['nBins'],pool['integerEntries'])==(235,54755,929,377973765,6412887)
    assert s['nonzero']+pool['zero']==s['nBins'] and s['groups']['interior']['arcs']==26796
    assert digest('data/timing235_profiles.tsv')==pool['compressed_sha256']
    assert read('data/rotation150.json')==dict(arms=235,optional_arcs=54755,start_arc_pairs=12867425)
    e=read('data/expanded235.json');d=read('data/decoded235.json');assert e==d
    assert e['lines_excluding_header']==377973765 and len(e['parts'])==27
    assert sum(x[2] for x in e['parts'])==e['size_bytes'] and all(x[2]<BUDGET for x in e['parts'])
    assert [(x[0],x[1]) for x in e['parts']]==[(i,min(i+8,234)) for i in range(0,235,9)]
    print('PASS 235-arm compact data, rotation and two full stream reports, 27 parts')
    for n in ['PROOF_en.md','PROOF_ja.md','ZENODO.md']:
        text=(ROOT/n).read_text(encoding='utf8')
        assert '10.5281/zenodo.25003650' in text and not re.search(r'__[A-Z_]+__',text)
        for doi in ['10.5281/zenodo.25003628','10.5281/zenodo.24575476','10.5281/zenodo.25003589','10.1080/00150517.1989.12429549','10.1016/j.jcta.2016.06.013']:assert doi in text
    assert not list(ROOT.rglob('*_JA.pdf')) and not list(ROOT.rglob('*_ja.pdf'))
    pdf=read('checks/pdf_delivery150.json');build=read('checks/build_pdf150.json')
    assert digest('pdf_audit150.py')==pdf['auditor_sha256']
    for n,h in build['inputs'].items():assert digest(n)==h
    assert build['generated_sha256']==pdf['generated']['sha256'] and build['pages']==pdf['pages']
    assert digest('GST_v2.150_EN.pdf')==pdf['delivered']['sha256']
    assert (ROOT/'GST_v2.150_EN.pdf').stat().st_size==pdf['delivered']['bytes']
    assert all(pdf[k] for k in ['text_equal','geometry_equal','bookmarks_equal','links_equal'])
    assert len(pdf['render_checks'])==2*pdf['pages'] and all(x['equal'] for x in pdf['render_checks'])
    layout=read('checks/layout150.json');assert layout['generated_sha256']==build['generated_sha256']
    assert layout['pages']==12 and layout['text_within_page'] and all(x['visually_reviewed'] for x in layout['rows'])
    scan=read('checks/source_scan150.json')
    for n,row in scan.items():
        assert digest(n)==row['sha256']
        assert row['inline_pairs']==row['math_nodes']['InlineMath'] and row['display_pairs']==row['math_nodes']['DisplayMath']
    assert scan['PROOF_ja.md']['inline_pairs']==237 and scan['PROOF_ja.md']['display_pairs']==30
    rows=(ROOT/'checks/quick_inputs.txt').read_text().splitlines()
    names=[x.split('  ',1)[1] for x in rows]
    expected={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and (p.suffix in ('.py','.mjs') or p.parent==ROOT/'data')}
    assert len(names)==len(set(names)) and set(names)==expected
    for row in rows:
        h,n=row.split('  ',1);assert digest(n)==h,n
    c=read('checks/controls150.json')
    assert len(c['cases'])==4 and all(x['detected'] and x['baseline']['exit_code']==0 and x['altered']['exit_code']!=0 for x in c['cases'])
    print('PASS metadata, English PDF delivery, quick inputs and four changed-input controls')
    print('PASS evidence150; independent verification and comprehensive priority search remain OPEN')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
