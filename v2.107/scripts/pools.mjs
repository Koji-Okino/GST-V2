import assert from 'node:assert/strict';
import fs from 'node:fs';

import { createHash } from 'node:crypto';
import { count, encodeTiming, timingChecks } from './timing.mjs';

const write = process.argv.includes('--write');
function record(name, value) {
  const path = new URL('../data/'+name, import.meta.url);
  const text = typeof value === 'string' ? value :
    JSON.stringify(value, (_, v) => typeof v === 'bigint' ? v.toString() : v, 2)+'\n';
  if (write) fs.writeFileSync(path, text);
  else assert.equal(fs.readFileSync(path, 'utf8'), text, name);
}
function arcTable(k, weights) {
  const rows = ['tail\thead\tfamily\tspan\tweight'];
  for (let u=0; u<k; u++) {
    for (let v=0; v<k; v++) {
      if (u===v || v===(u+1)%k) continue;
      const family = u===0 || v===0 ? 'incident' : u<v ? 'forward' :
        u===k-1 && v===1 ? 'double' : u===k-1 || v===1 ? 'single' : 'interior';
      const span = family==='incident' ? (u===0 ? v : k-u) : Math.abs(u-v);
      rows.push([u,v,family,span,weights[family+'_'+span]].join('\t'));
    }
  }
  return rows.join('\n')+'\n';
}
const { weights, ...summary } = count(149);
assert.equal(summary.nBins, 60780825);
assert.equal(summary.nArcs, 21903);
record('pools.json', summary);
record('arcs.tsv', arcTable(149, weights));
record('timing_profiles.tsv', encodeTiming(149));
const checks = timingChecks(summary.k);
assert.deepEqual(checks, {
  physicalFiveArmBins: 45, emptyFive: '18', checkedArms: 149,
  distinctInteriorWeights149: 145, interiorArcs149: 10585,
}, 'Timing check coverage must match the 149-arm release');
record('timing_checks.json', checks);
console.log('149-arm interior weight checks: 145 spans, 10585 labelled arcs. Five-arm bins: 45.');
const profiles = count(149, true);
const groups = new Map();
for (const line of arcTable(149, weights).trimEnd().split('\n').slice(1)) {
  const [, , family, span] = line.split('\t');
  const group = groups.get(family) ?? {spans: new Set(), arcs: 0, positive: 0, zero: 0};
  const positive = profiles.get(family+'_'+span).pos;
  group.spans.add(span);
  group.arcs++;
  group.positive += positive;
  group.zero += 2775-positive;
  groups.set(family, group);
}
const familyTable = ['family\tarcs\tprofiles\tpositive\tzero'];
for (const family of ['incident','forward','interior','single','double']) {
  const g = groups.get(family);
  familyTable.push([family,g.arcs,g.spans.size,g.positive,g.zero].join('\t'));
}
record('families.tsv',familyTable.join('\n')+'\n');
assert.equal(summary.nonzero, 58655211);
assert.equal(summary.profiles, 585);

const previous = count(147);
const digest = s => createHash('sha256').update(s).digest('hex');
const previousTables = [
  ['arcs.tsv', arcTable(147, previous.weights), 'd76e7e2d6b9bf42ce9ba13cddd75fed28c16c83fed9e22acea02b19e00e2cf06'],
  ['timing_profiles.tsv', encodeTiming(147), '744ca281d04a5a76a91b7694a25e10a920108c5158328bf3c147a7f972c12a65'],
];
const previousDir = new URL('../baseline106/data/', import.meta.url);

for (const [name, table, expected] of previousTables) {
  assert.equal(digest(table), expected, name);
  {
    const generated = Buffer.from(table, 'utf8');
    const reference = fs.readFileSync(new URL(name,previousDir));
    assert.ok(generated.equals(reference), '147-arm byte comparison: '+name);
    console.log('147 arms: '+name+' | '+generated.length+' bytes | '+expected+' | BYTE_EQUAL');
  }
}
[76n,2128n,100620n,6976836n,661889160n,82184106600n].forEach((x,i) =>
  assert.equal(count(5+2*i).full,x));
console.log('149-arm formula replay complete. All 147-arm weights and timing profiles reproduce the preceding release.');
