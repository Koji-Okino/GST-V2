"""Check document anchors, publication fields and English PDF geometry."""
from pathlib import Path
import json,re
import fitz
ROOT=Path(__file__).resolve().parent

def main():
    en=(ROOT/'PROOF_en.md').read_text();ja=(ROOT/'PROOF_ja.md').read_text();meta=json.loads((ROOT/'paper/metadata131.json').read_text());z=(ROOT/'ZENODO.txt').read_text()
    assert meta['doi']=='10.5281/zenodo.24938380' and meta['version']=='v2.131'
    assert meta['creators']==[dict(name='Okino, Koji',affiliation='SD Lab LLC',orcid='0009-0003-9273-9813')]
    assert meta['title'].split(' — ',1)[1] in en
    assert z.split('Description\n',1)[1].split('\n\nKeywords\n')[0]==meta['description']
    assert all(s in z for s in meta['keywords'])
    refs=(ROOT/'REFERENCES.txt').read_text().strip();assert en.endswith(refs+'\n') and ja.endswith(refs+'\n')
    for s in ['35/54','7/8','35/36','2464793/2512451','2,931','20,475','548,104','38,415','3,769,227','186,351,165','181,393,883','4,957,282','19110','27,500,000,000']:
        assert s in en and s in ja,s
    assert 's≥2398' in en and '4≤s≤2397' in en
    assert 's≥2398' in ja and '4≤s≤2397' in ja
    assert 'rank 82 and span two rank 81' in en and 'rank 81 and span two rank 82' in en
    assert 'NONINCREASING' in (ROOT/'REVIEW131.md').read_text()
    excluded_codes=((67,104,97,116,71,80,84),(71,101,109,105,110,105),(67,108,97,117,100,101))
    excluded_names=[''.join(map(chr,c)) for c in excluded_codes]
    for term in ['hand-calculated','hand checked']+excluded_names:
        assert term not in meta['description'], 'Excluded publication-description term'
    assert chr(39) not in meta['description'] and chr(0x2019) not in meta['description']
    text_types={'.md','.txt','.py','.mjs','.json','.patch','.tex','.css','.html'}
    for file in ROOT.rglob('*'):
        if file.is_file() and file.suffix in text_types:
            text=file.read_text(encoding='utf-8').lower()
            assert not any(term.lower() in text for term in excluded_names), file.relative_to(ROOT).as_posix()
    assert ''.join(map(chr,(27491,30906,29575))) not in ja
    assert '正の確率の順序数' in ja
    ja_tables=ja[ja.index('| 1設定 |'):ja.index('一般の正単価にも補題1を適用する。')].strip()
    en_tables=en[en.index('| One setting |'):en.index('For a target strictly above t,')].strip()
    ja_tables=ja_tables.replace('| 1設定 |','| One setting |').replace('| 2設定 |','| Two settings |').replace('| 3設定 |','| Three settings |')
    assert ja_tables==en_tables, 'Japanese and English witness tables differ'
    ray=json.loads((ROOT/'data/ray81.json').read_text());assert (ray['q'],ray['base'],ray['degreeBound'])==(80,1465,172)
    count=sum(q['pos']+q['zero'] for v in ray['quadrants'] for q in v['signs']);assert count==548104
    a=json.loads((ROOT/'data/expanded197.json').read_text());b=json.loads((ROOT/'data/decoded197.json').read_text());assert a==b
    assert a['lines_excluding_header']==186351165 and a['parts'][-1][:2]==[189,196]
    d=fitz.open(ROOT/'GST_v2.131_EN.pdf');text='\n'.join(p.get_text() for p in d)
    assert '24938380' in text and '197-Arm Pool' in text
    assert len(d)>=6 and '\ufffd' not in text
    violations=[]
    for i,p in enumerate(d):
        for block in p.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                for span in line['spans']:
                    x0,y0,x1,y1=span['bbox']
                    if span['text'].strip() and (x0<-1 or y0<-1 or x1>p.rect.width+1 or y1>p.rect.height+1):violations.append([i+1,span['text'],span['bbox']])
    assert not violations,violations
    result=dict(status='PASS',pages=len(d),bookmarks=len(d.get_toc()),text_characters=len(text),geometry_violations=violations,metadata_description_exact=True,visual_review='recorded separately')
    print(json.dumps(result,indent=2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
