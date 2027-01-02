"""Show the two local crossings using exact rational differences before plotting."""
import argparse
from fractions import Fraction
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from correction import evaluate
from runner import endpoint_error

def contrasts(m):
    _,z,_,_,a=evaluate(m,2)
    end=[endpoint_error(m)]
    for offset in (30,29):
        _,ex,_,_,ap=evaluate(m,2*m-3-offset)
        end.append(ap-ex)
    return 10**9*(end[0]-abs(a-z)),10**15*(2*end[1]-end[0]-end[2])

def plot(dest):
    plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
    fig,axes=plt.subplots(1,2,figsize=(8.8,2.45),layout='constrained')
    for col,(ax,mid,color,label) in enumerate(zip(axes,[574,888],['#215c73','#994820'],
            [r'$10^9 (E(m,D-31)-|E(m,2)|)$',r'$10^{15}(g_{31}-g_{30})$'])):
        ms=range(mid-3,mid+3)
        x=[2*m+1 for m in ms]
        y=[float(contrasts(m)[col]) for m in ms]
        ax.axhline(0,lw=.8,color='#666')
        ax.plot(x,y,'o-',color=color,lw=1.4,ms=4)
        ax.set(xticks=x,xlabel='Number of arms',ylabel=label)
    fig.savefig(dest,dpi=210,bbox_inches='tight')
    plt.close(fig)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    plot(parser.parse_args().output)
