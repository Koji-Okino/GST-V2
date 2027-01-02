#include <bits/stdc++.h>
using namespace std;
using A=array<signed char,24>;
struct Hash{size_t operator()(const A&a) const{uint64_t x[3];memcpy(x,a.data(),24);return (x[0]*1000000007ULL+x[1])*998244353ULL+x[2];}};
struct Move{int q=0;A a,b;};
unordered_map<A,Move,Hash>tab;
unordered_set<A,Hash>fixed0,dead,weighted,seen;
long long weight[100],V[40][40];
long long mass(const A& a){long long sum=0;for(int i=1;i<=23;i++)sum+=weight[a[i]+30];return sum;}
int floor0=-18;
A norm(A a){int L=floor0+((a[1]-floor0)%3+3)%3;for(int i=1;i<=23;i++)a[i]=max(L,(int)a[i]);A b=a;reverse(b.begin()+1,b.end());return min(a,b);}
bool plausible(const A &a){int x=-100,y=-100,z=-100;for(int i=1;i<=23;i++){int t=a[i];if(t>x)swap(t,x);if(t>y)swap(t,y);if(t>z)swap(t,z);}
 if(x+y+z>-6)return false;
 for(int d=a[0];d<=14;d+=3){
  if(y+d<0)continue;
  if(x+y+3>d)return false;
  int t=0;for(int i=1;i<=23;i++)if(a[i]+d>=0)t+=V[d][(a[i]+d)/3];
  if(t>(1<<d))return false;
 }return true;}
int countmk=0;
Move choose(const A&s){
 countmk++;Move good{};long long best=LLONG_MAX;
 for(int q=1;q<(s[0]<3?69:23);q++){
  A a=s,b=s; a[0]--;b[0]-=1+(q>=23);if(a[0]<0)a[0]+=3;if(b[0]<0)b[0]+=3;
  if(q<23){for(int i=1;i<=23;i++){a[i]+=i<=q?1:-2;b[i]+=i>q?1:-2;}}
  else{int j=(q-23)/2+1,side=(q-23)%2;bool skip=0;
   for(int i=1;i<=23;i++){
    if(i!=j&&s[i]>-2){skip=1;break;}
    bool l=side?i>j:i<j;
    a[i]+=l?1:-2;b[i]+=i==j?-1:l?-4:2;
   }if(skip)continue;
  }
  long long u=mass(a),v=mass(b),score=10*max(u,v)+min(u,v);
  if(score>=best||!plausible(a)||!plausible(b))continue;
  a=norm(a);b=norm(b);
  if(dead.count(a)||dead.count(b))continue;
  best=score;good={q,a,b};
 }
 return good;
}
int main(int argc,char**argv){
 
 for(int i=-29;i<=30;i++)weight[i+30]=llround(1e11L*powl(200.L/151,i));
 for(int d=0;d<=15;d++){V[d][0]=1;for(int j=1;j<20;j++)V[d][j]=d?V[d-1][j]+V[d-1][j-1]:1;}
 vector<A> roots;
 for(int side=0;side<2;side++){
   A a{};a[0]=10;
   for(int i=0;i<23;i++)a[i+1]=-4-3*(i>=9)-3*((i<15)!=side);
   roots.push_back(norm(a));
 }
 for(int round=0;round<50000;round++){
  vector<A> todo=roots,rows;seen.clear();for(auto r:roots)seen.insert(r);
  int failures=0;
  for(size_t i=0;i<todo.size();i++){
   A s=todo[i];
   if(fixed0.count(s)||mass(s)<174999999950LL)continue;
   if(dead.count(s)){failures++;continue;}
   auto it=tab.find(s);
   if(it==tab.end()||dead.count(it->second.a)||dead.count(it->second.b)){
    Move m=choose(s);
    if(!m.q){dead.insert(s); failures++; if(find(roots.begin(),roots.end(),s)!=roots.end()){cerr<<"FAIL ROOT\n";return 1;}continue;}
    tab[s]=m;
   }
   auto &m=tab.at(s);rows.push_back(s);
   for(auto &a:{m.a,m.b})if(seen.insert(a).second)todo.push_back(a);
   if(failures>0 && (i+1>1000 || failures>=10))break;
   if(tab.size()>400000){cerr<<"cap\n";return 2;}
  }
  if(round%100==0||!failures)cerr<<round<<" nodes "<<rows.size()<<" generated "<<countmk<<" dead "<<dead.size()<<" t "<<clock()/1.e6<<"\n";
  if(!failures){
   for(A s:rows){
    cout<<(int)s[0]<<'\t'<<tab.at(s).q;
    for(int i=1;i<=23;i++)cout<<'\t'<<(int)s[i];cout<<'\n';
   }return 0;
  }
 }
}
