"""Build the English PDF from PROOF_en.md with Pandoc and pdfLaTeX."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import os, re, shutil
root=Path(__file__).resolve().parent
def figure():
    # Direct degree-12 evaluation for the first-page plot, independent of the census.
    from math import comb
    from fractions import Fraction
    import json
    groups=json.loads((root/'data/catalog141.json').read_bytes())['groups'][1]
    t={r['code']:r['terms'] for r in groups}
    out=[r'\begingroup\setlength{\unitlength}{1pt}\sffamily\footnotesize\noindent\begin{picture}(460,124)',
         r'\put(0,111){\color{navy}\bfseries Relative difference, $100(B-A)/A$ in percent}',
         r'\put(386,111){\color{navy}Degree 12}']
    for w,y in [('-0.5',30),('0',50),('+0.5',70),('+1.0',90)]:
        out.append(r'\put(0,%d){\makebox(32,0)[r]{%s}}'%(y,w))
        out.append(r'\put(39,%d){\color{rule}\rule{410pt}{0.4pt}}'%y)
    for m in range(13,26):
        def R(a,b):
            return (comb(m,a)<<a)*sum(comb(m,l)*comb(m-a,b-l)*3**(b-l) for l in range(b+1))
        def Q(y,code):return sum(c*R(12-y-i-k,y+k) for i,k,c in t[code])
        a=Q(7,'10420');b=Q(9,'10120')
        h=round(Fraction(4000*(b-a),a),3)
        x=46+31*m-31*13
        out.append(r'\put(%d,%.3f){\color{%s}\rule{18pt}{%.3fpt}}'%(x,50+min(h,0),'accent' if h>0 else 'Brick',abs(h)))
        out.append(r'\put(%d,14){\makebox(18,0){%d}}'%(x,m))
    out.append(r'\put(213,0){Block $m$}\end{picture}\par\endgroup')
    return '\n'.join(out)

def table(match):
    a=[[t.strip() for t in l.strip('|').split('|')] for l in match[0].strip().splitlines()]
    spec=''.join('r' if t.endswith(':') else 'l' for t in a[1])
    rows=[r'\begingroup\fontsize{10}{12.4}\selectfont\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.12}',
          r'\vspace{2pt}\noindent\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}'+spec+r'@{}}\toprule',
          ' & '.join(r'{\color{accent}\bfseries '+x+'}' for x in a[0])+r'\\ \midrule']
    for line in a[2:]:
        if line[0].startswith('Total'):rows.append(r'\midrule')
        rows.append(' & '.join(line)+r'\\')
    return '\n'.join(rows+[r'\bottomrule\end{tabular*}\par\endgroup\vspace{2pt}',''])
head=r'''\documentclass[10pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\DeclareUnicodeCharacter{2265}{\ensuremath{\geq}}
\DeclareUnicodeCharacter{2212}{\ensuremath{-}}
\usepackage[margin=23mm,top=23mm,bottom=22mm,headheight=20pt,headsep=12pt,footskip=28pt]{geometry}
\usepackage{amsmath,amssymb,mathpazo}
\usepackage[scaled=.92]{helvet}
\renewcommand{\ttdefault}{lmtt}
\usepackage{microtype,booktabs,array,xcolor,titlesec,fancyhdr,enumitem}
\usepackage[unicode,hidelinks]{hyperref}
\definecolor{navy}{HTML}{132F48}
\definecolor{accent}{HTML}{00675F}
\definecolor{ink}{HTML}{143332}
\definecolor{Brick}{HTML}{AE4D2B}\definecolor{rule}{HTML}{A4BABC}
\hypersetup{pdfauthor={Koji Okino, SD Lab LLC},pdftitle={Generative Structural Theory v2.143 — Double Order Reversals in Shortest Restart Counts, an Eventual Two-Reversal Bound in the Interior, and Shortest-Chain Counts for Every 221-Arm Pool},pdfsubject={Generative Structural Theory v2.143 — Double Order Reversals in Shortest Restart Counts, an Eventual Two-Reversal Bound in the Interior, and Shortest-Chain Counts for Every 221-Arm Pool},pdfkeywords={Optimal coverage lotteries, shortest paths, order reversals, binomial basis, saddle point method, sign variations, rank persistence, minimal strong digraphs}}
\setcounter{secnumdepth}{-1}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4.8pt}
\setlength{\emergencystretch}{1.3em}
\newcommand{\tightlist}{}
\setlist[enumerate]{leftmargin=1.8em,label={[\arabic*]},topsep=3pt,itemsep=3pt,parsep=0pt}
\titleformat{\subsection}{\color{navy}\Large\bfseries}{}{0pt}{}
\titleformat{\subsubsection}{\color{accent}\large\bfseries}{}{0pt}{}
\titlespacing*{\subsection}{0pt}{9pt}{3pt}
\titlespacing*{\subsubsection}{0pt}{7pt}{2pt}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\footnotesize\color{navy}\bfseries GENERATIVE STRUCTURAL THEORY\quad\textcolor{accent}{v2.143}}
\fancyhead[R]{\sffamily\footnotesize\color{navy}Koji Okino\quad / \quad SD Lab LLC}
\fancyfoot[L]{\sffamily\footnotesize\color{navy}\href{https://doi.org/10.5281/zenodo.25003345}{DOI 10.5281/zenodo.25003345}\quad\textcolor{accent}{\textbar}\quad CC BY 4.0}
\fancyfoot[R]{\sffamily\small\color{accent}\bfseries\thepage}
\renewcommand{\headrule}{\hbox to\headwidth{\color{rule}\leaders\hrule height .45pt\hfill}}
\renewcommand{\footrule}{\hbox to\headwidth{\color{rule}\leaders\hrule height .45pt\hfill}\vskip 5pt}
\raggedbottom
\begin{document}
\color{ink}\fontsize{11.55}{15.55}\selectfont
\setlength{\abovedisplayskip}{5pt}\setlength{\belowdisplayskip}{5pt}
\setlength{\abovedisplayshortskip}{3pt}\setlength{\belowdisplayshortskip}{4pt}
\pdfbookmark[1]{Generative Structural Theory v2.143}{gst143}
{\raggedright\color{navy}\fontsize{18.5}{22}\selectfont\bfseries TITLE\par}
\vspace{3pt}
{\sffamily\small \textbf{Koji Okino}\quad / \quad SD Lab LLC\qquad \href{https://orcid.org/0009-0003-9273-9813}{ORCID 0009-0003-9273-9813}\\
December 10, 2026\qquad \href{https://doi.org/10.5281/zenodo.25003345}{DOI 10.5281/zenodo.25003345}\qquad Preprint\qquad CC BY 4.0\par}
'''
s=(root/'PROOF_en.md').read_text(encoding='utf8')
title=s.splitlines()[2][3:]
s=s[s.index('### Abstract'):]
s=re.sub(r'(?m)(?:^\|[^\n]*\|\n)+',table,s)
body=sp.run(['pandoc','-f','markdown+tex_math_single_backslash','-t','latex','--wrap=none'],input=s,encoding='utf8',capture_output=True,check=True).stdout
body=body.replace(r'\subsubsection{Abstract}',r'\subsection{Abstract}')
body=re.sub(r"DOI (10[.]5281/zenodo[.][0-9]+)",lambda m:r"\href{https://doi.org/"+m[1]+"}{"+m[0]+"}",body)
body=body.replace(r'\subsubsection{References}',r'\subsubsection{References}\small')
body=body.replace(r"\input{degree12plot.tex}",figure())
tex=head.replace('TITLE',title)+body+'\n'+r'\end{document}'
with TemporaryDirectory() as d:
    work=Path(d)
    (work/'paper.tex').write_text(tex,encoding='utf8')
    env=dict(os.environ,SOURCE_DATE_EPOCH='1796860800',FORCE_SOURCE_DATE='1')
    for _ in range(2):
        r=sp.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','paper.tex'],cwd=d,env=env,capture_output=True)
        if r.returncode:
            print(r.stdout.decode(errors='replace')[-2000:])
            raise RuntimeError('pdfLaTeX failed')
    for l in (work/'paper.log').read_text(errors='replace').splitlines():
        if 'Overfull' in l or 'Warning' in l or 'Output written' in l:print(l)
    shutil.copyfile(work/'paper.pdf',root/'GST_v2.143_EN.pdf')

