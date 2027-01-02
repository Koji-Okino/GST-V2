// Canonical expanded-stream digest from the uncompressed timing formulas.
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import assert from 'node:assert/strict';
import { count } from './baseline107/scripts/timing.mjs';

const profiles = count(153, true);
const suffixes = new Map();
for (const [key, profile] of profiles) {
  const suffix = [];
  for (let i = 1; i < 77; i++) {
    for (let j = i + 1; j <= 77; j++) {
      suffix.push(i+'\t'+j+'\t'+profile.bins[suffix.length]+'\n');
    }
  }
  suffixes.set(key, suffix);
}
const hash = createHash('sha256');
let size = 0;
let lines = 0;
function consume(ascii) {
  hash.update(ascii, 'ascii');
  size += ascii.length;
}
consume('tail\thead\tintroduced\tremoved\tcount\n');
for (let u = 0; u < 153; u++) {
  for (let v = 0; v < 153; v++) {
    if (v === u || v === (u + 1) % 153) continue;
    const family = !u || !v ? 'incident' : u < v ? 'forward' :
      (u === 152 && v === 1) ? 'double' : u === 152 || v === 1 ? 'single' : 'interior';
    const span = family === 'incident' ? (u === 0 ? v : 153-u) : Math.abs(v-u);
    const records = suffixes.get(family+'_'+span);
    const prefix = u+'\t'+v+'\t';
    consume(prefix+records.join(prefix));
    lines += records.length;
  }
}
const result = {lines_excluding_header: lines, size_bytes: size, sha256: hash.digest('hex')};
assert.equal(lines, 67599378);
const file = new URL('./data/expanded153.json', import.meta.url);
if (process.argv.includes('--write')) writeFileSync(file, JSON.stringify(result,null,2)+'\n');
else assert.deepEqual(JSON.parse(readFileSync(file, 'utf8')),result);
console.log(result);
