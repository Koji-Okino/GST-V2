import fs from 'node:fs';
import assert from 'node:assert/strict';
import {lastGap, cert, higher, commonDenominatorCheck, str} from './exact.mjs';

function record(file,data) {
 const path=new URL('../data/'+file,import.meta.url);
 const value=typeof data==='string'?data:JSON.stringify(str(data),null,2)+'\n';
 if(process.argv.includes('--write')) fs.writeFileSync(path,value);
 else assert.equal(fs.readFileSync(path,'utf8'),value,file);
}
const base=1035, coefficients=cert(base,[34,35,36],lastGap),boundary={};
for(const m of [1033,1034,1035,1036]) boundary[2*m+1]=lastGap(m);
assert.deepEqual(coefficients.map(a=>a.length),[46,50]);
assert.ok(coefficients.flat().every(v=>v>0n));
record('gap_certificate.json',{base,coefficients,boundary});
const rows=['arms\tnumerator\tdenominator'];
for (let m=665;m<=1036;m++) {
 const [num,den]=lastGap(m);
 assert.ok((m<base?num<0n:num>0n)&&den>0n);
 rows.push([2*m+1,num,den].join('\t'));
}
record('last_gap.tsv',rows.join('\n')+'\n');
const forecasts=['g\tobserved_arms\tmain\t293_over_10\t323_over_11'];
for(let g=13;g<=36;g++) {
 const a=Math.floor((88*g-63)/3), b=Math.floor((293*g-200)/10), c=Math.floor((323*g-239)/11);
 assert.ok(lastGap(a-1,g)[0]<0n);
 assert.ok(cert(a,[g-2,g-1,g],m=>lastGap(m,g)).flat().every(v=>v>0n));
 forecasts.push([g,2*a+1,2*a+1,2*b+1,2*c+1].join('\t'));
}
record('forecast_check.tsv',forecasts.join('\n')+'\n');
assert.equal(commonDenominatorCheck(),182);
const high=higher();
assert.ok(high.ans.slice(35).every(v=>v.base===665));
record('higher.json',high);
console.log('Verified reduced gap certificate, 372 exact fractions, 24 forecasts and',high.positive,'positive Newton coefficients.');
