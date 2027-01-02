"""Generate the vector figure from exact block sums. Only the plot is rounded."""
from pathlib import Path
import sys
from support import block_prefix, aggregate, previous
from pc_limit import limit_pc

def draw():
    limit_pc()
    q,Q=591161,10154450
    lo,hi=q-1,Q-1
    cv=previous.initialize()
    base=aggregate(lo,cv)
    def xy(h):
        A=base+block_prefix(h,104713,q,Q)
        return f'({14.6*(h-lo)/(hi-lo):.5f},{(A/h**2-1)*.72:.5f})'
    hvals=sorted({lo+i*(hi-lo)//600 for i in range(601)}|{1125630,1182321,1000000})
    lines=[r'\begin{center}\begin{tikzpicture}[x=1cm,y=1cm,font=\sffamily\scriptsize]',
        r'\foreach \v in {1,2,3,4,5}{\draw[grid,thin] (0,{(\v-1)*.72}) -- (14.6,{(\v-1)*.72});\node[anchor=east,text=shade] at (-.08,{(\v-1)*.72}) {\v};}',
        r'\node[anchor=west,text=ink] at (0,3.32) {\bfseries $A(H)/H^2$};',
        r'\draw[teal,line width=1.25pt,line join=round] plot coordinates {']
    lines.extend(xy(h) for h in hvals)
    lines.append('};')
    for h,t,anchor in [(lo,'0.591','west'),(2000000,'2','center'),(4000000,'4','center'),(6000000,'6','center'),(8000000,'8','center'),(hi,'10.154','east')]:
        x=14.6*(h-lo)/(hi-lo)
        lines.append(rf'\draw[shade] ({x:.5f},0)--++(0,-.07);\node[anchor={anchor},text=shade] at ({x:.5f},-.29) {{{t}}};')
    lines.extend([r'\fill[amber] '+xy(1125630)+r' circle (2.3pt);',
        r'\node[anchor=west,text=amber] at (1.12,3.12) {\bfseries 5.010564 at $H=1{,}125{,}630$};',
        r'\node[anchor=east,text=shade] at (14.6,3.28) {$H$ in millions};',
        r'\end{tikzpicture}\end{center}',
        r'{\small\color{shade}\textbf{Figure 1.} The normalized count from $q-1$ to $Q-1$, with $q=591{,}161$ and $Q=10{,}154{,}450$. The line joins 604 sampled values. The marked peak was located by a separate integer scan.}'])
    assert len(hvals)==604
    return ('\n'.join(lines)+'\n').encode('ascii')
if __name__=='__main__':
    out=Path(__file__).resolve().parents[1]/'source/curve.tex'
    data=draw()
    if sys.argv[1:]==['--write']:out.write_bytes(data)
    elif out.read_bytes()!=data:raise ValueError('Figure mismatch')
    else: print('604 figure samples and plotting instructions match.')
