import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(223);
const checks=timingChecks(223);
const profiles=encodeTiming(223);
assert.equal(summary.nArcs,49283);
assert.equal(summary.profiles,881);
assert.equal(summary.nBins,49283*6216);
assert.equal(checks.checkedArms,223);
assert.equal(checks.distinctInteriorWeights223,219);
assert.equal(checks.interiorArcs223,24090);
const output={summary,checks,integerEntries:881*6216,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded223.json',direct_stream_report:'expanded223.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool223.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing223_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
