"""Check the release manifest, document consistency and numerical results."""
import csv,hashlib,json,re,shutil,subprocess,sys
from pathlib import Path
from tempfile import TemporaryDirectory
from phase import ROOT,DATA,limit_pc
from weights import query,C
from inverse113 import recover
PDF=ROOT/'GST_v2.113_EN.pdf'
DOI='10.5281/zenodo.24833170'
def load(f):return json.loads((DATA/(f+'.json')).read_bytes())
def rows(f):
    with (DATA/(f+'.tsv')).open(encoding='ascii',newline='') as h:
        return list(csv.DictReader(h,delimiter='\t'))
def documents(extract):
    meta,en,ja,tex,log=[(ROOT/f).read_text(encoding='utf8') for f in
        ('ZENODO.txt','PROOF_en.md','PROOF_ja.md','source/paper.tex','REPLAY.txt')]
    title=meta.splitlines()[1]
    refs=meta.split('\nReferences\n')[1].strip().split('\n\n')
    assert len(refs)==5 and title in en and title in tex
    for f in (en,ja,tex,meta):
        assert all(x in f for x in [DOI,'0009-0003-9273-9813','SD Lab LLC','v2.113'])
    for i,r in enumerate(refs,1):
        assert r.startswith(f'[{i}] Okino, K.') and re.search(r'DOI 10\.5281/zenodo\.\d+$',r)
        assert r in en and r in ja and r[4:] in tex
    assert 'PASS ray63.mjs' in log and log.count('PASS decode161.py')==2
    assert all(x in log for x in ['spans 15883','32760 rectangle tests','159 arms arcs.tsv BYTE_EQUAL','159 arms timing159_profiles.tsv BYTE_EQUAL'])
    for doc in [en,ja]:
        assert doc.count('$$')%2==0 and doc.count('$')%2==0
        for v in [*load('pool161')['summary']['ratio'],load('expanded161')['sha256'],'15,883','2,050,920','32,760','21,758,131,922','1,511,365,019,359','1,511,274,710,575','22,765,084,407']:
            assert v in doc.replace('{,}',','),v
    for file,n in [('gcd113',8269),('sharp113',1005),('phases113',156),('collision113',4095),
                   ('arcs',25599),('timing161_profiles',633),('families',5)]:
        assert len(rows(file))==n,file
    z=load('spans63')
    assert sum(r['spans'] for r in z['rows'])==z['total']==15883
    assert all(r['direct_sha256']==r['moments_sha256'] and r['spans']==r['arms']-4 for r in z['rows'])
    assert sum(int(r['count']) for r in rows('gcd113'))==9000001
    assert recover(2824006257,7993142)==1000001 and recover(354,1)==1003944
    for pair in [(708,2),(1,0),(354,2),(353,1)]:
        try:recover(*pair)
        except ValueError:pass
        else:raise AssertionError(pair)
    with TemporaryDirectory() as td:
        p=Path(td)/'edges.tsv'
        p.write_text('tail\thead\n',encoding='ascii')
        assert query(p,0)==3*C
        for b in [0,7,159,160]:
            p.write_text('tail\thead\n'+f'{b}\t{(b+2)%161}\n'*2,encoding='ascii')
            assert query(p,b)==3*C+C//12720
        assert query(DATA/'arcs.tsv',73)==int(load('pool161')['summary']['full'])
    assert hashlib.sha256(PDF.read_bytes()).hexdigest()=='4f19204f4f645600a94c70bd9ebcb80febe4df39a61c67260700364a6dc8eb07'
    if extract:
        info=subprocess.check_output(['pdfinfo',str(PDF)]).decode('utf8')
        assert title in info and DOI in info and 'Koji Okino' in info
        pages=subprocess.check_output(['pdftotext','-enc','UTF-8','-layout',str(PDF),'-']).decode('utf8').split('\f')
        pages=[p for p in pages if p.strip()]
        assert len(pages)==15
        for i,p in enumerate(pages,1):
            assert DOI in p and '\ufffd' not in p and re.search(rf'\b{i}\s*/\s*15\s*$',p),(i,p[-100:])
        for i,items in [(1,['SD Lab LLC','0009-0003-9273-9813']),(4,['7,993,142','2,824,006,257']),
            (5,['32,760','1,511,365,019,359','1,511,274,710,575']),(8,['2,902,482','89,400,010,159']),
            (9,['22,765,084,407','22,765,084,406']),(10,['2,275','2,209','15,883']),
            (12,['345,280','1,070']),(13,['80,251,679','2,689,081',*load('pool161')['summary']['ratio']]),
            (14,['2,050,920']),(15,['82,940,760',load('expanded161')['sha256']])]:
            for v in items:assert v in pages[i-1],(i,v)
        print('PASS Poppler extraction, all 15 pages, metadata, witnesses and full-pool ratio.',flush=True)
    else:print('Poppler absent. PDF checked by SHA-256.',flush=True)
    print('PASS documents, data summaries, sample inverse and rotated pool queries.',flush=True)
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--quick'],['--documents-only'])
    limit_pc()
    names=set()
    for ln in (ROOT/'SHA256SUMS.txt').read_text('ascii').splitlines():
        dig,f=ln.split('  ',1)
        assert f not in names and (ROOT/f).resolve().is_relative_to(ROOT)
        assert hashlib.sha256((ROOT/f).read_bytes()).hexdigest()==dig,f
        names.add(f)
    assert len(names)==57 and {'verify.py','calculations.py',PDF.name,'REPLAY.txt'}<=names
    print('PASS manifest',len(names),flush=True)
    pop=all(shutil.which(x) for x in ('pdfinfo','pdftotext'))
    if not pop and sys.argv[1:]==['--documents-only']:raise RuntimeError('Install Poppler for this mode')
    documents(pop)
    if sys.argv[1:]!=['--documents-only']:
        subprocess.run([sys.executable,'-B','calculations.py',*sys.argv[1:]],cwd=ROOT,check=True)
if __name__=='__main__':main()
