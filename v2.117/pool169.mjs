import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(169);
const checks=timingChecks(169);
const profiles=encodeTiming(169);
assert.equal(summary.nArcs,169*167);
assert.equal(summary.profiles,665);
assert.equal(summary.nBins,169*167*85*84/2);
assert.equal(checks.checkedArms,169);
assert.equal(checks.distinctInteriorWeights169,165);
assert.equal(checks.interiorArcs169,13695);
const output={summary,checks,integerEntries:summary.profiles*3570,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded169.json',direct_stream_report:'expanded169.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool169.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing169_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(167);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<167;u++)for(let v=0;v<167;v++){
  if(u===v||v===(u+1)%167)continue;
  const f=!u||!v?'incident':u<v?'forward':u===166&&v===1?'double':u===166||v===1?'single':'interior';
  const d=f==='incident'?(v-u+167)%167:Math.abs(v-u);
  rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv',rows.join('\n')+'\n','b33d8d5dcaba2431f3bd6597f2c59aa296b135fafaf0e9e40b0707072c6651d7'],
 ['timing167_profiles.tsv',encodeTiming(167),'8c089f59b2786b85a5daad64c599d074271f1d06b553258b7df7915243441cff']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
   const path=process.argv[process.argv.indexOf('--old')+1];
   const {join}=await import('node:path');
   assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
   console.log('167 arms',name,'BYTE_EQUAL');
 }else console.log('167 arms',name,'SHA256_EQUAL');
}
