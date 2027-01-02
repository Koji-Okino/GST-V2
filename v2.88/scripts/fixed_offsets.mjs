// Check the interpolation nodes in the fixed-offset expansion of Section 6.
import assert from 'node:assert/strict';
import {cert, error} from './exact.mjs';

const base = 60;
const order = 4;

// For a(y) in y=m-base, return the first five coefficients of x^degree a(1/x-base).
function reversedSeries(a, degree) {
  const out = Array(order+1).fill(0n);
  for (let j=Math.max(0,degree-order); j<a.length; j++) {
    let binomial = 1n;
    for (let h=0; h<=Math.min(j,order-degree+j); h++) {
      out[degree-j+h] += a[j]*binomial*(-BigInt(base))**BigInt(h);
      binomial = binomial*BigInt(j-h)/BigInt(h+1);
    }
  }
  return out;
}

for (const p of [0,1,2,3,4,5,6,7,8,37]) {
  const [num,den] = cert(base,[p],m=>error(m,p));
  const degree = den.length-1;
  const a = reversedSeries(num,degree);
  const b = reversedSeries(den,degree);
  assert.ok(b[0] > 0n);
  const P = BigInt(p);
  const scaled = [0n,0n,36n,18n-144n*P,9n-342n*P-62n*P*P];
  for (let n=0;n<=order;n++) {
    let product = 0n;
    for(let j=0;j<=n;j++) product += b[j]*scaled[n-j];
    assert.equal(product,32n*a[n], 'offset '+p+' power '+n);
  }
}
console.log('Fixed-offset expansion through m^-4 verified at all nine interpolation nodes and at offset 37.');
