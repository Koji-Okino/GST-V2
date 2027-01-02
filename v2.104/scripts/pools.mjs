import assert from 'node:assert/strict';
import fs from 'node:fs';
import { join } from 'node:path';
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
const { weights, ...summary } = count(143);
assert.equal(summary.nBins, 51536628);
assert.equal(summary.nArcs, 20163);
record('pools.json', summary);
record('arcs.tsv', arcTable(143, weights));
record('timing_profiles.tsv', encodeTiming(143));
const checks = timingChecks(summary.k);
assert.deepEqual(checks, {
  physicalFiveArmBins: 45, emptyFive: '18', checkedArms: 143,
  distinctInteriorWeights143: 139, interiorArcs143: 9730,
}, 'Timing check coverage must match the 143-arm release');
record('timing_checks.json', checks);
console.log('143-arm interior weight checks: 139 spans, 9730 labelled arcs. Five-arm bins: 45.');
const profiles = count(143, true);
const groups = new Map();
for (const line of arcTable(143, weights).trimEnd().split('\n').slice(1)) {
  const [, , family, span] = line.split('\t');
  const group = groups.get(family) ?? {spans: new Set(), arcs: 0, positive: 0, zero: 0};
  const positive = profiles.get(family+'_'+span).pos;
  group.spans.add(span);
  group.arcs++;
  group.positive += positive;
  group.zero += 2556-positive;
  groups.set(family, group);
}
const familyTable = ['family\tarcs\tprofiles\tpositive\tzero'];
for (const family of ['incident','forward','interior','single','double']) {
  const g = groups.get(family);
  familyTable.push([family,g.arcs,g.spans.size,g.positive,g.zero].join('\t'));
}
record('families.tsv',familyTable.join('\n')+'\n');
assert.equal(summary.nonzero, 49660523);
assert.equal(summary.profiles, 561);

const previous = count(141);
const digest = s => createHash('sha256').update(s).digest('hex');
const previousTables = [
  ['arcs.tsv', arcTable(141, previous.weights), '480ef5e285c65080fc9128d46b6893f903cb83e15c6d110ab203c967a6c646cc'],
  ['timing_profiles.tsv', encodeTiming(141), '09aaa2e194293cf2707e2c6a3e6ffd88a0c273e8c9dd6be5d85a786389f815a4'],
];
const flag = process.argv.indexOf('--previous-data');
if (flag >= 0 && !process.argv[flag+1]) throw Error('Missing v2.103 data directory');
for (const [name, table, expected] of previousTables) {
  assert.equal(digest(table), expected, name);
  if (flag >= 0) {
    const generated = Buffer.from(table, 'utf8');
    const reference = fs.readFileSync(join(process.argv[flag+1], name));
    assert.ok(generated.equals(reference), '141-arm byte comparison: '+name);
    console.log('141 arms: '+name+' | '+generated.length+' bytes | '+expected+' | BYTE_EQUAL');
  }
}
[76n,2128n,100620n,6976836n,661889160n,82184106600n].forEach((x,i) =>
  assert.equal(count(5+2*i).full,x));
console.log('143-arm formula replay complete. All 141-arm weights and timing profiles reproduce the preceding release.');
