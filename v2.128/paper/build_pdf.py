"""Build the English PDF with Pandoc and XeLaTeX; keep intermediates external."""
from pathlib import Path
import argparse,os,re,shutil,subprocess,tempfile

ROOT=Path(__file__).resolve().parent.parent

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work-dir',type=Path)
    args=parser.parse_args()
    work=(args.work_dir or Path(tempfile.mkdtemp(prefix='gst128_pdf_'))).resolve()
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
    for run in (1,2):
        result=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error','paper.tex'],
                              cwd=work,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (work/f'build{run}.log').write_bytes(result.stdout)
        if result.returncode:raise RuntimeError('XeLaTeX failed; inspect external build log')
    shutil.copyfile(work/'paper.pdf',ROOT/'GST_v2.128_EN.pdf')
    print('PASS English PDF built from PROOF_en.md; two XeLaTeX passes')

if __name__=='__main__':main()
