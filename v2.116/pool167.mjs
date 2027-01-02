import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(167);
const checks=timingChecks(167);
const profiles=encodeTiming(167);
assert.equal(summary.nArcs,167*165);
assert.equal(summary.profiles,657);
assert.equal(summary.nBins,167*165*84*83/2);
assert.equal(checks.checkedArms,167);
assert.equal(checks.distinctInteriorWeights167,163);
assert.equal(checks.interiorArcs167,13366);
const output={summary,checks,integerEntries:summary.profiles*3486,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded167.json',direct_stream_report:'expanded167.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool167.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing167_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(165);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<165;u++)for(let v=0;v<165;v++){
  if(u===v||v===(u+1)%165)continue;
  const f=!u||!v?'incident':u<v?'forward':u===164&&v===1?'double':u===164||v===1?'single':'interior';
  const d=f==='incident'?(v-u+165)%165:Math.abs(v-u);
  rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv',rows.join('\n')+'\n','e26e10d3fb0f2bdadc70e7582f5ead26139c422393c93712d6e3a8385b882b6e'],
 ['timing165_profiles.tsv',encodeTiming(165),'915e8a83077767ebf96a5071607f148eec25d9521e96bef2552ff35a8836bff6']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
   const path=process.argv[process.argv.indexOf('--old')+1];
   const {join}=await import('node:path');
   assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
   console.log('165 arms',name,'BYTE_EQUAL');
 }else console.log('165 arms',name,'SHA256_EQUAL');
}
