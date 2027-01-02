import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(175);
const checks=timingChecks(175);
const profiles=encodeTiming(175);
assert.equal(summary.nArcs,30275);
assert.equal(summary.profiles,689);
assert.equal(summary.nBins,30275*3828);
assert.equal(checks.checkedArms,175);
assert.equal(checks.distinctInteriorWeights175,171);
assert.equal(checks.interiorArcs175,14706);
const output={summary,checks,integerEntries:689*3828,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded175.json',direct_stream_report:'expanded175.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool175.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing175_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
