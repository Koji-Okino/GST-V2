import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(177);
const checks=timingChecks(177);
const profiles=encodeTiming(177);
assert.equal(summary.nArcs,30975);
assert.equal(summary.profiles,697);
assert.equal(summary.nBins,30975*3916);
assert.equal(checks.checkedArms,177);
assert.equal(checks.distinctInteriorWeights177,173);
assert.equal(checks.interiorArcs177,15051);
const output={summary,checks,integerEntries:697*3916,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded177.json',direct_stream_report:'expanded177.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool177.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing177_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
