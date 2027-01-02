import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(181);
const checks=timingChecks(181);
const profiles=encodeTiming(181);
assert.equal(summary.nArcs,32399);
assert.equal(summary.profiles,713);
assert.equal(summary.nBins,32399*4095);
assert.equal(checks.checkedArms,181);
assert.equal(checks.distinctInteriorWeights181,177);
assert.equal(checks.interiorArcs181,15753);
const output={summary,checks,integerEntries:713*4095,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded181.json',direct_stream_report:'expanded181.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool181.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing181_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
