import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(163);
const checks=timingChecks(163);
const profiles=encodeTiming(163);
assert.equal(summary.nArcs,163*161);
assert.equal(summary.profiles,641);
assert.equal(summary.nBins,163*161*82*81/2);
assert.equal(checks.checkedArms,163);
assert.equal(checks.distinctInteriorWeights163,159);
assert.equal(checks.interiorArcs163,12720);
const output={summary,checks,integerEntries:summary.profiles*3321,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded163.json',direct_stream_report:'expanded163.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool163.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing163_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(161);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<161;u++)for(let v=0;v<161;v++){
  if(u===v||v===(u+1)%161)continue;
  const f=!u||!v?'incident':u<v?'forward':u===160&&v===1?'double':u===160||v===1?'single':'interior';
  const d=f==='incident'?(v-u+161)%161:Math.abs(v-u);
  rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv',rows.join('\n')+'\n','9b4c9bef058115772573930835b508897b4db1c716080e053829b7c33e170091'],
 ['timing161_profiles.tsv',encodeTiming(161),'ef1f72030488d33fac1b1d91ad21fa9469c4d41a0f79605e43afc27578964707']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
   const path=process.argv[process.argv.indexOf('--old')+1];
   const {join}=await import('node:path');
   assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
   console.log('161 arms',name,'BYTE_EQUAL');
 }else console.log('161 arms',name,'SHA256_EQUAL');
}
