import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(159);
const checks=timingChecks(159);
const profiles=encodeTiming(159);
assert.equal(summary.nArcs,159*157);
assert.equal(summary.profiles,625);
assert.equal(summary.nBins,159*157*80*79/2);
assert.equal(checks.checkedArms,159);
assert.equal(checks.distinctInteriorWeights159,155);
assert.equal(checks.interiorArcs159,12090);
const output={summary,checks,integerEntries:summary.profiles*3160,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded159.json',direct_stream_report:'expanded159.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool159.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing159_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(157);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<157;u++)for(let v=0;v<157;v++){
  if(u===v||v===(u+1)%157)continue;
  const f=!u||!v?'incident':u<v?'forward':u===156&&v===1?'double':u===156||v===1?'single':'interior';
  const d=f==='incident'?(v-u+157)%157:Math.abs(v-u);
  rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv',rows.join('\n')+'\n','1439c639ae097786afa65e09822a668537fa6233997976f52080d66601d45ee4'],
 ['timing157_profiles.tsv',encodeTiming(157),'fbea32be7eed07e154621bcb3cd94c3a69d7aec24d05ce0e6304daff1dd7fa50']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
   const path=process.argv[process.argv.indexOf('--old')+1];
   const {join}=await import('node:path');
   assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
   console.log('157 arms',name,'BYTE_EQUAL');
 }else console.log('157 arms',name,'SHA256_EQUAL');
}
