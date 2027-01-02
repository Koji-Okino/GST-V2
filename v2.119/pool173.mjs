import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(173);
const checks=timingChecks(173);
const profiles=encodeTiming(173);
assert.equal(summary.nArcs,29583);
assert.equal(summary.profiles,681);
assert.equal(summary.nBins,29583*3741);
assert.equal(checks.checkedArms,173);
assert.equal(checks.distinctInteriorWeights173,169);
assert.equal(checks.interiorArcs173,14365);
const output={summary,checks,integerEntries:681*3741,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded173.json',direct_stream_report:'expanded173.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool173.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing173_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
