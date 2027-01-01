import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(195);
const checks=timingChecks(195);
const profiles=encodeTiming(195);
assert.equal(summary.nArcs,37635);
assert.equal(summary.profiles,769);
assert.equal(summary.nBins,37635*4753);
assert.equal(checks.checkedArms,195);
assert.equal(checks.distinctInteriorWeights195,191);
assert.equal(checks.interiorArcs195,18336);
const output={summary,checks,integerEntries:769*4753,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded195.json',direct_stream_report:'expanded195.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool195.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing195_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
