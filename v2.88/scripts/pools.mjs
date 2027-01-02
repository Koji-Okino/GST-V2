import fs from 'node:fs';
import assert from 'node:assert/strict';
import {count,encodeTiming,timingChecks,str} from './exact.mjs';
function record(name,value) {
 const path=new URL('../data/'+name,import.meta.url);
 const text=typeof value==='string'?value:JSON.stringify(str(value),null,2)+'\n';
 if(process.argv.includes('--write'))fs.writeFileSync(path,text);
 else assert.equal(fs.readFileSync(path,'utf8'),text,name);
}
const {weights,...pool}=count(111);
const arcs=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<111;u++)for(let v=0;v<111;v++){
 if(u===v||v===(u+1)%111)continue;
 const family=u===0||v===0?'incident':u<v?'forward':u===110&&v===1?'double':u===110||v===1?'single':'interior';
 const span=family==='incident'?(u===0?v:111-u):Math.abs(u-v);
 arcs.push([u,v,family,span,weights[family+'_'+span]].join('\t'));
}
assert.equal(arcs.length-1,12099);
assert.equal(pool.nBins,18632460);
record('pools.json',pool);
record('arcs.tsv',arcs.join('\n')+'\n');
record('timing_profiles.tsv',encodeTiming(111));
record('timing_checks.json',timingChecks());
const small=[76n,2128n,100620n,6976836n,661889160n,82184106600n];
small.forEach((x,i)=>assert.equal(count(5+2*i).full,x));
assert.equal(count(109).ratio.join('/'),'4006467075548171841984234109648848775808069381812417/523848693123491280483575506067215424870279216400');
console.log('111-arm pool tally, timing profiles, 107 interior spans, five-arm graph and preceding totals verified.');
