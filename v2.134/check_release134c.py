"""Check the corrected metadata assertion and the final release record."""
from budget import ROOT,cap
import ast,hashlib,json,re

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def exclusion_controls():
    source=(ROOT/'check_finalization134b.py').read_text()
    body=next(n for n in ast.parse(source).body
              if isinstance(n,ast.FunctionDef) and n.name=='main').body
    assign=next(n for n in body if isinstance(n,ast.Assign)
                and any(isinstance(t,ast.Name) and t.id=='words' for t in n.targets))
    assertion=next(n for n in body if isinstance(n,ast.Assert)
                   and any(isinstance(t,ast.Name) and t.id=='words' for t in ast.walk(n)))
    env={'re':re,'meta':(ROOT/'ZENODO.txt').read_text()}
    exec(compile(ast.Module(body=[assign],type_ignores=[]),'<terms>','exec'),env)
    check=compile(ast.Expression(body=assertion.test),'<assertion>','eval')
    assert eval(check,env)
    words=env['words']
    assert len(set(words))==4
    for index,word in enumerate(words,1):
        env['meta']='Description\n'+word+'\n'
        assert not eval(check,env),index
        env['meta']='Description\nprefix'+word+'suffix\n'
        assert eval(check,env),index
    for p in ROOT.rglob('*'):
        if not p.is_file() or '__pycache__' in p.parts:continue
        try:text=p.read_text(encoding='utf-8')
        except UnicodeDecodeError:continue
        assert all(word.casefold() not in text.casefold() for word in words),p.name
    print('PASS metadata assertion: four rejection controls and four word-boundary controls')
    print('PASS no literal exclusion term in distributed UTF-8 text')

def main():
    cap()
    print('RUN check_release134c.py SHA-256',digest(ROOT/'check_release134c.py'))
    exclusion_controls()
    revision=json.loads((ROOT/'REVISION134c.json').read_bytes())
    assert revision['revision']=='v2134c' and revision['release_status']=='final distribution'
    assert revision['source_archive']['sha256']=='aeaacc2e4ddd8083c5ad307bd4f267f7a109946b4ddee34079728bc3891c4306'
    assert revision['reported_review']==dict(total=84,PASS=78,FAIL=1,OPEN=5)
    assert revision['review_checker_executed_here'] is False
    assert revision['heavy_computations_rerun'] is False
    reused=revision['reused_files']
    for name,h in reused.items():assert digest(ROOT/name)==h,name
    for row in revision['changes']:assert digest(ROOT/row['path'])==row['new_sha256'],row['path']
    keep=['PROOF_en.md','GST_v2.134_EN.pdf','ZENODO.txt','REFERENCES.txt','REVISION134b.json']
    keep += [p.relative_to(ROOT).as_posix() for p in (ROOT/'data').iterdir() if p.is_file()]
    assert all(name in reused for name in keep)
    assert digest(ROOT/'GST_v2.134_EN.pdf')=='ff6fdf6dca99ab6f8247b3a7c2253f77a648406e5111812c0ec68e0b31fe9af9'
    log=(ROOT/'checks/document134c.log').read_text()
    assert log.splitlines()[0]=='RUN document134.py SHA-256 '+digest(ROOT/'document134.py')
    for line in ('PASS title/metadata: U+2014 separator, Language English, date 2026-12-09',
                 'PASS terminal path counts at 66: 6912, 2304, 768; data and English manuscript agree',
                 'PASS rank translation record: 1433 of 4788 signed rows'):
        assert line in log
    assert 'Final distribution v2134c' in (ROOT/'README.md').read_text()
    assert (ROOT/'PROOF_ja.md').read_text().splitlines()[0].endswith('v2134c')
    assert 'The five reported OPEN items remain OPEN:' in (ROOT/'REVIEW134.md').read_text()
    print('PASS v2134b equality: English manuscript/PDF, metadata, references and all mathematical data')
    print('PASS current revision hashes and historical v2134b provenance')
    print('PASS document log identifies current source and the added assertions')
    print('PASS final release designation; five reported OPEN items retained')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
