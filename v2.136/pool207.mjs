import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(207);
const checks=timingChecks(207);
const profiles=encodeTiming(207);
assert.equal(summary.nArcs,42435);
assert.equal(summary.profiles,817);
assert.equal(summary.nBins,42435*5356);
assert.equal(checks.checkedArms,207);
assert.equal(checks.distinctInteriorWeights207,203);
assert.equal(checks.interiorArcs207,20706);
const output={summary,checks,integerEntries:817*5356,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded207.json',direct_stream_report:'expanded207.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool207.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing207_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
