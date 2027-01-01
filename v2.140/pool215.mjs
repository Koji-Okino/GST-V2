import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(215);
const checks=timingChecks(215);
const profiles=encodeTiming(215);
assert.equal(summary.nArcs,45795);
assert.equal(summary.profiles,849);
assert.equal(summary.nBins,45795*5778);
assert.equal(checks.checkedArms,215);
assert.equal(checks.distinctInteriorWeights215,211);
assert.equal(checks.interiorArcs215,22366);
const output={summary,checks,integerEntries:849*5778,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded215.json',direct_stream_report:'expanded215.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool215.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing215_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
