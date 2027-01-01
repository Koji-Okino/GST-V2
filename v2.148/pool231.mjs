import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(231);
const checks=timingChecks(231);
const profiles=encodeTiming(231);
assert.equal(summary.nArcs,52899);
assert.equal(summary.profiles,913);
assert.equal(summary.nBins,52899*6670);
assert.equal(checks.checkedArms,231);
assert.equal(checks.distinctInteriorWeights231,227);
assert.equal(checks.interiorArcs231,25878);
const output={summary,checks,integerEntries:913*6670,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded231.json',direct_stream_report:'expanded231.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool231.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing231_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
