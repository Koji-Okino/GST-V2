"""Check manuscript tables, cited computation records and publication metadata."""
from budget import ROOT,cap
import csv,json,re
from hashlib import sha256

def main():
    print('RUN document134.py SHA-256',sha256((ROOT/'document134.py').read_bytes()).hexdigest())
    cap();en=(ROOT/'PROOF_en.md').read_text();ja=(ROOT/'PROOF_ja.md').read_text()
    z=json.loads((ROOT/'data/growth134.json').read_bytes())
    for n in (24,25,26):
        row=next(s for s in en.splitlines() if s.startswith(f'| {n} |'))
        assert [list(map(int,p)) for p in re.findall(r'\((\d+),(\d+)\)',row)]==z['frontiers_N1_to_33'][n-1]
    for n,s in [('PROOF_en.md',en),('PROOF_ja.md',ja),('ZENODO.txt',(ROOT/'ZENODO.txt').read_text())]:
        assert '10.5281/zenodo.24981736' in s,n
        assert not re.search(r'STREAM_BYTES|FAMILY_TABLE|TODO|TBD',s),n
    meta=(ROOT/'ZENODO.txt').read_text()
    assert '2026-12-09' in meta and '\nLanguage\nEnglish\n' in meta
    assert meta.splitlines()[1]=='Generative Structural Theory v2.134 \u2014 '+en.splitlines()[2][3:]
    print('PASS title/metadata: U+2014 separator, Language English, date 2026-12-09')
    ext=json.loads((ROOT/'data/extensions134.json').read_bytes())
    assert [ext[k] for k in ('cumulative9_paths_at_66','cap_one_paths_at_66','prefix_optimal_paths_at_66')]==[6912,2304,768]
    assert all(f'{n:,}' in en for n in (6912,2304,768))
    print('PASS terminal path counts at 66: 6912, 2304, 768; data and English manuscript agree')
    families=list(csv.DictReader((ROOT/'data/families.tsv').read_text().splitlines(),delimiter='\t'))
    assert [sum(int(r[k]) for r in families) for k in ['arcs','profiles','positive','zero']]==[40803,801,204747603,5428650]
    for row in families:
        nums=' | '.join(f'{int(row[k]):,}' for k in ['arcs','profiles','positive','zero'])
        assert nums in en and nums.replace(" ","") in ja.replace(" ","")
    ray=json.loads((ROOT/'data/ray84.json').read_bytes())
    assert (ray['q'],ray['base'],ray['degreeBound'],ray['adjacentPairs'])==(83,1519,178,83)
    signs=[s for q in ray['quadrants'] for s in q['signs']]
    assert all(s['neg']==0 and s['pos']+s['zero']==146611 for s in signs)
    assert sum(s['pos']+s['zero'] for s in signs)==586444
    assert ray['small']['signRows']==4788 and ray['small']['fail']==[] and ray['small']['neg']==0 and ray['small']['translated']==1433
    print('PASS rank translation record: 1433 of 4788 signed rows')
    a=json.loads((ROOT/'data/expanded203.json').read_bytes());b=json.loads((ROOT/'data/decoded203.json').read_bytes())
    assert a==b and a['lines_excluding_header']==210176253 and len(a['parts'])==23
    assert sum(p[2] for p in a['parts'])==a['size_bytes'] and all(p[2]<27500000000 for p in a['parts'])
    assert a['parts'][0][:2]==[0,8] and a['parts'][-1][:2]==[198,202]
    assert f"{a['size_bytes']:,}" in en and str(a['size_bytes']) in ja
    assert '8,283,009' in en and '8,283,009' in ja
    refs=(ROOT/'REFERENCES.txt').read_text().strip()
    assert en.endswith(refs+'\n') and ja.endswith(refs+'\n')
    assert (ROOT/'GST_v2.134_EN.pdf').read_bytes().startswith(b'%PDF-')
    pdfs=[p.name for p in ROOT.rglob('*.pdf')]
    assert pdfs==['GST_v2.134_EN.pdf'],pdfs
    print('PASS document numbers, finite frontiers, lineage-facing references and publication DOI')
    print('PASS rank sign totals and stream bytes/parts; only the English PDF is packaged')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
