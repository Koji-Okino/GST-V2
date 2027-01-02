import fs from 'node:fs';
import assert from 'node:assert/strict';
import {count,encodeTiming,timingChecks,str} from './exact.mjs';
function record(name,value) {
 const path=new URL('../data/'+name,import.meta.url);
 const text=typeof value==='string'?value:JSON.stringify(str(value),null,2)+'\n';
 if(process.argv.includes('--write'))fs.writeFileSync(path,text);
 else assert.equal(fs.readFileSync(path,'utf8'),text,name);
}
const {weights,...pool}=count(109);
const arcs=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<109;u++)for(let v=0;v<109;v++){
 if(u===v||v===(u+1)%109)continue;
 const family=u===0||v===0?'incident':u<v?'forward':u===108&&v===1?'double':u===108||v===1?'single':'interior';
 const span=family==='incident'?(u===0?v:109-u):Math.abs(u-v);
 arcs.push([u,v,family,span,weights[family+'_'+span]].join('\t'));
}
assert.equal(arcs.length-1,11663);
assert.equal(pool.nBins,17319555);
record('pools.json',pool);
record('arcs.tsv',arcs.join('\n')+'\n');
record('timing_profiles.tsv',encodeTiming(109));
record('timing_checks.json',timingChecks());
const small=[76n,2128n,100620n,6976836n,661889160n,82184106600n];
small.forEach((x,i)=>assert.equal(count(5+2*i).full,x));
assert.equal(count(107).ratio.join('/'),'54073799032708961214447911924960550789439822327/7341664699442139361527921382880988612829200');
console.log('109-arm pool tally, timing profiles, 105 interior spans, five-arm graph and preceding totals verified.');
