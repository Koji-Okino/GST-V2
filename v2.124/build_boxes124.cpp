// Optional search. The Python verifier checks the supplied tables exactly.
#include <bits/stdc++.h>
using namespace std;
using A=array<signed char,37>;
struct Hash{size_t operator()(A const&a)const{size_t h=0;for(int i=0;i<32;i+=8){uint64_t x;memcpy(&x,a.data()+i,8);h=h*1000000007ULL+x;}uint64_t y=0;memcpy(&y,a.data()+32,5);return h*998244353+y;}};
struct Move{int q=0;vector<A> kids;};
unordered_map<A,Move,Hash>tab;
unordered_set<A,Hash>dead,seen;
long long weight[120],V[50][50];int floor0=-18;
long long mass(A const&a){long long n=0;for(int i=1;i<=36;i++){if(a[i]<-44||a[i]>45)throw runtime_error("score domain");n+=weight[a[i]+45];}return n;}
void norm(A&a){int L=floor0+((a[1]-floor0)%3+3)%3;for(int i=1;i<=36;i++)if(a[i]<L)a[i]=L;}
bool plausible(const A &a){
 int x=-100,y=-100,z=-100;
 for(int i=1;i<=36;i++){int t=a[i];if(t>x)swap(t,x);if(t>y)swap(t,y);if(t>z)swap(t,z);}
 if(x+y+3>max((int)a[0],-y))return false;
 if(a[0]==0 && y>=0)return false;
 for(auto [l,h]:{pair{1,13},pair{14,29},pair{15,32},pair{20,35},pair{22,36}}){
 x=y=z=-100;for(int i=l;i<=h;i++){int t=a[i];if(t>x)swap(t,x);if(t>y)swap(t,y);if(t>z)swap(t,z);}
 if(x+y+z>-6)return false;
 for(int d=a[0];d<=15;d+=3){
  if(y+d<0)continue;
  if(x+y+3>d)return false;
  int t=0;for(int i=l;i<=h;i++)if(a[i]+d>=0)t+=V[d][(a[i]+d)/3];
  if(t>(1<<d))return false;
 }
 }return true;}
using U=uint64_t;
vector<pair<int,vector<U>>> actions;
void init(){
 U L=(1ULL<<13)-1,R=(1ULL<<36)-(1ULL<<13);
 for(int i=1;i<=12;i++){U a=(1ULL<<i)-1;actions.push_back({-i,{a,L^a,R}});}
 for(int i=1;i<=22;i++){U a=((1ULL<<i)-1)<<13;if(i==9)actions.push_back({9,{L|a,R^a}});else actions.push_back({i,{L,a,R^a}});}
 for(auto [q,k,i,j]:vector<array<int,4>>{{86,3,14,0},{89,1,10,0},{90,2,11,0},{91,3,12,0},{92,4,13,0},{94,6,15,0},{97,7,1,16},{108,9,6,19},{110,10,6,20},{118,12,8,22}}){
 U a=(1ULL<<k)-1,b=((1ULL<<i)-1)<<13,c=j?((1ULL<<j)-1)<<13:R;
 vector<U> v{a,L^a,b,c^b};if(c!=R)v.push_back(R^c);actions.push_back({q,v});
 }
}
long long generated=0; 
Move choose(const A&s){
 generated++;Move bestm;long long best=LLONG_MAX;
 auto test=[&](int q,vector<A>&t){
 long long u=0,total=0;
 for(auto&a:t){long long w=mass(a);u=max(u,w);total+=w;}
 long long score=30*u+total;
 if(score>=best)return;
 for(auto&a:t){norm(a);if(dead.count(a)||!plausible(a))return;}
 best=score;bestm={q,t};
 };
 for(auto &[q,v]:actions){
  vector<A>t;
  for(U m:v){A a=s;if(--a[0]<0)a[0]+=3;for(int i=1;i<=36;i++)a[i]+=((m>>(i-1))&1)?1:-2;t.push_back(a);}
  test(q,t);
 }
 if(s[0]<=2)for(int j=1;j<=36;j++)for(int side=0;side<2;side++){
  bool ok=true;A a=s,b=s;if(--a[0]<0)a[0]+=3;b[0]-=2;if(b[0]<0)b[0]+=3;
  for(int i=1;i<=36;i++){
   if(i!=j&&s[i]>-2){ok=false;break;}
   bool l=side?i>j:i<j;
   a[i]+=l?1:-2;b[i]+=i==j?-1:l?-4:2;
  }if(!ok)continue;vector<A>t{a,b};test(200+2*(j-1)+side,t);
 }
 return bestm;
}
int main(int argc,char**argv){
 if(argc!=2){cerr<<"Expected one of A, B, C, 91\n";return 1;}
 init();floor0=-21;
 for(int i=-44;i<=45;i++)weight[i+45]=llround(1e11L*powl(200.L/151,i));
 for(int d=0;d<=20;d++){V[d][0]=1;for(int j=1;j<30;j++)V[d][j]=d?V[d-1][j]+V[d-1][j-1]:1;}
 vector<A>roots;
 string mode=argv[1];
 if(mode=="91"){
   for(auto [id,mask]:actions)if(id==91)for(U u:mask){
     A a{};a[0]=2;
     for(int i=1;i<=36;i++)a[i]=(u>>(i-1)&1)?-5:-8;
     roots.push_back(a);
   }
 }else{
   if(mode!="A"&&mode!="B"&&mode!="C")return 1;
   int lo=mode=="A"?0:mode=="B"?13:16,hi=mode=="A"?22:mode=="B"?33:36;
   A a{};a[0]=11;for(int i=1;i<=36;i++)a[i]=(lo<=i-1&&i-1<hi)?-5:-8;
   roots.push_back(a);
 }
 unordered_set<A,Hash> ok;
 function<bool(A)> dfs=[&](A s)->bool{
   if(dead.count(s))return false;
   if(mass(s)<174999999950LL || ok.count(s))return true;
   if(tab.size()>1350000){cerr<<"cap\n";exit(2);}
   ok.insert(s);
   while(true){
    if(!tab.count(s)){
     Move m=choose(s);
     if(generated%50000==0)cerr<<"gen "<<generated<<" live "<<ok.size()<<" tab "<<tab.size()<<" dead "<<dead.size()<<" t "<<clock()/1.e6<<"\n";
     if(!m.q){dead.insert(s);ok.erase(s);return false;}
     tab[s]=m;
    }
    bool valid=true;
    for(auto a:tab.at(s).kids)if(!dfs(a)){valid=false;break;}
    if(valid)return true;
    tab.erase(s);
   }
 };
 for(int round=0;round<2000;round++){
   ok.clear();auto old=dead.size();
   for(auto s:roots)if(!dfs(s)){cerr<<"FAIL ROOT\n";return 1;}
   cerr<<"round "<<round<<" size "<<ok.size()<<" dead "<<dead.size()<<" t "<<clock()/1.e6<<"\n";
   if(old==dead.size()){
    for(auto s:ok){cout<<(int)s[0]<<'\t'<<tab.at(s).q;for(int i=1;i<=36;i++)cout<<'\t'<<(int)s[i];cout<<'\n';}return 0;
   }
 }
 return 3;
}
