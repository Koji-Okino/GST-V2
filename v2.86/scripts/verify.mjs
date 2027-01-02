// Exact replay of the v2.86 ranking, gap and timing certificates. Node.js 18+.
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
import {
  error, lastGap, cert, deriveEndpoint, commonDenominatorCheck,
  quadrant, smallRange, higher, boundary, count, encodeTiming, timingChecks, str
} from "./exact.mjs";
const read = name => readFileSync(new URL("../data/" + name, import.meta.url), "utf8");
const compare = (name, x) => assert.deepEqual(str(x), JSON.parse(read(name)), name);
const endpoint = deriveEndpoint();
compare("endpoint.json", endpoint);
const first = quadrant(0, 600, endpoint);
const second = quadrant(1200, -80, endpoint);
compare("quad1.json", first);
compare("quad2.json", second);
assert.ok([...first, ...second].every(row => row.neg === 0));
assert.deepEqual(first.map(row => row.edgeMin), [35, 36]);
const small = smallRange(4, 2397, endpoint);
compare("small.json", small);
assert.deepEqual(small.fail, []);
assert.equal(small.neg, 0);
assert.equal(small.signRows, 4788);
console.log("Rank certificate verified on both quadrants and all 4,788 finite sign rows.");

const exact = cert(1005, [33, 34, 35], lastGap);
const probes = {};
for (const m of [1004, 1005, 1006]) probes[2*m+1] = lastGap(m);
compare("gap_certificate.json", {base: 1005, coefficients: exact, boundary: probes});
assert.deepEqual(exact.map(poly => poly.length), [45, 49]);
assert.ok(exact.flat().every(c => c > 0n));
const gapRows = ["arms\tnumerator\tdenominator"];
for (let m = 646; m <= 1006; m++) {
  const [n,d] = lastGap(m);
  assert.ok(m < 1005 ? n < 0n : n > 0n);
  gapRows.push([2*m+1,n,d].join("\t"));
}
assert.equal(gapRows.join("\n")+"\n", read("last_gap.tsv"));
assert.equal(commonDenominatorCheck(), 177);
const high = higher();
compare("higher.json", high);
assert.ok(high.ans.slice(34).every(r => r.base === 646));
console.log("Gap signs, reduced power coefficients and 11,272 positive Newton coefficients verified.");

const forecasts = ["g\tobserved_arms\tmain\t293_over_10\t323_over_11"];
for (let g = 13; g <= 35; g++) {
  const base = Math.floor((88*g-63)/3);
  const alt1 = Math.floor((293*g-200)/10);
  const alt2 = Math.floor((323*g-239)/11);
  assert.ok(lastGap(base-1,g)[0] < 0n);
  const polynomials = cert(base,[g-2,g-1,g],m => lastGap(m,g));
  assert.ok(polynomials.flat().every(c => c > 0n));
  forecasts.push([g,2*base+1,2*base+1,2*alt1+1,2*alt2+1].join("\t"));
}
assert.equal(forecasts.join("\n")+"\n", read("forecast_check.tsv"));

const rankRows = read("rankings.tsv").trimEnd().split("\n").slice(1);
for (const m of [645, 646, 976, 1005]) {
  const row = boundary(m).slice(0,37);
  assert.equal(rankRows[m-645], (2*m+1)+"\t"+row.join(","));
}
console.log("Full-span binomial sums agree with the ranking table at four sizes.");

const {weights, ...pool} = count(107);
compare("pools.json", pool);
assert.equal(encodeTiming(107), read("timing_profiles.tsv"));
for (const row of read("arcs.tsv").trimEnd().split("\n").slice(1)) {
  const [, , type, span, weight] = row.split("\t");
  assert.equal(weights[type+"_"+span], weight);
}
compare("timing_checks.json", timingChecks());
const baseline = [76n, 2128n, 100620n, 6976836n, 661889160n, 82184106600n];
baseline.forEach((total,i) => assert.equal(count(5+2*i).full, total));
assert.equal(count(105).ratio.join("/"), "10608065875369085311343486139347915300192096551/1496652988204934237976886950254396923923504");
console.log("107-arm timing data, interior weights and reference counts verified.");
