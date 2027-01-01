"""Build the English PDF with Pandoc and XeLaTeX; keep intermediates external."""
from pathlib import Path
import argparse,os,re,shutil,subprocess,tempfile

ROOT=Path(__file__).resolve().parent.parent

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work-dir',type=Path)
    args=parser.parse_args()
    work=(args.work_dir or Path(tempfile.mkdtemp(prefix='gst129_pdf_'))).resolve()
    work.mkdir(parents=True,exist_ok=True)
    text=subprocess.check_output(['pandoc','--from=markdown+tex_math_single_backslash+autolink_bare_uris',
                                 '--to=latex',str(ROOT/'PROOF_en.md')],text=True)
    references=re.search(r'\\(?:sub)*section\{References\}',text)
    if references is None:raise ValueError('References heading missing')
    start=references.start()
    text=text[:start]+re.sub(r'DOI 10\.5281/zenodo\.\d+',lambda m:r'\newline\mbox{'+m.group()+'}',text[start:])
    preamble=(ROOT/'paper/preamble.tex').read_text()
    (work/'paper.tex').write_text(preamble+'\n\\begin{document}\n'+text+'\n\\end{document}\n')
    env=dict(os.environ);env['TEXMFVAR']=str(work/'texmf-var')
    # Minimal installations may have the engine but no prebuilt format.
    found=subprocess.run(['kpsewhich','xelatex.fmt'],capture_output=True,text=True)
    if found.returncode:
        ini=subprocess.check_output(['kpsewhich','xelatex.ini'],text=True).strip()
        init=subprocess.run(['xelatex','-ini','-etex','-jobname=xelatex',ini],
                            cwd=work,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (work/'init_format.log').write_bytes(init.stdout)
        if init.returncode:raise RuntimeError('XeLaTeX format initialization failed')
        env['TEXFORMATS']=str(work)+os.pathsep
    for run in (1,2):
        result=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','paper.tex'],
                              cwd=work,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (work/f'build{run}.log').write_bytes(result.stdout)
        if result.returncode:raise RuntimeError('XeLaTeX failed; inspect external build log')
    shutil.copyfile(work/'paper.pdf',ROOT/'GST_v2.129_EN.pdf')
    print('PASS English PDF built from PROOF_en.md; two XeLaTeX passes')

if __name__=='__main__':main()
