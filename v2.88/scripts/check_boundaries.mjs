import {boundary} from './exact.mjs';
import fs from 'node:fs';
import assert from 'node:assert/strict';
const rows=fs.readFileSync(new URL('../data/rankings.tsv',import.meta.url),'utf8').trim().split('\n').slice(1);
for(const m of [682,683,1035,1064]) {
 const expected=rows[m-682].split('\t')[1];
 assert.equal(boundary(m).slice(0,39).join(','),expected);
}
console.log('Direct binomial sums reproduced all 39 reported ranks at four sizes.');
