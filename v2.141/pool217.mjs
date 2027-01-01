import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(217);
const checks=timingChecks(217);
const profiles=encodeTiming(217);
assert.equal(summary.nArcs,46655);
assert.equal(summary.profiles,857);
assert.equal(summary.nBins,46655*5886);
assert.equal(checks.checkedArms,217);
assert.equal(checks.distinctInteriorWeights217,213);
assert.equal(checks.interiorArcs217,22791);
const output={summary,checks,integerEntries:857*5886,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded217.json',direct_stream_report:'expanded217.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool217.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing217_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
