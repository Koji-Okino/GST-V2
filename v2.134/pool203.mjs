import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(203);
const checks=timingChecks(203);
const profiles=encodeTiming(203);
assert.equal(summary.nArcs,40803);
assert.equal(summary.profiles,801);
assert.equal(summary.nBins,40803*5151);
assert.equal(checks.checkedArms,203);
assert.equal(checks.distinctInteriorWeights203,199);
assert.equal(checks.interiorArcs203,19900);
const output={summary,checks,integerEntries:801*5151,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded203.json',direct_stream_report:'expanded203.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool203.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing203_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
