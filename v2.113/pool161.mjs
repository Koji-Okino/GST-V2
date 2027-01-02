import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(161);
const checks=timingChecks(161);
const profiles=encodeTiming(161);
assert.equal(summary.nArcs,161*159);
assert.equal(summary.profiles,633);
assert.equal(summary.nBins,161*159*81*80/2);
assert.equal(checks.checkedArms,161);
assert.equal(checks.distinctInteriorWeights161,157);
assert.equal(checks.interiorArcs161,12403);
const output={summary,checks,integerEntries:summary.profiles*3240,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded161.json',direct_stream_report:'expanded161.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool161.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing161_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(159);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<159;u++)for(let v=0;v<159;v++){
  if(u===v||v===(u+1)%159)continue;
  const f=!u||!v?'incident':u<v?'forward':u===158&&v===1?'double':u===158||v===1?'single':'interior';
  const d=f==='incident'?(v-u+159)%159:Math.abs(v-u);
  rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv',rows.join('\n')+'\n','3dca1ebc53179bcf1f1b44c7752bd42d4b709d6256e044f7cc608224817c1e1c'],
 ['timing159_profiles.tsv',encodeTiming(159),'02a5b92b52b94c685137c57c3dc9771180d83db5f42072537dec0db2adcef08b']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
   const path=process.argv[process.argv.indexOf('--old')+1];
   const {join}=await import('node:path');
   assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
   console.log('159 arms',name,'BYTE_EQUAL');
 }else console.log('159 arms',name,'SHA256_EQUAL');
}
