import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(151);
const checks=timingChecks(151);
const profiles=encodeTiming(151);
assert.equal(summary.nArcs,151*149);
assert.equal(summary.profiles,593);
assert.equal(summary.nBins,151*149*76*75/2);
assert.equal(checks.checkedArms,151);
assert.equal(checks.distinctInteriorWeights151,147);
assert.equal(checks.interiorArcs151,10878);
const output={summary,checks,integerEntries:summary.profiles*2850,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded151.json',direct_stream_report:'expanded151.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool151.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing151_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(149);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<149;u++)for(let v=0;v<149;v++){
  if(u===v||v===(u+1)%149)continue;
  const f=!u||!v?'incident':u<v?'forward':u===148&&v===1?'double':u===148||v===1?'single':'interior';
  const d=f==='incident'?(v-u+149)%149:Math.abs(v-u);
  rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv',rows.join('\n')+'\n','92a8ddd0f737461f40365088e720719ed1e7e67821084ce2a6411f3301ec68a1'],
 ['timing_profiles.tsv',encodeTiming(149),'f7cf5e25b4a26fce721d3ad39a211952d763f1fb311dc8f13d88e98bbc2b86a2']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
   const path=process.argv[process.argv.indexOf('--old')+1];
   const {join}=await import('node:path');
   assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
   console.log('149 arms',name,'BYTE_EQUAL');
 }else console.log('149 arms',name,'SHA256_EQUAL');
}
