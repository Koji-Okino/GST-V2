"""Read-only whole-record SHA-256 verification and optional copy comparison.

Example for a separately supplied matching record:
python -B copycheck127.py RECORD --manifest SHA256SUMS_v2127a.txt --compare COPY

For the combined a/b folder, repeat --manifest for SHA256SUMS_v2127b.txt.
The union of the named manifests must cover the entire folder.

The script checks every file, including the manifest in the copy comparison.
It does not copy files, modify a record, or assume access to a PC drive.
Keep this script outside a matching record unless its manifest includes it.
"""
from pathlib import Path,PurePosixPath
import argparse,hashlib,re

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda:stream.read(1048576),b''):h.update(block)
    return h.hexdigest()

def verify(directory,manifest):
    directory=directory.resolve()
    manifests=[manifest] if isinstance(manifest,str) else list(manifest)
    if not manifests or len(manifests)!=len(set(manifests)):raise ValueError('Empty or duplicate manifest selection')
    if any(Path(m).name!=m or '\\' in m or ':' in m for m in manifests):raise ValueError('Manifest must be a file name')
    if any(p.is_symlink() for p in directory.rglob('*')):raise ValueError('Symbolic links are not accepted')
    entries={}
    for selected in manifests:
        seen=set()
        for line in (directory/selected).read_text(encoding='utf-8-sig').splitlines():
            match=re.fullmatch(r'([0-9a-fA-F]{64}) [ *](.+)',line)
            if not match:raise ValueError('Malformed manifest line')
            sha,name=match.groups();p=PurePosixPath(name)
            if p.is_absolute() or '..' in p.parts or '\\' in name or ':' in name:raise ValueError('Unsafe manifest path')
            if name in seen:raise ValueError('Duplicate manifest entry')
            if name in manifests:raise ValueError('Selected manifests must not hash each other')
            if name in entries and entries[name]!=sha.lower():raise ValueError('Conflicting manifest entries')
            seen.add(name);entries[name]=sha.lower()
    actual={p.relative_to(directory).as_posix() for p in directory.rglob('*') if p.is_file()}
    if set(entries)!=(actual-set(manifests)):raise ValueError('Manifest and complete file inventory differ')
    hashes={name:digest(directory/name) for name in sorted(actual)}
    for name,sha in entries.items():
        if hashes[name]!=sha:raise ValueError('Digest mismatch: '+name)
    print('PASS complete manifest union:',len(manifests),'manifests;',len(entries),'entries;',len(actual),'total files')
    return hashes

def self_test():
    import contextlib,io,shutil,tempfile
    def silent(path,manifests):
        with contextlib.redirect_stdout(io.StringIO()):return verify(path,manifests)
    def rejects(path,manifests):
        try:silent(path,manifests)
        except ValueError:return
        raise AssertionError('Invalid record accepted')
    with tempfile.TemporaryDirectory(prefix='gst127_copycheck_') as tmp:
        root=Path(tmp);single=root/'single';single.mkdir()
        (single/'a.txt').write_bytes(b'A')
        line=digest(single/'a.txt')+'  a.txt\n'
        (single/'SHA256SUMS.txt').write_text(line)
        assert len(silent(single,'SHA256SUMS.txt'))==2
        combined=root/'combined';combined.mkdir()
        (combined/'a.txt').write_bytes(b'A');(combined/'b.txt').write_bytes(b'B')
        (combined/'a.sha').write_text(line)
        (combined/'b.sha').write_text(digest(combined/'b.txt')+'  b.txt\n')
        names=['a.sha','b.sha'];valid=silent(combined,names);assert len(valid)==4
        rejects(combined,['a.sha'])
        copy=root/'copy';shutil.copytree(combined,copy)
        assert silent(copy,names)==valid
        (copy/'a.sha').write_text(line.upper().replace('A.TXT','a.txt'))
        assert silent(copy,names)!=valid  # content hashes agree, manifest bytes differ
        (combined/'a.txt').write_bytes(b'changed');rejects(combined,names)
        (combined/'a.txt').write_bytes(b'A');(combined/'extra').write_bytes(b'extra');rejects(combined,names)
        (combined/'extra').unlink();(combined/'b.txt').unlink();rejects(combined,names)
        print('PASS single and combined records; identical copies; partial selection, changed bytes, extra/missing files and manifest-byte differences detected')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('directory',type=Path,nargs='?')
    p.add_argument('--manifest',action='append',help='Repeat to verify a union of records')
    p.add_argument('--compare',type=Path)
    p.add_argument('--self-test',action='store_true')
    p.add_argument('--file',nargs=2,action='append',type=Path,metavar=('SOURCE','COPY'),help='Compare a delivered file pair; may be repeated')
    a=p.parse_args()
    if a.self_test:
        if not __debug__:raise RuntimeError('Enable assertions for self-test')
        self_test();return
    if a.file:
        for source,copy in a.file:
            assert source.is_file() and copy.is_file()
            if source.stat().st_size!=copy.stat().st_size or digest(source)!=digest(copy):raise ValueError('File copies differ: '+source.name)
            print('PASS file pair:',source.name,source.stat().st_size,digest(source))
        if a.directory is None:return
    if a.directory is None:p.error('directory, --file or --self-test is required')
    manifests=a.manifest or ['SHA256SUMS.txt']
    first=verify(a.directory,manifests)
    if a.compare:
        second=verify(a.compare,manifests)
        if first!=second:raise ValueError('Copies differ, including manifest')
        print('PASS copy comparison:',len(first),'files including manifest')

if __name__=='__main__':main()
