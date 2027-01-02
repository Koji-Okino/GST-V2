import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(157);
const checks=timingChecks(157);
const profiles=encodeTiming(157);
assert.equal(summary.nArcs,157*155);
assert.equal(summary.profiles,617);
assert.equal(summary.nBins,157*155*79*78/2);
assert.equal(checks.checkedArms,157);
assert.equal(checks.distinctInteriorWeights157,153);
assert.equal(checks.interiorArcs157,11781);
const output={summary,checks,integerEntries:summary.profiles*3081,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded157.json',direct_stream_report:'expanded157.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool157.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing157_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(155);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<155;u++)for(let v=0;v<155;v++){
  if(u===v||v===(u+1)%155)continue;
  const f=!u||!v?'incident':u<v?'forward':u===154&&v===1?'double':u===154||v===1?'single':'interior';
  const d=f==='incident'?(v-u+155)%155:Math.abs(v-u);
  rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv',rows.join('\n')+'\n','b25fa4bb853db373e8d4e4da78f8a4d83b8cddf0692d6c1dc6fba47844529e49'],
 ['timing155_profiles.tsv',encodeTiming(155),'42d6720aca8c35d61e0944583731a1f57ba58150e2c00d39a7a2f152ad40dc8c']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
   const path=process.argv[process.argv.indexOf('--old')+1];
   const {join}=await import('node:path');
   assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
   console.log('155 arms',name,'BYTE_EQUAL');
 }else console.log('155 arms',name,'SHA256_EQUAL');
}
