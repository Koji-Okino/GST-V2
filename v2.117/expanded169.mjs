// Canonical expanded-stream digest from the uncompressed timing formulas.
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import assert from 'node:assert/strict';
import { count } from './baseline107/scripts/timing.mjs';

const profiles = count(169, true);
const suffixes = new Map();
for (const [key, profile] of profiles) {
  const suffix = [];
  for (let i = 1; i < 85; i++) {
    for (let j = i + 1; j <= 85; j++) {
      suffix.push(i+'\t'+j+'\t'+profile.bins[suffix.length]+'\n');
    }
  }
  suffixes.set(key, suffix);
}
const hash = createHash('sha256');
const parts=[];
let part=createHash('sha256'), bytes=0;
let size = 0;
let lines = 0;
function consume(ascii) {
  hash.update(ascii, 'ascii');
  part.update(ascii,'ascii');
  bytes+=ascii.length;
  size += ascii.length;
}
consume('tail\thead\tintroduced\tremoved\tcount\n');
for (let u = 0; u < 169; u++) {
  for (let v = 0; v < 169; v++) {
    if (v === u || v === (u + 1) % 169) continue;
    const family = !u || !v ? 'incident' : u < v ? 'forward' :
      (u === 168 && v === 1) ? 'double' : u === 168 || v === 1 ? 'single' : 'interior';
    const span = family === 'incident' ? (u === 0 ? v : 169-u) : Math.abs(v-u);
    const records = suffixes.get(family+'_'+span);
    const prefix = u+'\t'+v+'\t';
    consume(prefix+records.join(prefix));
    lines += records.length;
  }
  if ((u+1)%13===0){
    assert.ok(bytes<27500000000);
    parts.push([u-12,u,bytes,part.digest('hex')]);
    part=createHash('sha256');bytes=0;
  }
}
assert.equal(parts.length,13);
const result = {lines_excluding_header: lines, size_bytes: size, sha256: hash.digest('hex'),parts};
assert.equal(lines, 100756110);
const file = new URL('./data/expanded169.json', import.meta.url);
if (process.argv.includes('--write')) writeFileSync(file, JSON.stringify(result,null,2)+'\n');
else assert.deepEqual(JSON.parse(readFileSync(file, 'utf8')),result);
console.log(result);
