import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(187);
const checks=timingChecks(187);
const profiles=encodeTiming(187);
assert.equal(summary.nArcs,34595);
assert.equal(summary.profiles,737);
assert.equal(summary.nBins,34595*4371);
assert.equal(checks.checkedArms,187);
assert.equal(checks.distinctInteriorWeights187,183);
assert.equal(checks.interiorArcs187,16836);
const output={summary,checks,integerEntries:737*4371,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded187.json',direct_stream_report:'expanded187.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool187.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing187_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
