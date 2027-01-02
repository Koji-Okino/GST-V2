"""Reproducible current document checks; not the historical log producer.

CHECKS counts are read from complete, line-anchored labelled statements.
Keywords are compared after joining wrapped lines and splitting semicolons.
Only whitespace and a final list-ending full stop are normalized.
"""
from pathlib import Path
import argparse,ast,hashlib,json,re,subprocess,sys,zipfile

ROOT=Path(__file__).resolve().parent
PDF='GST_v2.125_EN.pdf'
DOI='10.5281/zenodo.24891397'

def check(condition,label):
    if not condition:raise AssertionError(label)
    print('PASS '+label,flush=True)

def keyword_list(text,readme=False):
    pattern=r'^Keywords:([^\n]*(?:\n(?!\s*$).*)*)' if readme else r'^Keywords\s*\n([^\n]*(?:\n(?!\s*$).*)*)'
    matches=re.findall(pattern,text,re.M)
    if len(matches)!=1:raise ValueError('Expected one Keywords block')
    joined=' '.join(matches[0].split()).rstrip('.')
    return tuple(part.strip() for part in joined.split(';') if part.strip())

def labelled_integer(text,pattern,label):
    vals=re.findall(pattern,text,re.M)
    if len(vals)!=1:raise ValueError('Expected one '+label+' line')
    return int(vals[0].replace(',',''))

def self_test():
    readme=(ROOT/'README.md').read_text();zenodo=(ROOT/'ZENODO.txt').read_text()
    expected=keyword_list(readme,True)
    assert expected==keyword_list(zenodo) and len(expected)==12
    assert expected==keyword_list(zenodo.replace('fixed query design','fixed   query\n design'))
    assert expected!=keyword_list(zenodo.replace('fixed query design','WRONG'))
    print('PASS multiline keywords: matching, whitespace normalization and changed-keyword rejection')
    text=(ROOT/'CHECKS.txt').read_text()
    pattern=r'^729 timing profiles, 4,278 time pairs, ([\d,]+) timing integers\.$'
    assert labelled_integer(text,pattern,'timing')==3118662
    assert labelled_integer(text.replace('3,118,662 timing','3,118,663 timing'),pattern,'timing')!=3118662
    try:labelled_integer(text+'729 timing profiles, 4,278 time pairs, 3,118,662 timing integers.\n',pattern,'timing')
    except ValueError:pass
    else:raise AssertionError('Duplicate labelled line accepted')
    print('PASS CHECKS: correct labelled integer, changed-count rejection and duplicate-line rejection')

def main(proposal=None,confirmation=None):
    files=[p for p in ROOT.rglob('*') if p.is_file()]
    check(not any('__pycache__' in p.parts or p.suffix=='.pyc' for p in files),'no bytecode caches')
    check(all(p.stat().st_size<=400000000 for p in files),'every supplied file at most 400,000,000 bytes')
    check([p.name for p in files if p.suffix.lower()=='.pdf']==[PDF],'English PDF is the only PDF')
    japanese=re.compile(r'[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff]')
    for p in files:
        if p.suffix.lower()=='.pdf':continue
        text=p.read_text(encoding='utf-8')
        check(not japanese.search(text) or p.name=='PROOF_ja.md','language boundary '+p.relative_to(ROOT).as_posix())
        if p.suffix=='.py':ast.parse(text,filename=p.name)
    check(True,'all Python sources parse')
    for p in (ROOT/'checks').glob('*.log'):
        text=p.read_text()
        check(not re.search(r'(?:/workspace/|/home/|/opt/|/tmp/|[A-Za-z]:[\\/])',text),'no absolute execution path in '+p.name)
    kw=keyword_list((ROOT/'README.md').read_text(),True)
    check(len(kw)==12,'twelve README keywords')
    check(kw==keyword_list((ROOT/'ZENODO.txt').read_text()),'multiline keywords agree with ZENODO')
    check(kw==keyword_list((ROOT/'METADATA_DRAFT.txt').read_text()),'multiline keywords agree with historical draft')
    cat=json.loads((ROOT/'data/fixed125.json').read_text())
    expected=set(cat['cost_histogram'].values())|set(cat['degree_histogram'].values())
    for name in ['PROOF_en.md','PROOF_ja.md']:
        s=(ROOT/name).read_text()
        check(all(f'{v:,}' in s for v in expected),'both histograms in '+name)
    checks=(ROOT/'CHECKS.txt').read_text()
    count=labelled_integer(checks,r'^729 timing profiles, 4,278 time pairs, ([\d,]+) timing integers\.$','timing count')
    check(count==json.loads((ROOT/'data/pool185.json').read_text())['integerEntries'],'line-anchored CHECKS timing count')
    repertoire=labelled_integer(checks,r'^  All repertoires: ([\d,]+); distinct count polynomials: 59\.$','repertoire count')
    check(repertoire==cat['repertoires'],'line-anchored CHECKS repertoire count')
    check('3,118,662 timing integers' in (ROOT/'weights185.py').read_text(),'corrected display matches timing count')
    check('assert tot==3118662' in (ROOT/'weights185.py').read_text(),'original numerical assertion retained')
    log=(ROOT/'checks/confirmation_full125.log').read_text()
    check(bool(re.search(r'^PASS full seconds [\d.]+$',log,re.M)),'confirmation full replay completed')
    check('PASS infinite rank recomputation' in log,'confirmation rank recomputation completed')
    refs=(ROOT/'REFERENCES.txt').read_text().strip().splitlines()
    zenodo=(ROOT/'ZENODO.txt').read_text();proof=(ROOT/'PROOF_en.md').read_text()
    check(all(x in zenodo and x in proof for x in refs),'same five references in proof and metadata')
    pdftext=subprocess.check_output(['pdftotext','-layout',str(ROOT/PDF),'-'],text=True)
    check(all(s in pdftext for s in ['Generative Structural Theory v2.125',DOI,'References','3,118,662','48,384']),'PDF text contains title, status and numerical markers')
    check('10.1007/978-3-540-68279-0_3' in pdftext,'PDF includes external DOI URL')
    for name in ['PROOF_en.md','PROOF_ja.md','README.md','ZENODO.txt','paper/preamble.tex']:
        current=(ROOT/name).read_text()
        check(DOI in current,'final DOI in '+name)
        check('DOI pending' not in current,'no current DOI placeholder in '+name)
    check('DOI pending' not in pdftext,'no DOI placeholder in final PDF')
    if proposal:
        with zipfile.ZipFile(proposal) as z:
            check(hashlib.sha256(Path(proposal).read_bytes()).hexdigest()=='229b346023d4198bd1fda2ce6e8d7f704bdd9219afcfdc403b0d1de9fcb85228','input proposal digest')
            names=[n for n in z.namelist() if n.startswith('data/')]
            check(all((ROOT/n).read_bytes()==z.read(n) for n in names),'all '+str(len(names))+' mathematical data files byte-identical to proposal')
    if confirmation:
        check(hashlib.sha256(Path(confirmation).read_bytes()).hexdigest()=='74a9d4cb4b8a62b08bafdccd3431c9594c1e1dd4f46ae56657e3f5f67f99ba77','input confirmation digest')
        with zipfile.ZipFile(confirmation) as z:
            data=[n for n in z.namelist() if n.startswith('data/')]
            check(len(data)==15 and all((ROOT/n).read_bytes()==z.read(n) for n in data),'all 15 data files byte-identical to confirmation')
            allowed={'document125.py','copycheck125.py','paper/build_pdf.py'}
            programs=[n for n in z.namelist() if n.endswith(('.py','.mjs')) and n not in allowed]
            check(all((ROOT/n).read_bytes()==z.read(n) for n in programs),'all '+str(len(programs))+' other programs unchanged from confirmation')
            a=z.read('PROOF_en.md').decode();b=(ROOT/'PROOF_en.md').read_text()
            check(a[a.index('### Abstract'):a.index('## 9.')]==b[b.index('### Abstract'):b.index('## 9.')],'English abstract and mathematical sections unchanged')
            a=z.read('PROOF_ja.md').decode();b=(ROOT/'PROOF_ja.md').read_text()
            # Unicode escapes keep Japanese text confined to PROOF_ja.md.
            start='## 1\u3000';stop='## 9\u3000'
            check(a[a.index(start):a.index(stop)]==b[b.index(start):b.index(stop)],'Japanese mathematical sections unchanged')
    print('PASS current document checks')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--proposal',type=Path)
    ap.add_argument('--confirmation',type=Path)
    ap.add_argument('--self-test',action='store_true')
    args=ap.parse_args()
    if not __debug__:raise RuntimeError('Enable assertions')
    if args.self_test:self_test()
    else:main(args.proposal,args.confirmation)
