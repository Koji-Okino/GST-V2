"""Typeset the English proof with XeLaTeX in an external build directory."""
from pathlib import Path
import re,subprocess,sys,shutil,tempfile,argparse
ROOT=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser()
ap.add_argument('--work-dir',type=Path)
ap.add_argument('--tex-only',action='store_true')
a=ap.parse_args()
work=(a.work_dir or Path(tempfile.mkdtemp(prefix='gst135_'))).resolve()
work.mkdir(parents=True,exist_ok=True)
src=(ROOT/'PROOF_en.md').read_text(encoding='utf-8')
preamble=r'''\documentclass[10pt,a4paper]{article}
\usepackage{fontspec,amsmath,unicode-math,booktabs,tabularx,geometry,fancyhdr,xcolor,hyperref,needspace}
\geometry{top=22mm,bottom=22mm,left=22mm,right=22mm,headheight=21pt,headsep=13pt,footskip=26pt}
\setmainfont{Latin Modern Roman}
\setsansfont{Latin Modern Sans}
\setmonofont{Latin Modern Mono}
\setmathfont{Latin Modern Math}
\definecolor{ink}{HTML}{15283E}
\definecolor{sea}{HTML}{006960}
\definecolor{hint}{HTML}{496274}
\definecolor{rulegrey}{HTML}{9BB1B6}
\hypersetup{pdfauthor={Koji Okino},pdftitle={PAPERTITLE},pdfsubject={DOI 10.5281/zenodo.24938466},colorlinks=true,urlcolor=sea,linkcolor=ink}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\small\bfseries\color{sea}GST\quad / \quad v2.135}
\fancyhead[R]{\sffamily\small\color{hint}Koji Okino\quad · \quad SD Lab LLC}
\fancyfoot[L]{\sffamily\footnotesize\color{hint}10.5281/zenodo.24938466}
\fancyfoot[R]{\sffamily\small\bfseries\color{sea}\thepage}
\renewcommand{\headrule}{\hbox to\headwidth{\color{rulegrey}\leaders\hrule height .45pt\hfill}}
\setlength{\parindent}{0pt}\setlength{\parskip}{5pt plus 1pt minus .8pt}
\setlength{\abovedisplayskip}{5pt}\setlength{\belowdisplayskip}{5pt}
\setlength{\abovedisplayshortskip}{3pt}\setlength{\belowdisplayshortskip}{4pt}
\setlength{\emergencystretch}{16pt}
\newcounter{sectionbookmark}\newcommand{\major}[1]{\stepcounter{sectionbookmark}\phantomsection\pdfbookmark[1]{#1}{sect\thesectionbookmark}{\sffamily\bfseries\color{ink}\fontsize{17}{20}\selectfont #1\par}\vspace{3pt}}
\newcommand{\minor}[1]{\par\vspace{5pt}{\sffamily\bfseries\color{sea}\fontsize{12.3}{14.5}\selectfont #1\par}\nopagebreak}
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\begin{document}
\color{ink}\fontsize{10.2}{12.7}\selectfont
'''
def fmt(s):
    chunks=re.split(r'(\\\(.*?\\\))',s)
    for j in range(0,len(chunks),2):
        x=chunks[j].replace('{',r'\{').replace('}',r'\}').replace('→',r'\(\to\)').replace('&',r'\&').replace('_',r'\_').replace('%',r'\%')
        x=re.sub(r'\*\*(.+?)\*\*',r'{\\bfseries\\color{sea} \1}',x)
        x=re.sub(r'\x60([^\x60]+)\x60',lambda m:r'\texttt{'+m[1].replace('--','-{}-')+'}',x)
        chunks[j]=x
    return ''.join(chunks)
specs=['l r Y','Y l l r','Y r r','l Y Y','l Y Y','Y r r r r']
title=src.splitlines()[2][3:]
out=[preamble.replace('PAPERTITLE','Generative Structural Theory v2.135 — '+title)]
i=0;t=0;lines=src.splitlines()
math=False
while i<len(lines):
    s=lines[i].strip();i+=1
    if s.startswith('# '):
        out.append(r'\pdfbookmark[0]{Generative Structural Theory v2.135}{title}{\sffamily\bfseries\large\color{sea} '+s[2:]+r'\par}\vspace{5pt}')
    elif s=='## '+title:
        out.append(r'{\sffamily\bfseries\fontsize{18.5}{21.5}\selectfont\raggedright '+title+r'\par}\vspace{4pt}')
        out.append(r'{\sffamily\fontsize{10.6}{13.5}\selectfont '+r'\\'.join(lines[j].strip() for j in [i+1,i+2,i+3])+r'\par}\vspace{4pt}{\color{sea}\hrule height 1pt}\vspace{3pt}')
        i+=4
    elif s.startswith('## '):
        out.append(r'\clearpage' if s.startswith(('## 7.', '## 8.', '## 9.')) else r'\par\vspace{8pt}\Needspace{10\baselineskip}')
        out.append(r'\major{'+fmt(s[3:])+'}')
        if s.startswith(('## 9.',)):out.append(r'\fontsize{10.1}{12.3}\selectfont\setlength{\parskip}{4pt}')
        elif s.startswith(('## 2.', '## 5.', '## 6.', '## 7.')):out.append(r'\fontsize{10.2}{12.7}\selectfont\setlength{\parskip}{4pt}')
        else:out.append(r'\fontsize{10.2}{12.7}\selectfont\setlength{\parskip}{4pt}')
    elif s.startswith('### '):out.append(r'\minor{'+s[4:]+'}')
    elif s.startswith('|'):
        rows=[s]
        while i<len(lines) and lines[i].startswith('|'):
            if not lines[i].startswith('|:') and not lines[i].startswith('|--'):rows.append(lines[i])
            i+=1
        spec=specs[t];t+=1
        out.append(r'\par\vspace{4pt}\begingroup\setlength{\parskip}{0pt}\fontsize{10}{12.1}\selectfont\renewcommand{\arraystretch}{'+('1.32' if t<=7 else '1.27')+r'}\setlength{\tabcolsep}{6pt}\begin{tabularx}{\linewidth}{@{}'+spec+r'@{}}\toprule')
        for j,row in enumerate(rows):
            cells=[fmt(x.strip()) for x in row[1:-1].split('|')]
            if j==0:cells=[r'\leavevmode{\sffamily\bfseries\color{sea} '+x+'}' for x in cells]
            out.append(' & '.join(cells)+r'\\'+(r'\midrule' if j==0 else ''))
        out.append(r'\bottomrule\end{tabularx}\par\endgroup\vspace{2pt}')
    elif s==r'\[':math=True;out.append(s)
    elif s==r'\]':math=False;out.append(s)
    elif math:out.append(s)
    elif re.match(r'^\d+\. Okino',s):
        out.append(r'{\raggedright\hangindent=15pt\fontsize{9.35}{11.2}\selectfont '+fmt(s).replace('DOI 10.',r'\mbox{DOI~10.')+'}'+r'\par}')
    elif s:
        if s.startswith(('The following four exchanges','**Proof.** To analyze cost')):out.append(r'\Needspace{9\baselineskip}')
        out.append(fmt(s).replace('□', r'\hfill\rule{0.7ex}{0.7ex}'))
    else:out.append('')
out.append(r'\end{document}')
(work/'gst135.tex').write_text('\n'.join(out),encoding='utf-8')
if not a.tex_only:
    if not (work/'xelatex.fmt').exists() and subprocess.run(['kpsewhich','xelatex.fmt'],stdout=subprocess.PIPE).returncode:
        subprocess.run(['xetex','-ini','-etex','-interaction=nonstopmode','-jobname=xelatex','-progname=xelatex','xelatex.ini'],cwd=work,check=True)
    for _ in range(2):
        subprocess.run(['xelatex','-halt-on-error','-interaction=nonstopmode','gst135.tex'],cwd=work,check=True)
    shutil.copyfile(work/'gst135.pdf',ROOT/'GST_v2.135_EN.pdf')
