"""Compare the manuscript's printed serial operations with every CSV state."""
from budget import ROOT,cap
from itertools import permutations
import csv,io,json,re,sys

ORDERS=[''.join(o) for o in permutations('ABCD')]
CORE=['ABCD','ACBD','ACDB','ADCB','CABD','CADB','CBAD']

def section(text,level):
    a=re.search(r'^'+re.escape(level)+r' 7\. .*$',text,re.M)
    b=re.search(r'^'+re.escape(level)+r' 8\. .*$',text,re.M)
    assert a and b and a.end()<b.start(),'Missing serial-example section'
    return text[a.end():b.start()]

def read_states(raw):
    reader=csv.DictReader(io.StringIO(raw))
    assert reader.fieldnames==['step','tickets',*ORDERS]
    rows=[{k:int(v) for k,v in r.items()} for r in reader]
    assert len(rows)==13
    for i,r in enumerate(rows):
        x=[r[o] for o in ORDERS];n=r['tickets']
        assert r['step']==i and min(x)>=0 and sum(x)==n and 14<=n<=20
        a=2*n//3;b=max(j for j in range(n+1) if j+(j+1)//2+(j+2)//3<=n)
        req=(a,(a+1)//2,b,(b+1)//2,(b+2)//3,a,(a+1)//2)
        hits=[0]*7
        for o,m in zip(ORDERS,x):
            pair=set(o[:2]);triple=set(o[:3])
            col=(o[0]=='C',o[0]=='A',pair==set('AC'),pair==set('AB'),
                 pair in (set('AD'),set('BC')),triple==set('ABC'),triple==set('ACD'))
            hits=[v+m*c for v,c in zip(hits,col)]
        assert all(v>=t for v,t in zip(hits,req)),('Invalid CSV state',i)
    assert [rows[0][o] for o in CORE]==[4,0,1,0,2,4,3]
    assert [rows[-1][o] for o in CORE]==[4,1,0,0,1,5,3]
    return rows

def operations(rows):
    out=[]
    for a,b in zip(rows,rows[1:]):
        delta=[(o,b[o]-a[o]) for o in ORDERS if b[o]!=a[o]]
        assert len(delta)==1 and abs(delta[0][1])==1
        o,d=delta[0];out.append(('+' if d==1 else '-')+o)
    return out

def check_printed(block,expected,rows,name):
    ops=re.findall(r'(?<![A-Z])[+-][ABCD]{4}(?![A-Z])',block)
    assert ops==expected,(name,'Printed operations differ from CSV',ops)
    state={o:rows[0][o] for o in ORDERS}
    for step,op in enumerate(ops,1):
        state[op[1:]]+=1 if op[0]=='+' else -1
        assert all(state[o]==rows[step][o] for o in ORDERS),(name,step)
    return ops

def validate(en,ja,raw):
    rows=read_states(raw);expected=operations(rows)
    assert len(expected)==12 and sum(op[0]=='+' for op in expected)==6
    assert sum(op[0]=='-' for op in expected)==6
    english=section(en,'##');japanese=section(ja,'###')
    check_printed(english,expected,rows,'English')
    check_printed(japanese,expected,rows,'Japanese')
    table=[l for l in english.splitlines() if re.match(r'^\|\s*[+-][ABCD]{4}',l)]
    assert len(table)==2
    excess=[int(x) for line in table for x in re.findall(r'\d+',line.split('|')[2])]
    assert excess==[r['tickets']-14 for r in rows[1:]]
    return dict(csv_states=13,printed_operations=expected,manuscripts_checked=2,
                intermediate_states_matched=24,additions=6,removals=6,peak_tickets=20,
                final_core=[rows[-1][o] for o in CORE],excess=excess)

def main():
    cap();assert not sys.argv[1:]
    result=validate((ROOT/'PROOF_en.md').read_text(),(ROOT/'PROOF_ja.md').read_text(),
                    (ROOT/'data/serial_example136.csv').read_text())
    print('PASS printed serial operations and all intermediate states',json.dumps(result))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
