"""Release metadata and English/Japanese table consistency; not a proof checker."""
from pathlib import Path
import csv,json,re
R=Path(__file__).resolve().parents[1]
def main():
    tex=(R/'GST_v2.118_EN.tex').read_text(encoding='utf-8');ja=(R/'PROOF_ja.md').read_text(encoding='utf-8')
    zen=(R/'ZENODO.txt').read_text(encoding='utf-8');readme=(R/'README.md').read_text(encoding='utf-8');passed=[]
    def check(name,condition):
        assert condition,name
        passed.append(name)
    doi='10.5281/zenodo.24860206'
    for name,text in [('tex',tex),('ja',ja),('zen',zen),('readme',readme)]:
        check('DOI '+name,doi in text)
        check('assigned '+name,'DOI: unassigned' not in text and 'DOI\u672a\u6307\u5b9a' not in text)
    check('resource type','RESOURCE TYPE\nPreprint' in zen)
    check('creator','Affiliation: SD Lab LLC' in zen)
    check('metadata excludes drafting disclosure',all(x.lower() not in zen.lower() for x in ['Claude','ChatGPT','Gemini','manually','hand-written']))
    title='Generative Structural Theory v2.117 — Repeated Readings with Multiple Errors, Adaptive Query Counts with Slope Three and Uniform Bounds, and Shortest-Chain Counts for Every 169-Arm Pool'
    for name,text in [('ja',ja),('zen',zen),('tex',tex.replace('---','—'))]:check('reference title '+name,title in text)
    for row in json.loads((R/'data/strategies118.json').read_text(encoding='utf-8')):
        vals=[row[k] for k in ('e','depth','nodes','edges','paths')]
        check('graph English '+str(row['e']),'&'.join(f'{v:,}' for v in vals)+r'\\' in tex)
        check('graph Japanese '+str(row['e']),'|'+'|'.join(f'{v:,}' for v in vals)+'|' in ja)
        e=row['e'];check('fixed/adaptive English '+str(e),f'{e}&{32*e+17}&{34*e+17}&{row["depth"]}'+r'\\' in tex)
    for row in json.loads((R/'data/witness118.json').read_text(encoding='utf-8'))['readings']:
        expected=f'{row["step"]}&$I_{{{row["c"]}}}$&[{row["received"]}]&'+('['+row['true']+']' if row['error'] else '')+r'\\'
        check('witness English '+str(row['step']),expected in tex)
    for row in csv.DictReader((R/'data/families.tsv').read_text(encoding='utf-8').splitlines(),delimiter='\t'):
        check('family English '+row['family'],'&'+'&'.join(f'{int(row[k]):,}' for k in ('arcs','profiles','positive','zero'))+r'\\' in tex)
    boundary=[[2449,2378,69,68,67],[2451,2380,69,68,67],[2453,2382,69,68,67],[2455,2384,69,68,67],[2457,2386,68,69,68],[2459,2388,68,69,68],[2461,2390,68,69,68]]
    for row in boundary:check('rank English '+str(row[0]),'&'.join(map(str,row))+r'\\' in tex)
    ray=json.loads((R/'data/ray68.json').read_text(encoding='utf-8'))
    for q in ray['quadrants']:
        for s in q['signs']:check('ray English '+str(s['pos']),'&'+'&'.join(f'{s[k]:,}' for k in ('pos','zero','neg'))+r'\\' in tex)
    decoded=json.loads((R/'data/decoded171.json').read_text(encoding='utf-8'))
    check('stream digest English',decoded['sha256'] in tex)
    check('stream bytes English',f'{decoded["size_bytes"]:,}' in tex)
    check('stream rows English',f'{decoded["lines_excluding_header"]:,}' in tex)
    check('stream largest English',f'{max(p[2] for p in decoded["parts"]):,}' in tex)
    check('open range English','every $e\\ge9$' in tex)
    check('Japanese only in proof',all(p.name=='PROOF_ja.md' or not re.search('[\u3040-\u30ff\u3400-\u9fff]',p.read_text(encoding='utf-8')) for p in R.rglob('*') if p.suffix in {'.md','.txt','.tex','.py','.mjs','.cpp','.json','.tsv','.log'}))
    check('only English PDF',[p.name for p in R.rglob('*.pdf')]==['GST_v2.118_EN.pdf'])
    check('no file over 400 MB',max(p.stat().st_size for p in R.rglob('*') if p.is_file())<=400_000_000)
    print(json.dumps(dict(passed=len(passed),failed=0,scope='release metadata and printed tables; not proof validation',checks=passed),indent=2))
if __name__=='__main__':main()
