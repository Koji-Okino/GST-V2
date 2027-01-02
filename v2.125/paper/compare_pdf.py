"""Compare PDF text, rendered pages and URI links; requires PyMuPDF."""
from pathlib import Path
import argparse,hashlib
import fitz

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('before',type=Path);ap.add_argument('after',type=Path)
    a=ap.parse_args()
    for label,path in [('before',a.before),('after',a.after)]:
        data=path.read_bytes()
        print(label,'bytes',len(data),'SHA256',hashlib.sha256(data).hexdigest())
    before=fitz.open(a.before);after=fitz.open(a.after)
    assert len(before)==len(after)
    for i,(p,q) in enumerate(zip(before,after),1):
        assert p.rect==q.rect
        assert p.get_text()==q.get_text()
        x=p.get_pixmap(matrix=fitz.Matrix(1.5,1.5))
        y=q.get_pixmap(matrix=fitz.Matrix(1.5,1.5))
        assert (x.width,x.height,x.n)==(y.width,y.height,y.n)
        assert x.samples==y.samples
        links=lambda page:[(z.get('uri'),tuple(z['from'])) for z in page.get_links()]
        assert links(p)==links(q)
        print('PASS page',i,'text, rendered pixels at 108 dpi and URI links identical')
    print('PASS PDF content and rendering comparison',len(before),'pages')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
