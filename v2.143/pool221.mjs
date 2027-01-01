import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(221);
const checks=timingChecks(221);
const profiles=encodeTiming(221);
assert.equal(summary.nArcs,48399);
assert.equal(summary.profiles,873);
assert.equal(summary.nBins,48399*6105);
assert.equal(checks.checkedArms,221);
assert.equal(checks.distinctInteriorWeights221,217);
assert.equal(checks.interiorArcs221,23653);
const output={summary,checks,integerEntries:873*6105,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded221.json',direct_stream_report:'expanded221.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool221.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing221_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
