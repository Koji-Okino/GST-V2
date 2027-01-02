"""Document, four-history and rational comparison checks for GST v2.114."""
from phase import ROOT,limit_pc
import re,sys,shutil,subprocess,json
from hashlib import sha256

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    assert sys.argv[1:] in ([],['--documents-only'])
    doc='GST_v2.114_EN.pdf'
    assert [p.name for p in ROOT.rglob('*.pdf')]==[doc]
    files={}
    for line in (ROOT/'SHA256SUMS.txt').read_text('ascii').splitlines():
        h,k=line.split('  ',1)
        assert (ROOT/k).resolve().is_relative_to(ROOT) and k not in files
        assert sha256((ROOT/k).read_bytes()).hexdigest()==h,k
        files[k]=h
    assert {doc,'PROOF_en.md','PROOF_ja.md','source/paper.tex','ZENODO.txt','cross114.py','endpoints114.py','supplement114.py'}<=files.keys()
    print('PASS manifest',len(files),flush=True)
    doi='10.5281/zenodo.24850287'
    texts=[(ROOT/k).read_text('utf-8') for k in ['ZENODO.txt','PROOF_en.md','PROOF_ja.md','source/paper.tex']]
    meta,en,ja,tex=texts
    assert en.startswith('# '+meta.splitlines()[1]+'\n')
    assert 'DOI\n'+doi+'\n' in meta
    for t in texts:
        assert '0009-0003-9273-9813' in t and 'SD Lab LLC' in t
        assert re.search(r'10\.5281/zenodo\.\d+',t)[0]==doi
        assert all(k in t for k in ['24833170','24833138','24802373','24575476'])
    for t in (en,ja,tex):
        assert all(k in t for k in ['8,935,640','35,829','65,520','26,590','51,166','355,324','87,153,003'])
        for k in json.loads((ROOT/'data/pool163.json').read_bytes())['summary']['ratio']:
            assert k in t
        assert json.loads((ROOT/'data/decoded163.json').read_bytes())['sha256'] in t
    if shutil.which('pdftotext'):
        text=subprocess.check_output(['pdftotext','-layout',str(ROOT/doc),'-']).decode('utf-8')
        pages=[p for p in text.split('\f') if p.strip()]
        assert len(pages)==16
        for i,p in enumerate(pages,1):
            assert doi in p and re.search(r'\b'+str(i)+r'\s*/\s*16\s*$',p),i
        assert 'Koji Okino' in text and 'SD Lab LLC' in text and '0009-0003-9273-9813' in text
        assert '??' not in text and '\ufffd' not in text
        print('PASS PDF text and all 16 page footers',flush=True)
    else:print('SKIP PDF text check (pdftotext missing)',flush=True)
    print('PASS metadata and bilingual result checks',flush=True)
    if not sys.argv[1:]:
        for script in ('cross114.py','endpoints114.py'):
            subprocess.run([sys.executable,'-B',script],cwd=ROOT,check=True)
if __name__=='__main__':main()
