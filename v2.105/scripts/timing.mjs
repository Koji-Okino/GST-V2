// Timing formulas and five-arm state enumeration adapted from GST v2.88 (CC BY 4.0).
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
function count(k,keep=false){
 const m=(k-1)/2,S=2*m,h=m+1,pow=1n<<BigInt(m),fac=[1n];
 for(let i=1;i<=S;i++)fac.push(BigInt(i)*fac.at(-1));
 function fall(n,r){return r<0||n<r?0n:fac[n]/fac[n-r]}
 function L(j){return 2*(h-j)}
 let C=fac[S]/pow,groups={},full=3n*C,nArcs=0,nBins=0,nonzero=0,profiles=new Map(),weights={};
 for(let u=0;u<k;u++)for(let v=0;v<k;v++){
 if(u===v||v===(u+1)%k)continue;
 let type=u===0||v===0?"incident":u<v?"forward":u===k-1&&v===1?"double":u===k-1||v===1?"single":"interior";
 let d=type==="incident"?(u===0?v:k-u):Math.abs(u-v);
 let key=type+"_"+d;
 if(!profiles.has(key)){let bins=[],weight=0n,pos=0;
 for(let i=1;i<h;i++){let sum=0n;for(let j=i+1;j<=h;j++){let x=0n,f=d-2,t=j-1,b=BigInt(d);
 switch(type){
 case "incident":if(i===1&&2*(j-2)<=f)x=2n*fac[S-2-2*(j-2)]*fall(f,2*(j-2));break;
 case "forward":if(i===1){if(j>=3&&2*(j-3)<=f)sum+=4n*fall(f,2*(j-3))*fac[S-3-2*(j-3)];x=sum}else x=2n*BigInt(8*(h-i)-2)*fac[S-3];break;
 case "double":if(i===1)x=4n*fac[S-1];break;
 case "single":if(i===1){
 if(t>=2)sum+=fall(L(t),d)+BigInt(2*(t-2)*(d-1))*fall(L(t)-1,d-2);
 x=2n*b*fac[S-2-d]*(BigInt(S-d-1)*fall(L(j),d-1)+2n*sum)
 }else x=4n*b*fac[S-2-d]*fall(L(j),d-1);break;
 case "interior":if(i!==1){let P=fall(S-3,d),A=4n*(P-fall(L(i)-1,d))+8n*BigInt(L(i)-1)*(P-fall(L(i)-2,d));
 if(t>i)sum+=16n*b*fall(L(t),d)+8n*b*BigInt((d-1)*(4*(t-i)-3))*fall(L(t)-1,d-2);
 x=fac[S-3-d]*(A+8n*b*BigInt(S-d-2)*fall(L(j),d-1)+sum)}break;
 }
 if(x%pow||x<0n)throw Error("noninteger or negative");let value=x/pow;
 if(keep)bins.push(value.toString());if(value)pos++;weight+=value;
 }}
 profiles.set(key,{weight,pos,bins});
 }
 let {weight,pos}=profiles.get(key);if(!groups[type])groups[type]={arcs:0,sum:0n};
 groups[type].arcs++;groups[type].sum+=weight;full+=weight;nonzero+=pos;nArcs++;nBins+=h*(h-1)/2;
 weights[key]=weight.toString()
 }
 if(keep)return profiles; return {k,empty:3n*C,full,C,ratio:rat(full,C),groups,nArcs,nBins,nonzero,profiles:profiles.size,weights};
}


function encodeTiming(k){
 const m=(k-1)/2,h=m+1,profiles=count(k,true),lines=["family\tspan\tgcd\tfirst_row\tdiagonal\tchanges_at_i2\tslope_by_i"];
 function pack(a,g){let prev=0n;return a.map(x=>{let y=x/g;let delta=y-prev;prev=y;return delta.toString(36)}).join(",")}
 for(let [key,p] of profiles.entries()){
 let [family,span]=key.split("_");let bins=p.bins.map(BigInt),get=(i,j)=>bins[(i-1)*h-(i-1)*i/2+j-i-1];
 let r1=[],diag=[],change=[],slope=[];for(let j=2;j<=h;j++)r1.push(get(1,j));
 for(let i=2;i<h;i++)diag.push(get(i,i+1));
 for(let j=3;j<h;j++){change.push(get(2,j+1)-get(2,j));if(j>=4)slope.push(get(3,j+1)-get(3,j)-change.at(-1));else slope.push(0n)}
 let g=[...r1,...diag,...change,...slope].reduce(gcd,0n)||1n;
 let packed=[r1,diag,change,slope].map(a=>a.every(v=>v===0n)?"-":pack(a,g));
 lines.push([family,span,g.toString(),...packed].join("\t"));
 for(let i=2;i<h;i++){let v=diag[i-2];for(let j=i+1;j<=h;j++){if(v!==get(i,j))throw Error("affine reconstruction");if(j<h)v+=change[j-3]+BigInt(i-2)*slope[j-3]}}
 }return lines.join("\n")+"\n"
}


function timingChecks(arms){
 if (!Number.isSafeInteger(arms) || arms < 5 || arms % 2 !== 1) {
   throw Error("timingChecks requires an explicit odd arm count of at least five");
 }
 let p=count(5,true),k=5,h=3,allAbsent,checked=0;
 for(let u=0;u<k;u++)for(let v=0;v<k;v++){
 if(u===v||v===(u+1)%k)continue;
 const edges=[];for(let i=0;i<k;i++)edges.push([i,(i+1)%k]);
 for(let i=0;i<k;i++)edges.push([i,k],[k,i]);edges.push([u,v]);
 const aux=1<<(3*k),limit=aux*2,full=(1<<(k+1))-1,start=((1<<k)-1)|(3<<k),end=((1<<(3*k))-1)^((1<<k)-1);
 let connected=new Uint8Array(limit),pop=new Uint8Array(limit),states=[];
 for(let mask=1;mask<limit;mask++){pop[mask]=1+pop[mask&(mask-1)];if(pop[mask]<k+1)continue;
 let out=Array(k+1).fill(0),inc=Array(k+1).fill(0);
 for(let i=0;i<edges.length;i++)if(mask&(1<<i)){let [s,t]=edges[i];out[s]|=1<<t;inc[t]|=1<<s}
 if(inc.includes(0)||out.includes(0))continue;
 function reaches(adj){let vis=1,front=1;while(front){let bit=front&-front;front^=bit;let next=adj[31-Math.clz32(bit)]&~vis;vis|=next;front|=next}return vis===full}
 if(!reaches(out)||!reaches(inc))continue;connected[mask]=1;let minimal=true;
 for(let bits=mask;bits;bits&=bits-1)if(connected[mask^(bits&-bits)]){minimal=false;break}if(minimal)states.push(mask)
 }
 let mids=states.filter(a=>a!==start&&pop[start&~a]<=2),last=states.filter(b=>b!==end&&pop[b&~end]<=2),bins=[0n,0n,0n],absent=0n;
 for(let a of mids)for(let b of last)if(a!==b&&pop[a&~b]<=2){if(a&aux){bins[(b&aux)?1:0]++}else if(b&aux)bins[2]++;else absent++}
 let fam=u===0||v===0?"incident":u<v?"forward":u===k-1&&v===1?"double":u===k-1||v===1?"single":"interior";
 let span=fam==="incident"?(u===0?v:k-u):Math.abs(u-v);let expected=p.get(fam+"_"+span).bins;
 if(absent!==18n||bins.some((x,i)=>x.toString()!==expected[i]))throw Error("graph-state enumeration");allAbsent=absent;checked+=bins.length;
 }
 const m = (arms - 1)/2, maxSpan = arms-4;
 const big = count(arms, true), z = BigInt(arms-1), M = BigInt(m);
 let C = 1n, matched = 0;
 for (let i=1n; i<=z; i++) C *= i;
 C /= 1n << M;
 for (let d=1; d<=maxSpan; d++) {
   const E=error(m,maxSpan-d), S=BigInt(d+3), w=2n*z-S, D=BigInt(d);
   const F=add(add(rat(2n,3n),rat(4n,(D+2n)*(D+3n)),-1n),rat(D+4n,4n*M*(D+2n)));
   const U=4n*M*S*S*w*w-S*(48n*z**3n-44n*S*z*z+6n*S*S*z-S**3n)-(d===1?2n*w**4n:0n);
   const Z=add(rat(U,4n*M*w**4n),E,-1n), R=add(F,rat(Z[0],z*Z[1]),-1n);
   if (R[0]*C !== R[1]*big.get("interior_"+d).weight) throw Error("interior weight");
   matched++;
 }
 return {physicalFiveArmBins:checked, emptyFive:allAbsent.toString(), checkedArms:arms,
   ["distinctInteriorWeights"+arms]:matched, ["interiorArcs"+arms]:(arms-3)*(arms-4)/2};

}



export {count, encodeTiming, timingChecks};

// Stream the uncompressed integer grids for exact comparison with the Python decoder.
if (process.argv.includes('--profile-values')) {
  const { once } = await import('node:events');
  for (const [key, profile] of count(145, true)) {
    const line = JSON.stringify([key, profile.bins]) + '\n';
    if (!process.stdout.write(line)) await once(process.stdout, 'drain');
  }
}
