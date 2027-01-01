"""Check publication text, lineage, PDF identity and recorded exact evidence."""
from budget import ROOT,cap
from hashlib import sha256
from pypdf import PdfReader
import csv,json,re

def read(name):return (ROOT/name).read_text(encoding='utf-8')
def obj(name):return json.loads(read(name))
def check():
    cap();checks=[]
    def ok(condition,label):
        if not condition:raise AssertionError(label)
        checks.append(label)
    source=obj('SOURCE135.json')
    ok(source['source_archive']['sha256']=='0935be8c81d355ddeb4adec30373f46857ab0251c7ff5dc823d87643ebb7a9f1','exact v2134c source')
    for name,v in source['reused_files'].items():
        ok(sha256((ROOT/name).read_bytes()).hexdigest()==v['sha256'],'unchanged '+name)
    ok(len(source['reused_files'])==9,'nine unchanged source members')
    for name,v in source['adapted_files'].items():
        ok(sha256((ROOT/name).read_bytes()).hexdigest()==v['current_sha256'],'adapted '+name)
    en,ja=read('PROOF_en.md'),read('PROOF_ja.md')
    title='Generative Structural Theory v2.135 — '+en.splitlines()[2][3:]
    meta=obj('metadata135.json')
    ok(meta['title']==title and meta['doi']=='10.5281/zenodo.24938466','title and DOI metadata')
    ok(meta['date']=='2026-12-09' and meta['creator']=={'name':'Okino, Koji','affiliation':'SD Lab LLC','orcid':'0009-0003-9273-9813'},'date and creator')
    ok(meta['description'] in read('ZENODO.txt') and title in read('ZENODO.txt'),'Zenodo text synchronized')
    ok('@@' not in en+ja+read('ZENODO.txt'),'no unresolved document placeholders')
    ok(en.split('### References\n\n')[1].strip()==read('REFERENCES.txt').strip()==ja.split('## \u53c2\u8003\u6587\u732e\n\n')[1].strip(),'three matching reference lists')
    ok(all(' — ' in x and 'DOI 10.5281/zenodo.' in x for x in read('REFERENCES.txt').splitlines() if x),'reference title and DOI style')
    for word in ('3,077','21,511','41,615','218,603,595','213,011,427','5,592,168','599,512','4,249,677'):
        ok(word in en and word in ja,'bilingual numerical statement '+word)
    ok('m\\ge2' in en and '(2,6)' in en and 'm≥2' in ja,'support theorem scope and exception')
    ok('minimum-length path need not have minimum cost' in en,'path-count objective distinguished')
    ok('at its own count' in en and 'simultaneous excess' in en,'serial model explicit')
    current=[p for p in ROOT.rglob('*') if p.is_file() and p.suffix.lower() in ('.md','.txt','.py','.mjs','.json','.csv','.tsv','.patch')]
    jp=[p.relative_to(ROOT).as_posix() for p in current if re.search('[\u3040-\u30ff\u3400-\u9fff]',p.read_text(encoding='utf-8'))]
    ok(jp==['PROOF_ja.md'],'Japanese prose only in PROOF_ja.md')
    pdfs=list(ROOT.rglob('*.pdf'));ok([p.name for p in pdfs]==['GST_v2.135_EN.pdf'],'English PDF only')
    delivery=obj('checks/pdf_delivery135.json')
    ok(sha256(pdfs[0].read_bytes()).hexdigest()==delivery['delivered_sha256'] and pdfs[0].stat().st_size==delivery['delivered_bytes'],'delivered PDF identity')
    ok(delivery['pages']==8 and delivery['each_page_text_identical']==[True]*8,'generated and delivered text agreement')
    ok(delivery['each_page_render_pixels_identical']==[True]*8,'generated and delivered render agreement')
    pdf=PdfReader(pdfs[0]);pdftext='\n'.join(p.extract_text() for p in pdf.pages)
    ok(pdf.metadata.title==title,'PDF full title metadata')
    ok('Koji Okino'==pdf.metadata.author and '24938466' in pdf.metadata.subject,'PDF author and DOI')
    ok('December 9, 2026' in pdftext and 'Reconfiguring Optimal Coverage' in pdftext,'PDF date and visible title')
    ok(len(pdf.pages)>=8 and len(pdftext)>20000,'complete PDF text')
    ok(not any(c in pdftext for c in ('\ufffd','@@STREAM_BYTES@@')),'PDF text has no replacement markers')
    recon=obj('data/reconfigure135.json');second=obj('data/second135.json');serial=obj('data/serial_search135.json')
    ok(recon['checked_directed_serial_moves']==10712 and second['ordered_pairs']==324778,'exchange and serial template totals')
    ok(second['schedule_rows']==104 and second['full24_laws'],'serial examples and 24-order law check')
    ok(serial['ordered_endpoint_pairs']==15707 and serial['buffer_one_no_nontrivial_reachability'] and serial['buffer_two_distance_equals_twice_direct'],'full24 serial graph results')
    rank=obj('data/rank85.json');spans=obj('data/spans85.json')
    ok(spans['total']==21511 and spans['mismatches']==0,'boundary direct/moment comparison')
    ok([x['arms'] for x in rank]==list(range(3071,3084,2)),'boundary sizes')
    ok(rank[2]['candidate_rank']==86 and rank[3]['candidate_rank']==85,'last failure and first success ranks')
    ray=obj('data/ray85.json')
    ok((ray['q'],ray['base'],ray['degreeBound'],ray['adjacentPairs'])==(84,1538,180,84),'global rank parameters')
    ok([x['pos'] for x in ray['quadrants']]==[[0,600],[1200,-180]],'global quadrant coverage')
    signs=[s for q in ray['quadrants'] for s in q['signs']]
    ok(all(s['neg']==0 and s['pos']+s['zero']==149878 for s in signs),'599512 nonnegative Newton coefficients')
    ok([s['edgeMin'] for s in ray['quadrants'][0]['signs']]==[84,85],'strictness edge orders')
    ok(ray['small']['signRows']==4788 and ray['small']['fail']==[] and ray['small']['neg']==0 and ray['small']['zeroBase']==[0,0] and ray['small']['posBase']==[2394,2394],'small-range translated coefficients')
    pool=obj('data/pool205.json');summary=pool['summary']
    ok((summary['nArcs'],summary['profiles'],summary['nBins'],summary['nonzero'],pool['zero'],pool['integerEntries'])==(41615,809,218603595,213011427,5592168,4249677),'205-arm totals')
    # Derive the expected rotation total from actual arc labels, not prose.
    rows=list(csv.DictReader(read('data/arcs.tsv').splitlines(),delimiter='\t'))
    edges={(int(row['tail']),int(row['head'])) for row in rows}
    n=1+max(max(edge) for edge in edges)
    allowed={(u,v) for u in range(n) for v in range(n) if v not in (u,(u+1)%n)}
    ok(n==summary['k']==205 and edges==allowed and len(rows)==len(edges)==summary['nArcs']==n*(n-2),'rotation input cardinalities')
    expected=(n,len(edges),n*len(edges))
    rotation=obj('data/rotation135.json')
    ok(tuple(rotation[key] for key in ('arms','optional_arcs','start_arc_pairs'))==expected,'rotation report equals derived product')
    line=re.findall(r'^PASS cyclic relabelling for (\d+) starts and (\d+) arcs: (\d+) pairs$',read('checks/rotation135.log'),re.M)
    ok(len(line)==1 and tuple(map(int,line[0]))==expected,'rotation log equals derived product')
    def counts(pattern,text):
        return [tuple(int(re.sub(r'[,\s]','',part)) for part in match)
                for match in re.findall(pattern,text)]
    pattern=r'The rotation check covers both endpoints in all ([\d,]+) start-arc pairs'
    # A one-capture expression is wrapped to retain the same tuple convention.
    def single(pattern,text):
        return [int(re.sub(r'[,\s]','',part)) for part in re.findall(pattern,text,re.M)]
    ok(single(pattern,en)==[expected[2]],'English rotation count equals derived product')
    ja_pattern=r'\u958b\u59cb\u8449([\d,]+)\u901a\u308a\u30fb\u4efb\u610f\u5f27([\d,]+)\u672c\u306e([\d,]+)\u7d44'
    ok(counts(ja_pattern,ja)==[expected],'Japanese rotation count equals derived product')
    ok(single(r'^PASS Rotation: ([\d,]+) start-arc pairs',read('CHECKS.txt'))==[expected[2]],'CHECKS rotation count equals derived product')
    ok(single(pattern,re.sub(r'\s+',' ',pdftext))==[expected[2]],'PDF rotation count equals derived product')
    ok(sha256((ROOT/'data/timing205_profiles.tsv').read_bytes()).hexdigest()==pool['compressed_sha256'],'compressed table digest')
    direct=obj('data/expanded205.json');decoded=obj('data/decoded205.json')
    ok(direct==decoded and direct['lines_excluding_header']==218603595,'whole labelled-stream agreement')
    parts=direct['parts']
    ok(len(parts)==23 and [(x[0],x[1]) for x in parts]==[(a,min(a+8,204)) for a in range(0,205,9)],'23 contiguous stream parts')
    ok(sum(x[2] for x in parts)==direct['size_bytes'] and max(x[2] for x in parts)<27500000000,'stream byte sum and part limit')
    ok(f"{direct['size_bytes']:,}" in en,'logical stream size in manuscript')
    ok(all(re.fullmatch('[0-9a-f]{64}',x[3]) for x in parts) and re.fullmatch('[0-9a-f]{64}',direct['sha256']),'stream digest encoding')
    continuation=read('checks/generation135_continued.log')
    ok(all('PASS '+name+' ' in continuation for name in ('weights205','edge85','ray85','expanded205','decode205','rotation135')),'completed continuation executions')
    ok('PASS numerical generation seconds' in continuation,'successful generation completion')
    print('PASS',len(checks),'document, provenance and recorded-evidence checks')
    print('PDF pages',len(pdf.pages),'text characters',len(pdftext))
    return checks

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()
