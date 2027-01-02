// Quadrant certificate adapted from GST v2.90 and v2.88, CC BY 4.0, Koji Okino.
import assert from 'node:assert/strict';
const q=73, base=1338, degreeBound=2*q+12;
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a}
function rat(n,d=1n){if(d===0n)throw Error("zero denominator");let g=gcd(n,d)*(d<0n?-1n:1n);return [n/g,d/g]}
function add(a,b,sign=1n){let g=gcd(a[1],b[1]);return rat(a[0]*(b[1]/g)+sign*b[0]*(a[1]/g),a[1]*(b[1]/g))}
function choose(n,k){if(k<0||n<k||n<0)return 0n;k=Math.min(k,n-k);let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v}
function error(m,p){let s=2*m-p,z=BigInt(2*m),S=BigInt(s),w=2n*z-S, four=2n*z;
 let U=four*S**2n*w**2n-S*(48n*z**3n-44n*S*z**2n+6n*S*S*z-S**3n)-(s===4?2n*w**4n:0n);
 let B=S*(S-1n)*(S-2n)*choose(2*m,Math.min(p,s));
 let N=0n;
 if(s<9){let rows={4:[[2,-12],[3,-48]],5:[[3,54]],6:[[3,12],[4,128]],7:[[4,320],[5,600]],8:[[4,120],[5,1800],[6,2304]]};for(let [j,c] of rows[s])N+=BigInt(c)*choose(m,j)}
 else for(let i=Math.max(0,m-s);i<=Math.floor(p/2);i++){let j=m-i,a=p-2*i,q=s-2-j;
 let T=(BigInt(a+5*q)*choose(j-4,a-2)+BigInt(8*q)*choose(j-4,a-1)+BigInt(4*q-3)*choose(j-4,a));
 if(T)N+=choose(m,i)*(1n<<BigInt(a))*BigInt(j)*(S-2n)*T}
 return rat(U*B-four*w**4n*N,four*w**4n*B)
}
function pmul(a,b){let c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c}
function val(a,x){let v=0n;for(let i=a.length-1;i>=0;i--)v=v*x+a[i];return v}
function interpol(f,n){let v=Array.from({length:n+1},(_,i)=>f(i));let fac=1n;for(let j=1;j<=n;j++)fac*=BigInt(j);
 let P=Array(n+1).fill(0n),B=[1n],kfac=1n;
 for(let j=0;j<=n;j++){for(let k=0;k<B.length;k++)P[k]+=v[0]*B[k]*(fac/kfac);
 v=v.slice(1).map((z,i)=>z-v[i]);B=pmul(B,[-BigInt(j),1n]);kfac*=BigInt(j+1)}while(P.length>1&&P.at(-1)===0n)P.pop();return [P,fac]}
function divlinear(a,b,c){if(a.length<2)return null;let q=Array(a.length-1),carry=0n;for(let i=a.length-1;i>0;i--){let t=a[i]-carry;if(t%c)return null;q[i-1]=t/c;carry=b*q[i-1]}return a[0]===carry?q:null}
function cert(base,ps,fun){let factors=[[BigInt(base),1n]],pMax=Math.max(...ps);
 for(let i=0;i<=pMax+2;i++)factors.push([BigInt(2*base-i),2n]);
 for(const p of ps)for(let k=0;k<4;k++)factors.push([BigInt(2*base+p),2n]);
 let D=factors.reduce((a,b)=>pmul(a,b),[4n]);
 let [P,scale]=interpol(y=>{let [a,b]=fun(base+y);let t=a*val(D,BigInt(y));if(t%b)throw Error("not divisible");return t/b},D.length-1);
 D=D.map(z=>z*scale);for(let [b,c] of factors){let g=gcd(b,c);b/=g;c/=g;let q=divlinear(P,b,c);if(q){P=q;D=divlinear(D,b,c);if(!D)throw Error("den")}}
 let cont=[...P,...D].reduce(gcd,0n);P=P.map(x=>x/cont);D=D.map(x=>x/cont);
 for(const y of [-1,0,4,68,200]){let [a,b]=fun(base+y);if(a*val(D,BigInt(y))!==b*val(P,BigInt(y)))throw Error("polynomial mismatch")}
 return [P,D]
}


function rows(s,lo,hi,ep){
 let n=degreeBound,start=Math.max(0,lo-n),len=hi-start+1;
 let zero=()=>Array(len).fill(0n),S=BigInt(s),B=zero(),N=zero(),jmin=Math.ceil(s/2);
 let small={4:{2:-12,3:-48},5:{3:54},6:{3:12,4:128},7:{4:320,5:600},8:{4:120,5:1800,6:2304}};
 let startJ=Math.max(start,jmin),z=choose(startJ,s-startJ);
 for(let j=startJ;j<=Math.min(hi,s);j++){
   let J=BigInt(j),h=s-j,a=2*j-s,q=h-2,A=BigInt(a),H=BigInt(h),v=1n<<A;
   B[j-start]=S*(S-1n)*(S-2n)*v*z;
   if(s>=9&&j>=4){
     let falling=J*(J-1n)*(J-2n)*(J-3n);
     let t0=z*H*(H-1n)*A*(A-1n)/falling;
     let t1=z*H*(H-1n)*(H-2n)*A/falling;
     let t2=z*H*(H-1n)*(H-2n)*(H-3n)/falling;
     N[j-start]=v*J*(S-2n)*(BigInt(a+5*q)*t0+BigInt(8*q)*t1+BigInt(4*q-3)*t2)
   }else if(small[s])N[j-start]=BigInt(small[s][j]??0);
   z=z*(J+1n)*H/((A+1n)*(A+2n));
 }
 function lin(b,a,c){let r=zero();for(let i=0;i<len;i++){let J=a*BigInt(i+start);r[i]=(J+c)*b[i]+(i?J*b[i-1]:0n)}return r}
 function plus(a,b,k=1n){return a.map((t,i)=>t+k*b[i])}
 function timesW(b,k){for(let t=0;t<k;t++)b=lin(b,4n,-S);return b}
 let PB=zero();
 for(let p=ep.P.length-1;p>=0;p--)PB=plus(lin(PB,1n,0n),B,BigInt(ep.P[p]));
 PB=timesW(PB,4);
 let UB=lin(timesW(B,2),4n*S*S,0n);
 let AB=B.map(x=>-48n*S*x);
 AB=plus(lin(AB,2n,0n),B,44n*S*S);
 AB=plus(lin(AB,2n,0n),B,-6n*S**3n);
 AB=plus(lin(AB,2n,0n),B,S**4n);
 let V=plus(UB,AB);
 if(s===4)V=plus(V,timesW(B,4),-2n);
 V=plus(V,lin(timesW(N,4),4n,0n),-1n);
 for(let [c,a] of ep.ff)V=lin(V,BigInt(a),BigInt(c));
 let polys=[plus(PB,V),plus(PB,V,-1n)];
 return polys.map(b=>{for(let i=0;i<q;i++)b=lin(b,2n,-S-BigInt(i));return b.slice(lo-start)})
}


function quadrant(a0,h0,ep){
 let n=degreeBound,degree=3*n+6,fac=[1n];
 for(let i=1;i<=a0+Math.max(h0,0)+degree+n+3;i++)fac.push(fac.at(-1)*BigInt(i));
 let grid=Array.from({length:2},()=>Array.from({length:degree+1},(_,t)=>Array(degree-t+1)));
 let s0=a0+2*h0;
 for(let offset=0;offset<=2*degree;offset++){let s=s0+offset;
 let minb=Math.max(0,offset-degree),maxb=Math.floor(offset/2);
 let lo=s-(h0+maxb),hi=s-(h0+minb),r=rows(s,lo,hi,ep);
 for(let b=minb;b<=maxb;b++){let a=a0+offset-2*b,h=h0+b,j=a+h;
 let top=(1n<<BigInt(2*n))*fac[h+n]*fac[a],bot=(1n<<BigInt(a))*BigInt(j)*fac[j-n-4];
 for(let sign=0;sign<2;sign++){let num=top*r[sign][j-lo];if(num%bot)throw Error("scale");grid[sign][b][a-a0]=num/bot}
 }}
 let result=[];for(let g of grid){for(let b=0;b<=degree;b++){
 let z=g[b],row=[];while(z.length){row.push(z[0]);for(let a=0;a<z.length-1;a++)z[a]=z[a+1]-z[a];z.pop()}g[b]=row}
 let neg=0,pos=0,zero=0,first=null,edge=[];for(let a=0;a<=degree;a++){let z=Array.from({length:degree-a+1},(_,b)=>g[b][a]);let b=0;while(z.length){if(z[0]<0n){neg++;first??=[a,b]}else if(z[0]>0n){pos++;if(b===0)edge.push(a)}else zero++;
 for(let i=0;i<z.length-1;i++)z[i]=z[i+1]-z[i];z.pop();b++}}
 result.push({neg,pos,zero,first,edgeMin:edge[0],edgeMax:edge.at(-1)})}
 return result
}


function smallRange(begin,end,ep){
 let records={signRows:0,translated:0,zeroBase:[0,0],posBase:[0,0],neg:0,fail:[],endpointZero:0,minLinearOK:0};
 let caches=new Map();
 function bins(m0){if(!caches.has(m0)){let b=[1n];for(let i=1;i<=m0;i++)b.push(b.at(-1)*BigInt(m0-i+1)/BigInt(i));caches.set(m0,b)}return caches.get(m0)}
 function packed(a,w){return BigInt("0x"+a.slice().reverse().map(z=>z.toString(16).padStart(w,"0")).join(""))}
 function translated(row,m0){
 let n=row.length,c=1n;for(let v of row){let x=v<0n?-v:v;if(x>=c)c=1n<<BigInt(x.toString(2).length)}
 let width=Math.ceil((c.toString(2).length+2+m0)/4);
 let b=bins(m0),right=b.slice().reverse();
 let product=(packed(row.map(z=>z+c),width)*packed(right,width)).toString(16).padStart((n+m0)*width,"0");
 let cs=[0n];for(let v of b)cs.push(cs.at(-1)+v);
 let coeff=[];for(let i=0;i<n;i++){let idx=n-1-i;coeff.push(BigInt("0x"+product.slice(idx*width,(idx+1)*width))-c*cs[Math.min(n-i,m0+1)])}
 return coeff
 }
 for(let s=begin;s<=end;s++){let lo=Math.ceil(s/2),hi=s+degreeBound,J=Math.ceil((s+q)/2),m0=Math.max(base,J),r=rows(s,lo,hi,ep);
 for(let sign=0;sign<=1;sign++){records.signRows++;let c=r[sign],v0,v1;
 if(c.some(x=>x<0n)){records.translated++;let arr=Array(lo).fill(0n).concat(c);let coeff=translated(arr,m0);
 v0=coeff[0];v1=coeff[1];if(coeff.some(x=>x<0n)){records.neg++;records.fail.push([s,sign,"negative"])}
 }else{let p=c.findIndex(x=>x>0n);
 v0=(p>=0&&p+lo<=m0)?1n:0n;v1=(p>=0&&p+lo<=m0+1)?1n:0n;
 }
 let shouldZero=sign===1&&s===2*m0-q;
 if((v0===0n)!==shouldZero||(v0===0n&&v1<=0n)){records.fail.push([s,sign,"constant or linear"])}
 if(shouldZero)records.endpointZero++;if(v0===0n){records.zeroBase[sign]++;if(v1>0n)records.minLinearOK++}else records.posBase[sign]++;
 }}return records;
}



const ff=[];
for(let i=0;i<=q+2;i++)ff.push([-i,2]);
for(let i=0;i<4;i++)ff.push([q,2]);
const D=ff.reduce((p,[b,a])=>pmul(p,[BigInt(b),BigInt(a)]),[0n,4n]);
const [poly,scale]=interpol(x=>{
  const m=base+x,[a,b]=error(m,q),v=val(D,BigInt(m))*a;
  assert.equal(v%b,0n);
  return v/b;
},D.length-1);
let shifted=[0n];
for(const c of poly.slice().reverse()){shifted=pmul(shifted,[-BigInt(base),1n]);shifted[0]+=c}
assert.ok(shifted.every(c=>c%scale===0n));
const ep={P:shifted.map(c=>c/scale),ff};
// Check the consecutive horizontal orders used for both parity witnesses.
function parityEdges(){
 const n=degreeBound, h=600, fac=[1n], last=q+2;
 for(let i=1;i<=h+n;i++)fac.push(fac.at(-1)*BigInt(i));
 const values=[[],[]];
 for(let a=0;a<=last;a++){
  const j=a+h,s=a+2*h,r=rows(s,j,j,ep);
  const top=(1n<<BigInt(2*n))*fac[h+n]*fac[a];
  const bot=(1n<<BigInt(a))*BigInt(j)*fac[j-n-4];
  for(let k=0;k<2;k++){assert.equal(top*r[k][0]%bot,0n);values[k].push(top*r[k][0]/bot)}
 }
 const first=[];
 for(let k=0;k<2;k++){
  let z=values[k],diff=[];
  while(z.length){diff.push(z[0]);z=z.slice(1).map((v,i)=>v-z[i])}
  assert.ok(diff.slice(0,q+k).every(x=>x===0n));
  assert.ok(diff.slice(q+k).every(x=>x>0n));
  first.push(diff.findIndex(x=>x>0n));
 }
 return {leastPositive:first,checkedThrough:last};
}
const parity=parityEdges();
if(process.argv.includes('--edge-only')){console.log(JSON.stringify(parity));process.exit(0)}
const report={q,base,adjacentPairs:q,degreeBound,quadrants:[]};
for(const pos of [[0,600],[1200,-degreeBound]]){
 const signs=quadrant(...pos,ep);
 assert.ok(signs.every(v=>v.neg===0));
 if(pos[0]===0)assert.deepEqual(signs.map(v=>v.edgeMin),[q,q+1]);
 report.quadrants.push({pos,signs});
}
report.small=smallRange(4,2397,ep);
assert.deepEqual(report.small.fail,[]);assert.equal(report.small.neg,0);
for(let p=0;p<q;p++){
 let [a,b]=cert(base,[p,p+1],m=>add(error(m,p),error(m,p+1),-1n));
 assert.ok(a.every(v=>v>=0n)&&a[0]>0n&&b.every(v=>v>=0n)&&b[0]>0n);
}
console.log(JSON.stringify(report,null,2));
