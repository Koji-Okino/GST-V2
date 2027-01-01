import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './continuation/timing.mjs';
const {weights,...summary}=count(233);
const checks=timingChecks(233);
const profiles=encodeTiming(233);
assert.equal(summary.nArcs,53823);
assert.equal(summary.profiles,921);
assert.equal(summary.nBins,53823*6786);
assert.equal(checks.checkedArms,233);
assert.equal(checks.distinctInteriorWeights233,229);
assert.equal(checks.interiorArcs233,26335);
const output={summary,checks,integerEntries:921*6786,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded233.json',direct_stream_report:'expanded233.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool233.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing233_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
