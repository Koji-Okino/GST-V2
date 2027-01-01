"""Optional PDF delivery audit; requires PyMuPDF, unlike the mathematics verifier."""
from pathlib import Path
from hashlib import sha256,md5
import argparse,json
import fitz

def info(p):return dict(bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest(),md5=md5(p.read_bytes()).hexdigest())
def links(d):
    return [[{k:str(v) if k in ('from','to') else v for k,v in l.items() if k not in ('xref','id')}
             for l in p.get_links()] for p in d]

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('generated',type=Path);ap.add_argument('delivered',type=Path)
    ap.add_argument('--output',type=Path);args=ap.parse_args()
    a=fitz.open(args.generated);b=fitz.open(args.delivered);assert len(a)==len(b)>0
    obj=dict(auditor_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),generated=info(args.generated),delivered=info(args.delivered),pages=len(a),
             text_equal=[p.get_text() for p in a]==[p.get_text() for p in b],
             geometry_equal=[p.get_text('dict') for p in a]==[p.get_text('dict') for p in b],
             bookmarks_equal=a.get_toc()==b.get_toc(),links_equal=links(a)==links(b),render_checks=[])
    for dpi in (108,144):
        for i,(pa,pb) in enumerate(zip(a,b),1):
            x=pa.get_pixmap(dpi=dpi,alpha=False);y=pb.get_pixmap(dpi=dpi,alpha=False)
            equal=(x.width,x.height,x.samples)==(y.width,y.height,y.samples)
            obj['render_checks'].append(dict(page=i,dpi=dpi,equal=equal,pixels_sha256=sha256(y.samples).hexdigest()))
    assert all(obj[k] for k in ['text_equal','geometry_equal','bookmarks_equal','links_equal'])
    assert all(v['equal'] for v in obj['render_checks'])
    if args.output:args.output.write_text(json.dumps(obj,indent=2)+'\n')
    print('PASS PDF text, geometry, bookmarks, links and',2*len(a),'renders')
    print(json.dumps({k:v for k,v in obj.items() if k!='render_checks'},indent=2))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
