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
const { weights, ...summary } = count(117);
assert.equal(summary.nBins, 23021505);
assert.equal(summary.nArcs, 13455);
record('pools.json', summary);
record('arcs.tsv', arcTable(117, weights));
record('timing_profiles.tsv', encodeTiming(117));
record('timing_checks.json', timingChecks());

const previous = count(115);
assert.equal(previous.ratio.join('/'),'202036313617786195755088423136730948167614318053957923/23689399557650009648813099643742600072351179335184');
const digest = s => createHash('sha256').update(s).digest('hex');
const previousTables = [
  ['arcs.tsv', arcTable(115, previous.weights), 'ffd5319200d5a6af6e61c09c7d41d635d810a7744fd856ad51775696676e1285'],
  ['timing_profiles.tsv', encodeTiming(115), '19a19e4b0a1b5a7349ec6f00cee3740b4e645590fae75296dd9c07cb1a921964'],
];
const flag = process.argv.indexOf('--previous-data');
if (flag >= 0 && !process.argv[flag+1]) throw Error('Missing v2.90 data directory');
for (const [name, table, expected] of previousTables) {
  assert.equal(digest(table), expected, name);
  if (flag >= 0) {
    const generated = Buffer.from(table, 'utf8');
    const reference = fs.readFileSync(join(process.argv[flag+1], name));
    assert.ok(generated.equals(reference), '115-arm byte comparison: '+name);
    console.log('115 arms: '+name+' | '+generated.length+' bytes | '+expected+' | BYTE_EQUAL');
  }
}
[76n,2128n,100620n,6976836n,661889160n,82184106600n].forEach((x,i) =>
  assert.equal(count(5+2*i).full,x));
console.log('117-arm formula replay complete. All 115-arm weights and timing profiles reproduce the preceding release.');
