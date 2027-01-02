import {deriveEndpoint, quadrant, smallRange, str} from './exact.mjs';
import fs from 'node:fs';
import assert from 'node:assert/strict';
function record(name, obj) {
 const path = new URL('../data/'+name+'.json',import.meta.url);
 if (process.argv.includes('--write')) fs.writeFileSync(path, JSON.stringify(str(obj),null,2)+'\n');
 else assert.deepEqual(JSON.parse(fs.readFileSync(path)),str(obj),name);
 console.log(name, name==='endpoint'?obj.P.length:obj);
}
const ep=deriveEndpoint();
record('endpoint',ep);
for (const [index,base] of [[1,[0,600]],[2,[1200,-84]]]) {
 const q=quadrant(...base,ep);
 assert.ok(q.every(r=>r.neg===0));
 if(index===1) assert.deepEqual(q.map(v=>v.edgeMin),[37,38]);
 record('quad'+index,q);
}
const small=smallRange(4,2397,ep);
assert.deepEqual(small.fail,[]);
assert.equal(small.neg,0);
record('small',small);
