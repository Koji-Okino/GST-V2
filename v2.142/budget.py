"""Calculation limit used by the verification and generation drivers."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'continuation'))
from pc_limit import limit_pc,BUDGET
def cap():
    limit_pc()
    if sys.platform.startswith('linux'):
        import resource
        lim=min([BUDGET]+[x for x in resource.getrlimit(resource.RLIMIT_AS) if x!=resource.RLIM_INFINITY])
        resource.setrlimit(resource.RLIMIT_AS,(lim,lim))
