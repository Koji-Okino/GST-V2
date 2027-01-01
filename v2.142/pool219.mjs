import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(219);
const checks=timingChecks(219);
const profiles=encodeTiming(219);
assert.equal(summary.nArcs,47523);
assert.equal(summary.profiles,865);
assert.equal(summary.nBins,47523*5995);
assert.equal(checks.checkedArms,219);
assert.equal(checks.distinctInteriorWeights219,215);
assert.equal(checks.interiorArcs219,23220);
const output={summary,checks,integerEntries:865*5995,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded219.json',direct_stream_report:'expanded219.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool219.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing219_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
