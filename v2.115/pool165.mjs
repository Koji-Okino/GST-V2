import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(165);
const checks=timingChecks(165);
const profiles=encodeTiming(165);
assert.equal(summary.nArcs,165*163);
assert.equal(summary.profiles,649);
assert.equal(summary.nBins,165*163*83*82/2);
assert.equal(checks.checkedArms,165);
assert.equal(checks.distinctInteriorWeights165,161);
assert.equal(checks.interiorArcs165,13041);
const output={summary,checks,integerEntries:summary.profiles*3403,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded165.json',direct_stream_report:'expanded165.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool165.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing165_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(163);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<163;u++)for(let v=0;v<163;v++){
  if(u===v||v===(u+1)%163)continue;
  const f=!u||!v?'incident':u<v?'forward':u===162&&v===1?'double':u===162||v===1?'single':'interior';
  const d=f==='incident'?(v-u+163)%163:Math.abs(v-u);
  rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv',rows.join('\n')+'\n','23c09d0f03002c2e6806c8877d07e2c4b5b38794324265e5c5e0fa9605199c7a'],
 ['timing163_profiles.tsv',encodeTiming(163),'e5e0a674168bfe96202ebb84fc972c4bb2f7604452d320e99975559e0918b981']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
   const path=process.argv[process.argv.indexOf('--old')+1];
   const {join}=await import('node:path');
   assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
   console.log('163 arms',name,'BYTE_EQUAL');
 }else console.log('163 arms',name,'SHA256_EQUAL');
}
