import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(213);
const checks=timingChecks(213);
const profiles=encodeTiming(213);
assert.equal(summary.nArcs,44943);
assert.equal(summary.profiles,841);
assert.equal(summary.nBins,44943*5671);
assert.equal(checks.checkedArms,213);
assert.equal(checks.distinctInteriorWeights213,209);
assert.equal(checks.interiorArcs213,21945);
const output={summary,checks,integerEntries:841*5671,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded213.json',direct_stream_report:'expanded213.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool213.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing213_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
