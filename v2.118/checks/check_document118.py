from pathlib import Path
import json,re,csv
p=Path(__file__).resolve().parents[1];doc=(p/'PROOF_ja.md').read_text(encoding='utf-8');items=[]
def ok(name,test):
 assert test,name;items.append(name)
rows=json.loads((p/'data/strategies118.json').read_text(encoding='utf-8'))
for r in rows:
 line='|'+'|'.join(f'{r[k]:,}' for k in ('e','depth','nodes','edges','paths'))+'|'
 ok('strategy row '+str(r['e']),line in doc)
for e in range(9):
 line=f'|{e}|{32*e+17}|{34*e+17}|{3*e+5+(e>=2)}|'
 ok('cost row '+str(e),line in doc)
rank=doc.split('## 6\u3000')[1].split('## 7\u3000')[0]
for old in ('16905','2419','2423','1211','386320','1139','\u6b21\u657074','\u96a3\u63a566'):
 ok('rank stale '+old,old not in rank)
expected=[[2449,2378,69,68,67],[2451,2380,69,68,67],[2453,2382,69,68,67],[2455,2384,69,68,67],[2457,2386,68,69,68],[2459,2388,68,69,68],[2461,2390,68,69,68]]
for r in expected:ok('rank row '+str(r[0]),'|'+'|'.join(map(str,r))+'|' in rank)
ray=json.loads((p/'data/ray68.json').read_text(encoding='utf-8'))
ok('quadrants',all('|'+'|'.join(str(v) for v in (s['pos'],s['zero'],s['neg']))+'|' in rank for q in ray['quadrants'] for s in q['signs']))
ok('mixed differences',str(sum(s['pos']+s['zero']+s['neg'] for q in ray['quadrants'] for s in q['signs'])) in rank)
ok('zero base',ray['small']['endpointZero']==4 and '\u57fa\u70b9\u96f6\u306e4\u884c' in rank)
part=doc.split('## 7\u3000')[1].split('## 8\u3000')[0]
for v in (r'j\le86',r'\bmod171',r'4\cdot169!',r'L_t=172-2t','170!/2^{85}'):
 ok('pool formula '+v,v in part)
stream=json.loads((p/'data/decoded171.json').read_text(encoding='utf-8'));ok('stream digest',stream['sha256'] in part)
for k in ('size_bytes',):ok('stream '+k,f'{stream[k]:,}' in part)
ok('largest part',f'{max(x[2] for x in stream["parts"]):,}' in part)
for r in csv.DictReader((p/'data/families.tsv').read_text(encoding='utf-8').splitlines(),delimiter='\t'):
 ok('family '+r['family'],'|'+'|'.join(f'{int(r[k]):,}' for k in ('arcs','profiles','positive','zero'))+'|' in part)
wit=json.loads((p/'data/witness118.json').read_text(encoding='utf-8'))
for r in wit['readings']:
 line=f'|{r["step"]}|$I_{{{r["c"]}}}$|[{r["received"]}]|'+('['+r['true']+']' if r['error'] else '')+'|'
 ok('witness '+str(r['step']),line in doc)
ok('unresolved e9','e\\ge9' in doc and '10.5281/zenodo.24860206' in doc)
ok('no template markers','@@' not in doc)
result=dict(checks=len(items),passed=len(items),failed=0,items=items)
assert result==json.loads((p/'checks/document118.json').read_text(encoding='utf-8'));print(len(items),'document checks PASS')
