import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(155);
const checks=timingChecks(155);
const profiles=encodeTiming(155);
assert.equal(summary.nArcs,155*153);
assert.equal(summary.profiles,609);
assert.equal(summary.nBins,155*153*78*77/2);
assert.equal(checks.checkedArms,155);
assert.equal(checks.distinctInteriorWeights155,151);
assert.equal(checks.interiorArcs155,11476);
const output={summary,checks,integerEntries:summary.profiles*3003,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded155.json',direct_stream_report:'expanded155.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool155.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing155_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(153);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<153;u++)for(let v=0;v<153;v++){
  if(u===v||v===(u+1)%153)continue;
  const f=!u||!v?'incident':u<v?'forward':u===152&&v===1?'double':u===152||v===1?'single':'interior';
  const d=f==='incident'?(v-u+153)%153:Math.abs(v-u);
  rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv',rows.join('\n')+'\n','86b11802722270b6abd1117aa10de85caa811dfbbc87d1d89d36f2d1f66e2939'],
 ['timing153_profiles.tsv',encodeTiming(153),'4bcbd1bbab760fdb4d59954771addf5783f075814b3480596b3f11a276fc7df7']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
   const path=process.argv[process.argv.indexOf('--old')+1];
   const {join}=await import('node:path');
   assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
   console.log('153 arms',name,'BYTE_EQUAL');
 }else console.log('153 arms',name,'SHA256_EQUAL');
}
