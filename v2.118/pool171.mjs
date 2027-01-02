import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(171);
const checks=timingChecks(171);
const profiles=encodeTiming(171);
assert.equal(summary.nArcs,171*169);
assert.equal(summary.profiles,673);
assert.equal(summary.nBins,171*169*86*85/2);
assert.equal(checks.checkedArms,171);
assert.equal(checks.distinctInteriorWeights171,167);
assert.equal(checks.interiorArcs171,14028);
const output={summary,checks,integerEntries:summary.profiles*3655,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded171.json',direct_stream_report:'expanded171.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool171.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing171_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
const reference = count(169);
const rows=['tail\thead\tfamily\tspan\tweight'];
for(let u=0;u<169;u++)for(let v=0;v<169;v++){
 if(u===v||v===(u+1)%169)continue;
 const f=!u||!v?'incident':u<v?'forward':u===168&&v===1?'double':u===168||v===1?'single':'interior';
 const d=f==='incident'?(v-u+169)%169:Math.abs(v-u);
 rows.push([u,v,f,d,reference.weights[f+'_'+d]].join('\t'));
}
for(const [name,table,sha] of [['arcs.tsv', rows.join('\n')+'\n', '33e3a0d137f8f1f0c950aa825f14d4757f36e4840b1c31149085b2e545163ebf'], ['timing169_profiles.tsv', encodeTiming(169), 'f43ed393708d9aafe92c41d02d26adec1b66f7f645e45309268c61b1ab6b347b']]){
 assert.equal(createHash('sha256').update(table).digest('hex'),sha);
 if(process.argv.includes('--old')){
  const path=process.argv[process.argv.indexOf('--old')+1];
  const {join}=await import('node:path');
  assert.ok(fs.readFileSync(join(path,name)).equals(Buffer.from(table)));
  console.log('169 arms',name,'BYTE_EQUAL');
 }else console.log('169 arms',name,'SHA256_EQUAL');
}
