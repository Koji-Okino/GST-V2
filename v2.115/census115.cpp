// Exhaustive search for a pair sharing an indexed tail. GNU C++17.
// Only denominators from 1,000,000 to 10,000,000. Wide products use __int128.
#include <cstdint>
#include <numeric>
#include <algorithm>
#include <iostream>
using namespace std;
using I=long long;
using W=__int128_t;
I fl(W a,I b){return a>=0?a/b:-((-a+b-1)/b);}
I offset(W r,W y){
 W t=6*r*r*r*y-2*r*r*r-4*r*r*y*y+20*r*r*y+8*r*r+r*y*y*y-9*r*y*y-8*r*y+2*y*y;
 return fl(-2*t,r*(2*r-y));
}
bool valid(I s,I r){
 I a=r,b=s;
 while(b>1){I t=a%b;a=b;b=t;}
 return b==1 && a==5;
}
int main(){
 ios::sync_with_stdio(false);
 cout<<"r\tY\tM\tG\tfirst_s\tsecond_s\teligible_gaps_tested\tpositions_tested\n";
 I count=0,both=0,inv=0,none=0;
 for(I y=1413;y<=4471;y++){
  I m=4*(y+1);
  for(I M=y;M>=-y;M-=2){
   I r=(y*(y+2)-M)/2;
   if(r<1000000||r>10000000)continue;
   I H=y*(2*r-y),G=gcd(m*r,H);
   if(G<=m && min(H%m,m-H%m)>=G && min(2*H%m,m-2*H%m)>=G)continue;
   I a=0,b=0,u=offset(r,y),gaps=0,xs=0;
   for(I n=0;n<=2&&!a;n++){
    I first=max<I>(1,fl(n*H-G,m)+1),last=min<I>(r-2,fl(n*H+G-1,m));
    for(I d=first;d<=last&&!a;d++){
     if(r%2==0 && d%2)continue;
     ++gaps;
     I e=m*d-n*H, bot=max<I>(0,-e),top=G-max<I>(0,e);
     I step=r%2==0?2:1, add=step*m%G, rem=((u+m)%G+G)%G;
     I g=gcd(m,G),start=((u%g)+g)%g;
     if(start+(bot>start?(bot-start+g-1)/g:0)*g>=top)continue;
     for(I s=1;s<r-d;s+=step){
      ++xs;
      if(rem>=bot && rem<top && valid(s,r)&&valid(s+d,r)){
       a=s;b=s+d;break;
      }
      rem+=add;if(rem>=G)rem-=G;
     }
    }
   }
   cout<<r<<'\t'<<y<<'\t'<<M<<'\t'<<G<<'\t'<<a<<'\t'<<b<<'\t'<<gaps<<'\t'<<xs<<'\n';
   count++;both+=a>0;inv+=xs;none+=gaps==0;
  }
  if(y%300==0)cerr<<y<<" "<<count<<" "<<both<<" "<<inv<<" "<<none<<"\n";
 }
 cerr<<"FINAL "<<count<<" "<<both<<" "<<inv<<" "<<none<<"\n";
}
