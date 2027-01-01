"""Check the revision's finite-horizon scope, metadata, patch and reused files."""
from budget import ROOT,cap
import hashlib,json,re

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    cap();data=ROOT/'data'
    c=json.loads((data/'catalogues134.json').read_bytes())
    assert c['candidate_count']==19 and c['comparisons']==627 and c['two_calculations_equal']
    assert c['horizons']==list(range(1,34))
    for order,v in c['minimum_rewrites'].items():
        assert v[25:33]==[9 if order=='ACDB' else 11]*8
    en=(ROOT/'PROOF_en.md').read_text();ja=(ROOT/'PROOF_ja.md').read_text()
    assert 'separately for every H at least 26' in en
    assert all(x in en and x in ja for x in ('6,912','2,304','768','1,433'))
    assert json.loads((data/'ray84.json').read_bytes())['small']['translated']==1433
    meta=(ROOT/'ZENODO.txt').read_text();title=meta.splitlines()[1]
    assert title=='Generative Structural Theory v2.134 \u2014 '+en.splitlines()[2][3:]
    assert '\nLanguage\nEnglish\n' in meta
    words=tuple(''.join(map(chr,row)) for row in (
        (67,104,97,116,71,80,84),
        (67,108,97,117,100,101),
        (71,101,109,105,110,105),
        (79,112,101,110,65,73)))
    assert not re.search(r'\b(?:'+'|'.join(map(re.escape,words))+r')\b',meta)
    lineage=json.loads((ROOT/'INHERITED134.json').read_bytes())
    scope=lineage['patch_scope']
    headers=[s[4:].split('/',1)[1] for s in (ROOT/'SOURCE_DIFF134.patch').read_text().splitlines()
             if s.startswith('+++ '+lineage['review_revision']+'/')]
    assert sorted(headers)==scope['included_targets']
    targets={v['target'] for v in lineage['specializations']}
    assert set(headers)==targets-{'PROOF_ja.md'}
    assert list(scope['excluded_targets'])==['PROOF_ja.md']
    assert all(not re.search(r'[\u3040-\u30ff\u4e00-\u9fff]',p.read_text())
               for p in ROOT.rglob('*') if p.is_file() and p.suffix in
               ('.md','.py','.mjs','.json','.txt','.patch','.log','.csv','.tsv') and p.name!='PROOF_ja.md')
    revision=json.loads((ROOT/'REVISION134b.json').read_bytes())
    assert revision['source_archive']['sha256']=='0cd9f134daee6f0de88942861d164b4cb823a5f550482507185670e459b192bb'
    assert revision['reported_review']==dict(total=67,PASS=62,FAIL=0,OPEN=5)
    for n,h in revision['reused_files'].items():assert digest(ROOT/n)==h,n
    assert revision['heavy_computations_rerun'] is False
    print('PASS finite-horizon uniqueness, title separator and English language field')
    print('PASS exact patch coverage and explicit Japanese-proof exclusion')
    print('PASS',len(revision['reused_files']),'unchanged members including rank/stream code, data and logs')
    print('PASS reported review scope preserved; five OPEN items not promoted')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
