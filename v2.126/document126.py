"""Reproducible text, metadata, source-lineage and English-PDF checks.
Requires Poppler pdftotext; mathematical verification is in verify126.py.
"""
from pathlib import Path
import ast,hashlib,json,re,subprocess
ROOT=Path(__file__).resolve().parent
DOI='10.5281/zenodo.24891431'

def check(ok,label):
    if not ok:raise AssertionError(label)
    print('PASS',label)

def block(text,title):
    parts=re.findall(r'^'+re.escape(title)+r'\n(.*?)(?=\n\n|\Z)',text,re.M|re.S)
    if len(parts)!=1:raise ValueError('Expected one '+title+' block')
    return parts[0]

def number(text,pattern):
    v=re.findall(pattern,text,re.M)
    if len(v)!=1:raise ValueError('Expected one labelled number')
    return int(v[0].replace(',',''))

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    metadata=json.loads((ROOT/'paper/metadata126.json').read_text())
    z=(ROOT/'ZENODO.txt').read_text();proof=(ROOT/'PROOF_en.md').read_text()
    check(block(z,'Title')==metadata['title'],'title equals structured metadata')
    check(block(z,'DOI')==DOI==metadata['doi'],'DOI equals supplied DOI')
    keywords=block(z,'Keywords').splitlines()
    check(keywords==metadata['keywords'] and len(keywords)==10,'all ten keyword strings agree in order')
    changed=z.replace('Keywords\n'+keywords[0]+'\n','Keywords\nCHANGED\n',1)
    check(block(changed,'Keywords').splitlines()!=keywords,'changed keyword is detected')
    refs=(ROOT/'REFERENCES.txt').read_text().strip().splitlines()
    check(refs==[f'{i}. {s}' for i,s in enumerate(metadata['references'],1)],'five structured references agree')
    check(all(s in z and s in proof for s in refs),'references agree in English proof and Zenodo text')
    desc=z.split('\nDescription\n',1)[1].split('\n\nKeywords\n',1)[0]
    check(desc==metadata['description'],'entire description agrees')
    cat=json.loads((ROOT/'data/weighted126.json').read_text());pool=json.loads((ROOT/'data/pool187.json').read_text())
    for filename in ('PROOF_en.md','PROOF_ja.md'):
        text=(ROOT/filename).read_text()
        check(all(f'{v:,}' in text for v in cat['degree_frequencies'].values()),'degree frequencies in '+filename)
        check(all(x in text for x in ('498,015','245','725,760','470,400','2,749','151,214,745',DOI)),'main results and DOI in '+filename)
        check(not any(s in text for s in ('after all exact runs finish','during assembly','DOI pending')),'no draft placeholder in '+filename)
    checks=(ROOT/'CHECKS.txt').read_text();pattern=r'^737 timing profiles, 4,371 time pairs, ([\d,]+) timing integers\.$'
    check(number(checks,pattern)==pool['integerEntries'],'line-anchored timing count in CHECKS')
    check(number(checks.replace('3,221,427 timing','3,221,428 timing'),pattern)!=pool['integerEntries'],'changed timing count is detected')
    try:number(checks+'\n737 timing profiles, 4,371 time pairs, 3,221,427 timing integers.\n',pattern)
    except ValueError:pass
    else:raise AssertionError('Duplicate labelled count accepted')
    check(True,'duplicate timing count is rejected')
    g=(ROOT/'checks/generate126.log').read_text()
    check('PASS numerical generation seconds 522.741' in g,'numerical generation completed')
    check('Largest child peak RSS bytes 1689161728' in g,'recorded numerical memory matches log')
    q=(ROOT/'checks/quick126.log').read_text()
    check('PASS quick seconds 9.375' in q and '60444672' in q,'quick measurements match log')
    files=[p for p in ROOT.rglob('*') if p.is_file()]
    check(not any('__pycache__' in p.parts or p.suffix=='.pyc' for p in files),'no bytecode caches')
    check(all(p.stat().st_size<=400000000 for p in files),'every supplied file below 400 MB')
    check([p.name for p in files if p.suffix.lower()=='.pdf']==['GST_v2.126_EN.pdf'],'only English PDF included')
    for p in files:
        if p.suffix=='.py':ast.parse(p.read_text(),filename=p.name)
        if p.parent==ROOT/'checks' and p.suffix=='.log':
            check(not re.search(r'(?:/workspace/|/home/|/opt/|/tmp/|[A-Za-z]:[\\/])',p.read_text()),'no absolute execution path in '+p.name)
    check(True,'all Python sources parse')
    lineage=json.loads((ROOT/'INHERITED126.json').read_text())
    for name,h in lineage['unchanged_sha256'].items():check(hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,'inherited '+name)
    for row in lineage['changed']:check(hashlib.sha256((ROOT/row['destination']).read_bytes()).hexdigest()==row['destination_sha256'],'changed source '+row['destination'])
    text=subprocess.check_output(['pdftotext','-layout',str(ROOT/'GST_v2.126_EN.pdf'),'-'],text=True)
    check(all(s in text for s in ('Generative Structural Theory v2.126',DOI,'498,015','725,760','470,400','487,084','3,221,427','References')),'PDF title DOI and numerical markers')
    check('978-1-4939-2969-6' in text,'PDF external reference DOI')
    check('not independent verification' in text,'PDF verification status')
    print('PASS current document checks')

if __name__=='__main__':main()
