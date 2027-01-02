import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(179);
const checks=timingChecks(179);
const profiles=encodeTiming(179);
assert.equal(summary.nArcs,31683);
assert.equal(summary.profiles,705);
assert.equal(summary.nBins,31683*4005);
assert.equal(checks.checkedArms,179);
assert.equal(checks.distinctInteriorWeights179,175);
assert.equal(checks.interiorArcs179,15400);
const output={summary,checks,integerEntries:705*4005,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded179.json',direct_stream_report:'expanded179.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool179.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing179_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
