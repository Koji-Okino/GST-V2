import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(197);
const checks=timingChecks(197);
const profiles=encodeTiming(197);
assert.equal(summary.nArcs,38415);
assert.equal(summary.profiles,777);
assert.equal(summary.nBins,38415*4851);
assert.equal(checks.checkedArms,197);
assert.equal(checks.distinctInteriorWeights197,193);
assert.equal(checks.interiorArcs197,18721);
const output={summary,checks,integerEntries:777*4851,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded197.json',direct_stream_report:'expanded197.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool197.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing197_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
