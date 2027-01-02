import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(153);
const checks=timingChecks(153);
const profiles=encodeTiming(153);
assert.equal(summary.nArcs,153*151);
assert.equal(summary.profiles,601);
assert.equal(summary.nBins,153*151*77*76/2);
assert.equal(checks.checkedArms,153);
assert.equal(checks.distinctInteriorWeights153,149);
assert.equal(checks.interiorArcs153,11175);
const output={summary,checks,integerEntries:summary.profiles*2926,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded153.json',direct_stream_report:'expanded153.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool153.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing153_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(151);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<151;u++)for(let v=0;v<151;v++){
  if(u===v||v===(u+1)%151)continue;
  const f=!u||!v?'incident':u<v?'forward':u===150&&v===1?'double':u===150||v===1?'single':'interior';
  const d=f==='incident'?(v-u+151)%151:Math.abs(v-u);
  rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv',rows.join('\n')+'\n','809cfa56e05b44cff9570ca9d421e2426d86f2de023b5ce0469d51061018019f'],
 ['timing151_profiles.tsv',encodeTiming(151),'215a99d6eee378984b35fc893e348dfd340bf0ff28c22cfb5b0cca2579d9bdea']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
   const path=process.argv[process.argv.indexOf('--old')+1];
   const {join}=await import('node:path');
   assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
   console.log('151 arms',name,'BYTE_EQUAL');
 }else console.log('151 arms',name,'SHA256_EQUAL');
}
