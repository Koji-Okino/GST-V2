import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(205);
const checks=timingChecks(205);
const profiles=encodeTiming(205);
assert.equal(summary.nArcs,41615);
assert.equal(summary.profiles,809);
assert.equal(summary.nBins,41615*5253);
assert.equal(checks.checkedArms,205);
assert.equal(checks.distinctInteriorWeights205,201);
assert.equal(checks.interiorArcs205,20301);
const output={summary,checks,integerEntries:809*5253,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded205.json',direct_stream_report:'expanded205.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool205.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing205_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
