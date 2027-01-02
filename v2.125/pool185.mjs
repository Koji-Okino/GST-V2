import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(185);
const checks=timingChecks(185);
const profiles=encodeTiming(185);
assert.equal(summary.nArcs,33855);
assert.equal(summary.profiles,729);
assert.equal(summary.nBins,33855*4278);
assert.equal(checks.checkedArms,185);
assert.equal(checks.distinctInteriorWeights185,181);
assert.equal(checks.interiorArcs185,16471);
const output={summary,checks,integerEntries:729*4278,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded185.json',direct_stream_report:'expanded185.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool185.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing185_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
