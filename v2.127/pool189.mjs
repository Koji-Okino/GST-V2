import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {count,encodeTiming,timingChecks} from './baseline107/scripts/timing.mjs';
const {weights,...summary}=count(189);
const checks=timingChecks(189);
const profiles=encodeTiming(189);
assert.equal(summary.nArcs,35343);
assert.equal(summary.profiles,745);
assert.equal(summary.nBins,35343*4465);
assert.equal(checks.checkedArms,189);
assert.equal(checks.distinctInteriorWeights189,185);
assert.equal(checks.interiorArcs189,17205);
const output={summary,checks,integerEntries:745*4465,zero:summary.nBins-summary.nonzero,
  compressed_sha256:createHash('sha256').update(profiles).digest('hex'),
  affine_reconstruction_checked:true,decoder_report:'decoded189.json',direct_stream_report:'expanded189.json'};
function put(name,x){
 const u=new URL('./data/'+name,import.meta.url);
 if(process.argv.includes('--write'))fs.writeFileSync(u,x);
 else assert.ok(fs.readFileSync(u).equals(Buffer.from(x)),name);
}
put('pool189.json',JSON.stringify(output,(_,x)=>typeof x==='bigint'?x.toString():x,2)+'\n');
put('timing189_profiles.tsv',profiles);
console.log('Arcs, profiles, bins, positive, zero, profile entries:',summary.nArcs,summary.profiles,summary.nBins,summary.nonzero,output.zero,output.integerEntries);
console.log(checks);
