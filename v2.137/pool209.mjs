import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(209);
const checks=timingChecks(209);
const profiles=encodeTiming(209);
assert.equal(summary.nArcs,43263);
assert.equal(summary.profiles,825);
assert.equal(summary.nBins,43263*5460);
assert.equal(checks.checkedArms,209);
assert.equal(checks.distinctInteriorWeights209,205);
assert.equal(checks.interiorArcs209,21115);
const output={summary,checks,integerEntries:825*5460,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded209.json',direct_stream_report:'expanded209.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool209.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing209_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
