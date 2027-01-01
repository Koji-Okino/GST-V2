import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(235);
const checks=timingChecks(235);
const profiles=encodeTiming(235);
assert.equal(summary.nArcs,54755);
assert.equal(summary.profiles,929);
assert.equal(summary.nBins,54755*6903);
assert.equal(checks.checkedArms,235);
assert.equal(checks.distinctInteriorWeights235,231);
assert.equal(checks.interiorArcs235,26796);
const output={summary,checks,integerEntries:929*6903,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded235.json',direct_stream_report:'expanded235.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool235.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing235_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
