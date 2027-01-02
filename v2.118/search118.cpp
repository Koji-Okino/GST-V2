// Optional finite strategy search; exported graphs are verified separately.
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <unordered_map>
#include <vector>
#include <sys/resource.h>
using U=uint64_t;
struct Question{int q;std::vector<U> blocks;};
std::vector<Question> questions;std::vector<U> pieces;
U W[64][16];
template<int E>struct State{std::array<U,E+1>a{};uint8_t d=0;bool operator==(const State&x)const{return d==x.d&&a==x.a;}};
template<int E>struct Hash{size_t operator()(const State<E>&s)const{U h=0x9e3779b97f4a7c15ULL+s.d;for(U v:s.a){v^=v>>30;v*=0xbf58476d1ce4e5b9ULL;v^=v>>27;v*=0x94d049bb133111ebULL;h^=v+(h<<6)+(h>>2);}return h;}};
struct Value{int q;int node=-100;};
template<int E>class Search{
 using S=State<E>;std::unordered_map<S,Value,Hash<E>> memo;
 uint64_t calls=0,nodes=0,edges=0;std::chrono::steady_clock::time_point start=std::chrono::steady_clock::now();
 U mask(const S&s){return std::accumulate(s.a.begin(),s.a.end(),U(0),[](U x,U y){return x|y;});}
 bool bound(const S&s){int d=s.d;if(!d)return true;for(U p:pieces){U vol=0;int z=3,t=0;for(int k=E;k>=0;k--){int num=std::popcount(s.a[k]&p);vol+=num*W[d][k];int v=std::min(num,z);z-=v;t+=k*v;}if(vol>(U(1)<<d)||t+std::max(0,2-z)>d)return true;}return false;}
 S child(const S&s,U b){S z;z.d=s.d-1;for(int k=0;k<=E;k++)z.a[k]=(s.a[k]&b)|(k<E?(s.a[k+1]&~b):0);return z;}
 U score(const S&s){U t=0;for(int k=0;k<=E;k++)t+=std::popcount(s.a[k])*W[s.d][k];return t;}
 struct Branch{U score;S s;};
 struct Option{U worst;int q;std::vector<Branch> branches;};
 public:
 int solve(const S&s){
  auto it=memo.find(s);if(it!=memo.end())return it->second.q;
  calls++;if(calls%1000000==0){struct rusage r;getrusage(RUSAGE_SELF,&r);std::cerr<<"states "<<calls<<" RSS_kB "<<r.ru_maxrss<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"\n";}
  U m=mask(s);int result=-2;
  if(std::popcount(m)<2)result=-1;
  else if(!bound(s)){
   std::vector<Option> opts;std::vector<std::vector<U>> seen;
   for(const auto&q:questions){std::vector<U> blocks;for(U b:q.blocks)if(b&m)blocks.push_back(b&m);std::sort(blocks.begin(),blocks.end());if(blocks.size()<2||std::find(seen.begin(),seen.end(),blocks)!=seen.end())continue;seen.push_back(blocks);
    Option o{0,q.q,{}};for(U b:blocks){S c=child(s,b);o.branches.push_back({score(c),c});}
    std::sort(o.branches.begin(),o.branches.end(),[](const Branch&a,const Branch&b){return a.score!=b.score?a.score>b.score:a.s.a>b.s.a;});o.worst=o.branches[0].score;opts.push_back(std::move(o));}
   std::sort(opts.begin(),opts.end(),[](const Option&a,const Option&b){if(a.worst!=b.worst)return a.worst<b.worst;if(a.branches.size()!=b.branches.size())return a.branches.size()>b.branches.size();return a.q<b.q;});
   for(const auto&o:opts){bool good=true;for(const auto&b:o.branches)if(solve(b.s)<-1){good=false;break;}if(good){result=o.q;break;}}
  }
  memo.emplace(s,Value{result,-100});return result;
 }
 int emit(const S&s,std::ostream&out){U m=mask(s);if(std::popcount(m)==1)return -1-std::countr_zero(m);auto it=memo.find(s);if(it==memo.end()||it->second.q<0)throw std::runtime_error("Missing winning state");if(it->second.node!=-100)return it->second.node;int q=it->second.q;auto qq=std::find_if(questions.begin(),questions.end(),[&](const Question&x){return x.q==q;});std::vector<int>ch;for(U b:qq->blocks)if(b&m)ch.push_back(emit(child(s,b),out));if(nodes)out<<',';out<<'['<<q;for(int c:ch)out<<','<<c;out<<']';int id=nodes++;edges+=ch.size();it->second.node=id;return id;}
 void run(int d,const char*file){S s;s.a[E]=(U(1)<<42)-1;s.d=d;int q=solve(s);std::cout<<"budget "<<E<<" depth "<<d<<" root "<<q<<" cache "<<memo.size()<<std::endl;if(q>=0){std::ofstream out(file);out<<'[';int root=emit(s,out);out<<"]\n";std::cout<<"nodes "<<nodes<<" edges "<<edges<<" root_id "<<root<<std::endl;}}
};
int main(int argc,char**argv){try{if(argc!=5)throw std::runtime_error("parts budget depth output");rlimit cap{6500000000ULL,6500000000ULL};setrlimit(RLIMIT_AS,&cap);std::ifstream in(argv[1]);int nq,np;in>>nq>>np;pieces.resize(np);for(U&p:pieces)in>>p;for(int i=0;i<nq;i++){Question q;int n;in>>q.q>>n;q.blocks.resize(n);for(U&b:q.blocks)in>>b;questions.push_back(q);}for(int d=0;d<64;d++){U c=1,t=0;for(int k=0;k<16;k++){if(k==0)c=1;else if(k<=d)c=c*(d-k+1)/k;else c=0;t+=c;W[d][k]=t;}}int e=std::stoi(argv[2]),d=std::stoi(argv[3]);switch(e){case 0:Search<0>().run(d,argv[4]);break;case 1:Search<1>().run(d,argv[4]);break;case 2:Search<2>().run(d,argv[4]);break;case 3:Search<3>().run(d,argv[4]);break;case 4:Search<4>().run(d,argv[4]);break;case 5:Search<5>().run(d,argv[4]);break;case 6:Search<6>().run(d,argv[4]);break;case 7:Search<7>().run(d,argv[4]);break;case 8:Search<8>().run(d,argv[4]);break;default:throw std::runtime_error("Unsupported budget");}}catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 1;}}
