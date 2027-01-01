import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(193);
const checks=timingChecks(193);
const profiles=encodeTiming(193);
assert.equal(summary.nArcs,36863);
assert.equal(summary.profiles,761);
assert.equal(summary.nBins,36863*4656);
assert.equal(checks.checkedArms,193);
assert.equal(checks.distinctInteriorWeights193,189);
assert.equal(checks.interiorArcs193,17955);
const output={summary,checks,integerEntries:761*4656,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded193.json',direct_stream_report:'expanded193.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool193.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing193_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
