import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(191);
const checks=timingChecks(191);
const profiles=encodeTiming(191);
assert.equal(summary.nArcs,36099);
assert.equal(summary.profiles,753);
assert.equal(summary.nBins,36099*4560);
assert.equal(checks.checkedArms,191);
assert.equal(checks.distinctInteriorWeights191,187);
assert.equal(checks.interiorArcs191,17578);
const output={summary,checks,integerEntries:753*4560,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded191.json',direct_stream_report:'expanded191.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool191.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing191_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
