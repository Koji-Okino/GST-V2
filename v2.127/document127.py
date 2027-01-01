"""Check publication text, source lineage, reported measurements and PDF markers."""
from pathlib import Path
import ast,hashlib,json,re,subprocess

ROOT=Path(__file__).resolve().parent
DOI='10.5281/zenodo.24891458'


def check(ok,label):
    if not ok:raise AssertionError(label)
    print('PASS',label)


def block(text,title):
    found=re.findall(r'^'+re.escape(title)+r'\n(.*?)(?=\n\n|\Z)',text,re.M|re.S)
    if len(found)!=1:raise ValueError('Expected one '+title+' block')
    return found[0]


def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    m=json.loads((ROOT/'paper/metadata127.json').read_text())
    z=(ROOT/'ZENODO.txt').read_text()
    check(block(z,'Title')==m['title'],'title equals structured metadata')
    check(block(z,'DOI')==m['doi']==DOI,'DOI matches supplied DOI')
    check(block(z,'Keywords').splitlines()==m['keywords'],'all keyword strings agree in order')
    desc=z.split('\nDescription\n',1)[1].split('\n\nKeywords\n',1)[0]
    check(desc==m['description'],'entire description agrees')
    refs=[f'{i}. {s}' for i,s in enumerate(m['references'],1)]
    check((ROOT/'REFERENCES.txt').read_text().strip().splitlines()==refs,'five references agree')
    en=(ROOT/'PROOF_en.md').read_text();ja=(ROOT/'PROOF_ja.md').read_text()
    check(all(s in en and s in z for s in refs),'references agree in proof and publication text')
    for name,text in [('PROOF_en.md',en),('PROOF_ja.md',ja)]:
        check(all(x in text for x in [DOI,'0009-0003-9273-9813','SD Lab LLC','1,630,560','2,699,703','2,785','499,000','157,806,495']),
              'main claims and author identifiers in '+name)
        check(not any(x in text for x in ('DOI pending','TODO','PLACEHOLDER')),'no assembly placeholder in '+name)
    timing=(ROOT/'TIMING189.md').read_text()
    expected=r'N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod189,(v-b)\bmod189).'
    for name,source in [('TIMING189.md',timing),('PROOF_en.md',en),('PROOF_ja.md',ja)]:
        formulas=[s.strip() for s in source.splitlines() if s.strip().startswith('N_b(S)=')]
        check(formulas==[expected],'both residues modulo 189 in '+name)
    check('weights[(u-b)%189,(v-b)%189]' in (ROOT/'weights189.py').read_text(),
          'both endpoints rotate modulo 189 in weights189.py')
    check(block(z,'Publication date')=='2026-12-08' and 'December 8, 2026' in en and
          '2026年12月8日' in ja,'release date in publication text and both proofs')
    c=(ROOT/'CHECKS.txt').read_text()
    gen=(ROOT/'checks/generate127.log').read_text()
    quick=(ROOT/'checks/quick127.log').read_text()
    for label,log in [('Numerical generation seconds',gen),('Quick verification seconds',quick)]:
        actual=re.search(r'^PASS (?:numerical generation|quick) seconds ([\d.]+)$',log,re.M).group(1)
        check(label+': '+actual+'.' in c,'reported '+label.lower())
    for label,log in [('Numerical largest child peak RSS bytes',gen),('Quick largest child peak RSS bytes',quick)]:
        actual=re.search(r'^Largest child peak RSS bytes (\d+)$',log,re.M).group(1)
        check(label+': '+f'{int(actual):,}'+'.' in c,'reported '+label.lower())
    lineage=json.loads((ROOT/'INHERITED127.json').read_text())
    for name,h in lineage['unchanged_sha256'].items():
        check(hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,'inherited '+name)
    for row in lineage['changed']:
        check(hashlib.sha256((ROOT/row['destination']).read_bytes()).hexdigest()==row['destination_sha256'],
              'specialized '+row['destination'])
    files=sorted(p for p in ROOT.rglob('*') if p.is_file())
    check(not any('__pycache__' in p.parts or p.suffix=='.pyc' for p in files),'no bytecode cache')
    check([p.name for p in files if p.suffix.lower()=='.pdf']==['GST_v2.127_EN.pdf'],'only English PDF supplied')
    check(all(p.stat().st_size<400000000 for p in files),'all supplied files below 400 MB')
    for p in files:
        if p.suffix=='.py':ast.parse(p.read_text(),filename=p.name)
        if p.parent==ROOT/'checks' and p.suffix=='.log':
            check(not re.search(r'(?:/workspace/|/home/|/opt/|/tmp/|[A-Za-z]:[\\/])',p.read_text()),'no execution path in '+p.name)
    check(True,'all Python sources parse')
    pdf=subprocess.check_output(['pdftotext','-layout',str(ROOT/'GST_v2.127_EN.pdf'),'-'],text=True)
    check(all(s in pdf for s in [DOI,'1,630,560','2,699,703','2,785','499,000','157,806,495','References']),
          'PDF DOI and main numerical markers')
    check('not independent verification' in pdf and 'December 8, 2026' in pdf,'PDF verification status and date')
    print('PASS document checks')


if __name__=='__main__':main()
