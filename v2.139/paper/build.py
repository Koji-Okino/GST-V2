"""Optional PDF build from PROOF_en.md. Requires Pandoc 3 and pdfLaTeX."""
from pathlib import Path
import os,re,subprocess,tempfile,shutil
base=Path(__file__).resolve().parent
root=base.parent
os.environ['SOURCE_DATE_EPOCH']='1796774400'
s=subprocess.check_output(['pandoc','-f','markdown+tex_math_single_backslash+raw_tex','-t','latex','--columns=400','--wrap=none',str(root/'PROOF_en.md')],text=True,encoding='utf8')
s=s[s.index(r'\subsubsection{Abstract}'):]
title=(root/'PROOF_en.md').read_text(encoding='utf8').splitlines()[2][3:]
head=(base/'style.tex').read_text(encoding='utf8')
head=head.replace(r'\begin{document}',r'\hypersetup{pdftitle={Generative Structural Theory v2.139 — '+title+r'}}'+'\n'+r'\begin{document}')
head+=r'''
\pdfbookmark[2]{Generative Structural Theory v2.139}{gst139}
{\fontsize{20}{23}\selectfont\sffamily\bfseries\color{ink}\raggedright '''+title+r'''\par}
\vspace{3pt}
{\sffamily\color{slate}\textbf{Koji Okino}\quad SD Lab LLC\quad /\quad \href{https://orcid.org/0009-0003-9273-9813}{ORCID 0009-0003-9273-9813}\\[2pt]
\small December 9, 2026\quad /\quad \href{https://doi.org/10.5281/zenodo.24975370}{DOI 10.5281/zenodo.24975370}\quad /\quad Preprint\quad /\quad CC BY 4.0\par}
'''
def table(m):
    spec,labels,body=m.groups()
    assert set(spec)<=set('lrc'),spec
    row=' & '.join(r'\textsf{\textbf{\color{sea}'+t.strip()+'}}' for t in labels.strip().removesuffix('\\\\').split(' & '))
    return (r'''\par\vspace{1pt}{\fontsize{10.5}{13.7}\selectfont\setlength{\tabcolsep}{3pt}
\noindent\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}'''+spec+r'''@{}}
\toprule
'''+row+r''' \\
\midrule
'''+body+r'''\bottomrule
\end{tabular*}\par}\vspace{1pt}''')
s=re.sub(r'\\begin\{longtable\}\[\]\{@\{\}(.*?)@\{\}\}\s*\\toprule\\noalign\{\}\s*(.*?)\\midrule\\noalign\{\}\s*\\endhead\s*\\bottomrule\\noalign\{\}\s*\\endlastfoot\s*(.*?)\\end\{longtable\}',table,s,flags=re.S)
assert 'longtable' not in s
s=re.sub(r'DOI (10\.5281/zenodo\.\d+)',r'\\href{https://doi.org/\1}{DOI \1}',s)
s=s.replace(r'\begin{enumerate}',r'\fontsize{9.4}{11.6}\selectfont\begin{enumerate}')
s=s.replace(r'\mathbf1',r'\mathbf{1}')
pages=s.split(r'\newpage')
assert len(pages)==13
for i,p in enumerate(pages,1):
    pages[i-1]=r"\bodyfont "+(r"\fontsize{10.65}{13.6}\selectfont " if i==13 else "")+p
s=head+'\n'+('\n'+r'\newpage'+'\n').join(pages)+'\n'+r'\end{document}'+'\n'
with tempfile.TemporaryDirectory() as d:
    d=Path(d);(d/'article.tex').write_text(s,encoding='utf8')
    for i in range(2):
        r=subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','article.tex'],cwd=d,stdout=subprocess.PIPE)
        if r.returncode:raise RuntimeError(r.stdout.decode(errors='replace')[-2500:])
    print('\n'.join(line for line in r.stdout.decode(errors='replace').splitlines() if 'Overfull' in line or 'Warning' in line or 'Output written' in line))
    shutil.copyfile(d/'article.pdf',root/'GST_v2.139_EN.pdf')
