"""Generate the sampled record-crossing plot. Rendering never decides ranks or extrema."""
from pathlib import Path
import csv,json,sys
from support import alternate
from pc_limit import limit_pc
ROOT=Path(__file__).resolve().parents[1]
def draw():
    crossing=json.loads((ROOT/'data/checks.json').read_bytes())['crossing']
    p,q,Q=crossing['block']
    with (ROOT/'data/interval_extrema.tsv').open(encoding='ascii',newline='') as f:
        row=next(r for r in csv.DictReader(f,delimiter='\t') if int(r['q'])==q)
    T=int(row['A_before_q'])
    def ratio(h):return (T+alternate(h,p,q,Q))/(h*h)
    peak=int(row['max_H'])
    R=crossing['first_strict_record']
    old=crossing['previous_A']/crossing['previous_H']**2
    pts=sorted({q+3*q*i//240 for i in range(241)}|{R,peak,2*q-1})
    def xy(h):return f'({h/q-1:.7f},{ratio(h):.7f})'
    lines=[r'\begin{tikzpicture}[x=4.75cm,y=.395cm,font=\sffamily\footnotesize]',
           r'\foreach \y in {0,2,4,6,8,10,12}{\draw[grid,thin] (0,\y)--(3,\y);\node[left,text=shade] at (0,\y){\y};}',
           r'\foreach \x/\s in {0/1,.5/1.5,1/2,1.5/2.5,2/3,2.5/3.5,3/4}{\node[below,text=shade] at (\x,0){\s};}',
           r'\draw[draw=shade] (0,12)--(0,0)--(3,0);',
           r'\node[above right,text=ink] at (0,12){$B(H)$};',
           r'\node[below,text=ink] at (1.5,-.8){Position $H/q$};',
           r'\draw[amber,dashed,thick] (0,'+f'{old:.7f})--(3,{old:.7f})'+r' node[below left,text=amber]{Previous record 5.010564};',
           r'\draw[teal,line width=1.3pt,line join=round] plot coordinates {'+' '.join(map(xy,pts))+'};',
           r'\fill[amber] '+xy(R)+r' circle (2.4pt) node[below right,text=amber]{First crossing};',
           r'\fill[teal] '+xy(peak)+r' circle (2.4pt) node[above right,text=teal]{Block maximum 10.508341};',
           r'\end{tikzpicture}']
    return '\n'.join(lines)+'\n'
if __name__=='__main__':
    limit_pc()
    path=ROOT/'source/curve.tex'
    if sys.argv[1:]==['--write']:path.write_bytes(draw().encode('ascii'))
    elif path.read_bytes()!=draw().encode('ascii'):raise ValueError('Plot data mismatch')
