"""Check publication text against recorded exact evidence and source lineage."""
from budget import ROOT,cap
from evidence136 import collect,validate
from check_manuscript136 import validate as validate_manuscript
from hashlib import sha256
from pathlib import Path
import json,re,sys

def main():
    cap();e=collect(ROOT);totals=validate(e)
    initial=json.loads((ROOT/'provenance/initial_boundary136.json').read_bytes())
    for a,b in zip(initial['windows'],e['spans86']['rows']):
        assert a['signed_digest']==b['direct_sha256'] and a['spans']==b['spans']
    meta=json.loads((ROOT/'metadata136.json').read_bytes());en=(ROOT/'PROOF_en.md').read_text();ja=(ROOT/'PROOF_ja.md').read_text()
    validate_manuscript(en,ja,(ROOT/'data/serial_example136.csv').read_text())
    assert meta['title']=='Generative Structural Theory v2.136 \u2014 '+en.splitlines()[2][3:]
    assert meta['doi']=='10.5281/zenodo.24938496' and meta['publication_date']=='2026-12-09'
    assert meta['creators']==[dict(name='Okino, Koji',affiliation='SD Lab LLC',orcid='0009-0003-9273-9813')]
    assert meta['description'] in (ROOT/'ZENODO.txt').read_text()
    assert (ROOT/'REFERENCES.txt').read_text().strip()==en.split('### References\n',1)[1].strip()
    assert meta['references']==(ROOT/'REFERENCES.txt').read_text().strip().split('\n\n')
    assert '@@' not in en and '612,724' in en and f"{e['expanded207']['size_bytes']:,}" in en
    assert r'\bmod207,(v-b)\bmod207' in (ROOT/'TIMING207.md').read_text()
    assert r'\bmod205' not in (ROOT/'TIMING207.md').read_text()
    assert 'sigma' in en and '83' in en and '82' in en and '472' in en
    assert '\u5927\u57df\u7684\u5b9a\u7740\u8a3c\u660e\u306f\u307e\u3060' not in ja and '\u521d\u671f\u691c\u8a0e\u7528\u306e\u8a3c\u660e\u30e1\u30e2' not in ja
    for p in ROOT.rglob('*'):
        if p.is_file() and p.suffix in ('.md','.txt','.py','.mjs','.json','.tsv','.csv','.patch'):
            text=p.read_text()
            assert p.name=='PROOF_ja.md' or not re.search('[\u3040-\u30ff\u3400-\u9fff]',text),p.relative_to(ROOT)
    source=json.loads((ROOT/'SOURCE136.json').read_bytes())
    for r in source['unchanged_from_predecessor']:
        assert sha256((ROOT/r['file']).read_bytes()).hexdigest()==r['sha256'],r['file']
    assert source['predecessor']['sha256']=='00e5e42f28e04f603b53ac9448163739963db07eab3c3e8578f4ec7ee4885e0c'
    assert (ROOT/'GST_v2.136_EN.pdf').read_bytes().startswith(b'%PDF-')
    print('PASS document, metadata, source lineage and recorded evidence',json.dumps(totals),flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
