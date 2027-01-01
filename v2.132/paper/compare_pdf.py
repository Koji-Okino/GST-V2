"""Compare two PDF files for the same paper. Run with PyMuPDF and assertions."""
import sys,fitz,hashlib
from pathlib import Path
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    assert len(sys.argv)==3
    a,b=[fitz.open(p) for p in sys.argv[1:]]
    assert a.get_toc()==b.get_toc() and len(a)==len(b)==9
    assert all(a.metadata[k]==b.metadata[k] for k in ['author','title','subject'])
    for p,q in zip(a,b):
        assert p.rect==q.rect and p.get_text()==q.get_text() and p.get_links()==q.get_links()
        assert p.get_pixmap(matrix=fitz.Matrix(2,2)).samples==q.get_pixmap(matrix=fitz.Matrix(2,2)).samples
    print('PASS 9 page boxes, text, links, 144 dpi pixels, title, author, subject, outline')
    for name in sys.argv[1:]:
        v=Path(name).read_bytes();print(len(v),hashlib.sha256(v).hexdigest())
