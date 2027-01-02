"""Typeset PROOF_en.md with Pandoc and XeLaTeX; keep build files outside the package."""
import argparse
import json
import re
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument('--output', type=Path, default=ROOT / 'GST_v2.124_EN.pdf')
args = ap.parse_args()
source = (ROOT / 'PROOF_en.md').read_text(encoding='utf-8')
# Typeset the title block separately; the mathematical body is unchanged.
body = source[source.index('### Abstract'):]
body = body.replace('### Abstract', '## Abstract', 1)
ast = json.loads(subprocess.check_output(
    ['pandoc', '-f', 'markdown+tex_math_single_backslash-smart', '-t', 'json'],
    input=body.encode('utf-8')))
widths = iter([
    [0.10, 0.66, 0.24],
    [0.12, 0.38, 0.16, 0.34],
    [0.09, 0.16, 0.16, 0.16, 0.22, 0.21],
    [0.09, 0.30, 0.61],
    [0.50, 0.50],
    [0.26, 0.10, 0.22, 0.22, 0.20],
])
tables = 0
for block in ast['blocks']:
    if block['t'] == 'Header':
        block['c'][0] = 1
    if block['t'] == 'Table':
        w = next(widths)
        specs = block['c'][2]
        assert len(specs) == len(w)
        for spec, width in zip(specs, w):
            spec[1] = {'t': 'ColWidth', 'c': width}
        tables += 1
assert tables == 6
latex = subprocess.check_output(
    ['pandoc', '-f', 'json', '-t', 'latex', '--wrap=none', '--no-highlight'],
    input=json.dumps(ast).encode('utf-8')).decode('utf-8')
latex = re.sub(r'DOI (10\.5281/zenodo\.\d+)',
               lambda m: 'DOI \\mbox{' + m[1] + '}', latex)
latex = latex.replace(r'\section{References}\label{references}',
                      '\\section{References}\\label{references}\n\\raggedright')
pieces = latex.split(r'\begin{longtable}')
assert len(pieces) == 7
latex = pieces[0]
for number, piece in enumerate(pieces[1:], 1):
    if number == 6:
        latex += '\\Needspace{9\\baselineskip}\n'
    latex += r'\begin{longtable}' + piece
preamble = (ROOT / 'paper' / 'preamble.tex').read_text(encoding='utf-8')
subtitle = source.splitlines()[2].removeprefix('## ')
title = r'''\begin{center}
{\Large\bfseries Generative Structural Theory v2.124\par}
\vspace{0.5em}
{\large\bfseries ''' + subtitle + r'''\par}
\vspace{0.8em}
Koji Okino\quad $\cdot$\quad SD Lab LLC\\[0.2em]
\small ORCID 0009-0003-9273-9813\\
7 December 2026\quad $\cdot$\quad DOI 10.5281/zenodo.24891378
\end{center}
\vspace{0.3em}
'''
document = preamble + '\n\\begin{document}\n' + title + latex + '\n\\end{document}\n'
with tempfile.TemporaryDirectory(prefix='gst124-pdf-') as tmp:
    work = Path(tmp)
    tex = work / 'GST_v2.124_EN.tex'
    tex.write_text(document, encoding='utf-8')
    for _ in range(2):
        run = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', tex.name],
                             cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if run.returncode:
            print(run.stdout.decode('utf-8', errors='replace'))
            raise SystemExit(run.returncode)
    log = tex.with_suffix('.log').read_text(errors='replace')
    issues = [line for line in log.splitlines()
              if any(t in line for t in ('Missing character:', 'Overfull \\hbox', 'Overfull \\vbox'))]
    for line in issues:
        print(line)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(tex.with_suffix('.pdf').read_bytes())
    print('PDF', args.output, args.output.stat().st_size, 'bytes;', len(issues), 'layout warnings')
    if issues:
        raise SystemExit('Resolve layout warnings before delivery')
