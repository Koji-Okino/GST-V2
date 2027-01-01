import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(229);
const checks=timingChecks(229);
const profiles=encodeTiming(229);
assert.equal(summary.nArcs,51983);
assert.equal(summary.profiles,905);
assert.equal(summary.nBins,51983*6555);
assert.equal(checks.checkedArms,229);
assert.equal(checks.distinctInteriorWeights229,225);
assert.equal(checks.interiorArcs229,25425);
const output={summary,checks,integerEntries:905*6555,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded229.json',direct_stream_report:'expanded229.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool229.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing229_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
