// GST v2.85 · exact-arithmetic certificate and timing generator. Node.js 18+.
import { readFileSync } from 'node:fs';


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
function lastGap(m,g=34){let mid=error(m,g-1);return add(add([2n*mid[0],mid[1]],error(m,g-2),-1n),error(m,g),-1n)}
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
function str(v){return JSON.parse(JSON.stringify(v,(k,x)=>typeof x==="bigint"?x.toString():x))}


function deriveEndpoint(){
 let [P,D]=cert(628,[34],m=>error(m,34));
 function shift(a){let p=[0n];for(let i=a.length-1;i>=0;i--){p=pmul(p,[-628n,1n]);p[0]+=a[i]}while(p.at(-1)===0n)p.pop();return p}
 P=shift(P);D=shift(D);let ff=[];
 for(let i=1;i<=17;i++)ff.push([-i,1]);for(let i=1;i<=18;i++)ff.push([1-2*i,2]);for(let i=0;i<4;i++)ff.push([17,1]);
 let expected=ff.reduce((p,[b,a])=>pmul(p,[BigInt(b),BigInt(a)]),[0n,4n]);
 if(D.join()!==expected.join()||P.length!==39||P.at(-1)!==1179648n)throw Error("endpoint denominator");
 return {P:P.map(String),ff}
}
function commonDenominatorCheck(){
 let B=628n,Q=[4n*B,4n];function factor(b,a){Q=pmul(Q,[b+a*B,a])}
 for(let j=1n;j<=18n;j++)factor(1n-2n*j,2n);
 for(let j=1n;j<=17n;j++){factor(-j,1n);for(let e=0;e<4;e++){factor(j,1n);factor(2n*j-1n,2n)}}
 for(let p=0;p<=34;p++){
 let [num,den]=cert(628,[p],m=>error(m,p));let r=Q.slice(),lead=den.at(-1);
 while(r.length>=den.length){let d=r.length-den.length,z=r.at(-1);
 let g=gcd(z,lead);r=r.map(x=>x*(lead/g));for(let j=0;j<den.length;j++)r[d+j]-=den[j]*(z/g);
 while(r.length&&r.at(-1)===0n)r.pop();let common=r.reduce(gcd,0n);if(common>1n)r=r.map(x=>x/common)}
 if(r.length)throw Error("not a common denominator at p="+p)
 }return Q.length-1
}


function rows(s,lo,hi,ep){
 let n=78,start=Math.max(0,lo-n),len=hi-start+1;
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
 return polys.map(b=>{for(let i=0;i<34;i++)b=lin(b,2n,-S-BigInt(i));return b.slice(lo-start)})
}


function quadrant(a0,h0,ep){
 let n=78,degree=3*n+6,fac=[1n];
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
 for(let s=begin;s<=end;s++){let lo=Math.ceil(s/2),hi=s+78,J=Math.ceil((s+34)/2),m0=Math.max(628,J),r=rows(s,lo,hi,ep);
 for(let sign=0;sign<=1;sign++){records.signRows++;let c=r[sign],v0,v1;
 if(c.some(x=>x<0n)){records.translated++;let arr=Array(lo).fill(0n).concat(c);let coeff=translated(arr,m0);
 v0=coeff[0];v1=coeff[1];if(coeff.some(x=>x<0n)){records.neg++;records.fail.push([s,sign,"negative"])}
 }else{let p=c.findIndex(x=>x>0n);
 v0=(p>=0&&p+lo<=m0)?1n:0n;v1=(p>=0&&p+lo<=m0+1)?1n:0n;
 }
 let shouldZero=sign===1&&s===2*m0-34;
 if((v0===0n)!==shouldZero||(v0===0n&&v1<=0n)){records.fail.push([s,sign,"constant or linear"])}
 if(shouldZero)records.endpointZero++;if(v0===0n){records.zeroBase[sign]++;if(v1>0n)records.minLinearOK++}else records.posBase[sign]++;
 }}return records;
}


function higher(){
 let cache=new Map();function vals(m){if(cache.has(m))return cache.get(m);let M=BigInt(m),Q=4n*M;
 for(let j=1n;j<=18n;j++)Q*=2n*M-2n*j+1n;
 for(let j=1n;j<=17n;j++)Q*=(M-j)*(M+j)**4n*(2n*M+2n*j-1n)**4n;
 let es=Array.from({length:35},(_,p)=>{let [a,b]=error(m,p);if(Q*a%b)throw Error("Q not integral");return Q*a/b});
 let g=es.slice(1).map((v,j)=>es[j]-v),edge=[];let u=g.slice();
 for(let r=1;r<=33;r++){u=u.slice(1).map((z,j)=>z-u[j]);if(r>=2)edge.push((r%2?1n:-1n)*u.at(-1))}
 let out=[...g.slice(0,-1).map(z=>g.at(-1)-z),g.at(-1),...edge];cache.set(m,out);return out}
 let ans=[];for(let i=0;i<66;i++){let base=628;while(base<=976&&vals(base)[i]<0n)base++;
 if(base>976||vals(base)[i]===0n)throw Error("bad base");let a=Array.from({length:173},(_,j)=>vals(base+j)[i]),cs=[];
 while(a.length){cs.push(a[0]);a=a.slice(1).map((x,j)=>x-a[j])}
 while(cs.at(-1)===0n)cs.pop();if(!cs.every(x=>x>0n))throw Error("bad Newton");ans.push({base,terms:cs.length,top:cs.at(-1).toString()})}
 let t=ans.at(-1);let f=1n;for(let i=2;i<t.terms;i++)f*=BigInt(i);let asym=rat(BigInt(t.top),f*(1n<<88n));
 return {ans,asym,positive:ans.reduce((v,x)=>v+x.terms,0)}
}


function boundary(m){
 let z=2*m,all=[],M=BigInt(m),Z=BigInt(z),mc=Array.from({length:m+1},(_,j)=>choose(m,j));let bc=choose(z,3);
 for(let s=4;s<=z;s++){bc=bc*BigInt(z-s+1)/BigInt(s);let S=BigInt(s),w=2n*Z-S,B=S*(S-1n)*(S-2n)*bc;
 let U=4n*M*S*S*w*w-S*(48n*Z**3n-44n*S*Z*Z+6n*S*S*Z-S**3n)-(s===4?2n*w**4n:0n),N=0n;
 if(s<9){let e=error(m,z-s); all.push([s-3,e]);continue}
 let start=Math.ceil(s/2),b=choose(start,s-start);
 for(let j=start;j<=Math.min(s,m);j++){let J=BigInt(j),h=BigInt(s-j),a=BigInt(2*j-s),q=h-2n;
 let mix=(a+5n*q)*a*(a-1n)+8n*q*q*a+(4n*q-3n)*q*(q-1n);
 N+=mc[j]*(1n<<a)*(S-2n)*b*h*(h-1n)*mix/((J-1n)*(J-2n)*(J-3n));
 b=b*(J+1n)*h/((a+1n)*(a+2n))}
 let e=rat(U*B-4n*M*w**4n*N,4n*M*w**4n*B);all.push([s-3,e])
 }
 function cmp(a,b){let v=(a[0]<0n?-a[0]:a[0])*b[1]-(b[0]<0n?-b[0]:b[0])*a[1];return v>0n?-1:v<0n?1:0}
 all.sort((a,b)=>cmp(a[1],b[1]));
 return all.map(x=>x[0])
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


function timingChecks(){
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
 let big=count(105,true),m=52,matched=0,C=1n;for(let i=1n;i<=104n;i++)C*=i;C/=1n<<52n;
 for(let d=1;d<=101;d++){let E=error(m,101-d),S=BigInt(d+3),z=104n,w=2n*z-S,M=52n,D=BigInt(d);
 let F=add(add(rat(2n,3n),rat(4n,(D+2n)*(D+3n)),-1n),rat(D+4n,4n*M*(D+2n)));
 let U=4n*M*S*S*w*w-S*(48n*z**3n-44n*S*z*z+6n*S*S*z-S**3n)-(d===1?2n*w**4n:0n);
 let Z=add(rat(U,4n*M*w**4n),E,-1n),R=add(F,rat(Z[0],z*Z[1]),-1n);
 if(R[0]*C!==R[1]*big.get("interior_"+d).weight)throw Error("interior weight");matched++}
 return {physicalFiveArmBins:checked,emptyFive:allAbsent.toString(),distinctInteriorWeights105:matched,interiorArcs105:5151}
}


function runPrecheck(read) {
 const check=(ok,label)=>{if(!ok)throw Error(label)};
 let endpoint=deriveEndpoint();check(commonDenominatorCheck()===172,"common denominator");
 let [pn,pd]=cert(976,[32,33,34],lastGap);
 let stored=JSON.parse(read("data/gap_certificate.json"));
 check(JSON.stringify(str([pn,pd]))===JSON.stringify(stored.coefficients),"reduced coefficients");
 const gapRows=[];for(let m=628;m<=976;m++){let result=lastGap(m);check(m<976?result[0]<0n:result[0]>0n,"threshold sign");gapRows.push(2*m+1)}
 check(pn.length===44&&pd.length===48&&[...pn,...pd].every(c=>c>0n),"power signs");
 let qa=quadrant(0,600,endpoint),qb=quadrant(1200,-78,endpoint);
 check(qa[0].edgeMin===34&&qa[1].edgeMin===35,"rank witnesses");
 [21112,20907,27608,27573].forEach((v,i)=>{let x=[...qa,...qb][i];check(x.pos===v&&x.neg===0,"quadrant")});
 let sm=smallRange(4,2397,endpoint);
 check(!sm.neg&&!sm.fail.length&&sm.translated===586&&sm.signRows===4788&&sm.endpointZero===588,"small spans");
 let hd=higher();check(hd.positive===10627&&hd.ans.length===66,"higher differences");
 let rankLines=read("data/rankings.tsv").trimEnd().split(/\r?\n/).slice(1);
 check(rankLines.length===350,"rank rows");for(let [i,line] of rankLines.entries()){
 let m=627+i,star=2*m+1,r=boundary(m).slice(0,36);
 check(line===star+"\t"+r.join(","),"all-width rank "+star);
 check(m===627||r.slice(0,35).every((d,j)=>d===2*m-3-j),"rank pattern")
 }
 let timed=count(105);check(timed.nArcs===10815&&timed.nBins===14903070&&timed.nonzero===14170727,"all bins");
 check(encodeTiming(105)===read("data/timing_profiles.tsv"),"every stored profile");
 let independent=timingChecks();check(independent.physicalFiveArmBins===45&&independent.distinctInteriorWeights105===101,"separate counts");
 const priorFull=[76n,2128n,100620n,6976836n,661889160n,82184106600n];
 for(let i=0;i<priorFull.length;i++)check(count(5+2*i).full===priorFull[i],"small full pool");
 check(count(103).ratio.join("/")==="611931749128843525594971080518036254236339915071/89782413202062242468628412456448418905269200","103 arms");
 return str({rankThreshold:1257,gapThreshold:1953,gapRows:gapRows.length,quadrants:[qa,qb],small:sm,
 higherPositive:hd.positive,relativeArcs:timed.nArcs,bins:timed.nBins,nonzero:timed.nonzero,
 fullOverC:timed.ratio,independent})
}

const read = name => readFileSync(new URL('../'+name, import.meta.url),'utf8');
console.log(JSON.stringify(runPrecheck(read), null, 2));
