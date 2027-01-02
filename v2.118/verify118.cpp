// Full graph verification. This program contains no strategy search or pruning rules.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
#include <sys/resource.h>
#include <zlib.h>
using U=uint64_t;
struct Row{uint16_t q,n;int32_t child[7];};static_assert(sizeof(Row)==32);
struct Query{char kind;std::vector<U>blocks;};
std::vector<Query>qs;std::array<int,42>sizes;
void check(bool v,const char*s){if(!v)throw std::runtime_error(s);}
U plus(U a,U b){check(b<=std::numeric_limits<U>::max()-a,"path overflow");return a+b;}
template<int E>void verify(int d,U N,const std::string&dir){
 struct State{std::array<U,E+1>a{};U ways=0;int32_t parent=-1;uint16_t question=0;int8_t depth=-1;uint8_t branch=0;};
 std::vector<State>states(N);states.back().a[E]=(U(1)<<42)-1;states.back().ways=1;states.back().depth=0;
 std::vector<std::array<int,2>> witness;int witness_answer=-1;U edges=0,visited=0;std::array<U,64>hist{};int np=(N+999999)/1000000;
 for(int p=np-1;p>=0;p--){U start=U(p)*1000000,count=std::min(U(1000000),N-start);std::vector<Row>rows(count);std::string path=dir+"/strategyI"+std::to_string(E)+"_"+std::to_string(p)+".bin.gz";gzFile file=gzopen(path.c_str(),"rb");check(file,"gzip open");int n=gzread(file,rows.data(),count*sizeof(Row));check(n==count*sizeof(Row),"gzip length");char extra;check(gzread(file,&extra,1)==0,"gzip trailing bytes");check(gzclose(file)==Z_OK,"gzip integrity");
  for(U k=count;k-->0;){U id=start+k;const Row&r=rows[k];State&s=states[id];s.question=r.q;check(s.depth>=0&&s.depth<d&&s.ways>0,"unreachable or depth");U m=0;for(U v:s.a){check(!(m&v),"overlapping budgets");m|=v;}check(std::popcount(m)>1,"noninternal state");check(r.q<qs.size()&&qs[r.q].kind=='I',"noninterval question");check(r.n>=2&&r.n<=7,"arity range");for(int j=r.n;j<7;j++)check(r.child[j]==0,"padding");int j=0;
   for(U b:qs[r.q].blocks){if(!(m&b))continue;check(j<r.n,"missing branch");int child=r.child[j++];std::array<U,E+1>a{};U unionmask=0;for(int budget=0;budget<=E;budget++){a[budget]=(s.a[budget]&b)|(budget<E?s.a[budget+1]&~b:0);unionmask|=a[budget];}edges++;
    if(child<0){int answer=-1-child;check(answer>=0&&answer<42&&unionmask==(U(1)<<answer),"incorrect leaf");check(s.ways<=std::numeric_limits<U>::max()/sizes[answer],"path multiplication overflow");hist[s.depth+1]=plus(hist[s.depth+1],s.ways*sizes[answer]);if(s.depth+1==d&&witness.empty()){witness_answer=answer;witness.push_back({r.q,j-1});int cur=id;while(states[cur].parent>=0){int par=states[cur].parent;witness.push_back({states[par].question,states[cur].branch});cur=par;}std::reverse(witness.begin(),witness.end());}}
    else{check(U(child)<id,"not a DAG");State&t=states[child];if(t.depth<0){t.a=a;t.depth=s.depth+1;t.parent=id;t.branch=j-1;}else check(t.a==a&&t.depth==s.depth+1,"inconsistent shared node");t.ways=plus(t.ways,s.ways);}
   }
   check(j==r.n,"extra branch");visited++;
  }
 }
 check(visited==N&&hist[d]>0,"not sharp depth");U paths=0;for(U n:hist)paths=plus(paths,n);struct rusage r;getrusage(RUSAGE_SELF,&r);
 std::cout<<"{\"e\":"<<E<<",\"depth\":"<<d<<",\"nodes\":"<<N<<",\"edges\":"<<edges<<",\"paths\":"<<paths<<",\"interval_nodes\":"<<visited<<",\"max_rss_kib\":"<<r.ru_maxrss<<",\"depths\":{";bool first=true;for(int i=0;i<64;i++)if(hist[i]){if(!first)std::cout<<',';first=false;std::cout<<'\"'<<i<<"\":"<<hist[i];}std::cout<<"},\"witness_class\":"<<witness_answer<<",\"witness\":[";for(size_t i=0;i<witness.size();i++){if(i)std::cout<<',';std::cout<<'['<<witness[i][0]<<','<<witness[i][1]<<']';}std::cout<<"]}\n";
}
int main(int argc,char**argv){try{check(argc==6,"metadata budget depth nodes data_dir");rlimit cap{6500000000ULL,6500000000ULL};setrlimit(RLIMIT_AS,&cap);check(std::endian::native==std::endian::little,"little endian required");std::ifstream in(argv[1]);int n;in>>n;qs.resize(n);for(auto&q:qs){int k;in>>q.kind>>k;q.blocks.resize(k);for(U&b:q.blocks)in>>b;check(std::is_sorted(q.blocks.begin(),q.blocks.end()),"partition order");U seen=0;for(U b:q.blocks){check(b&&!(seen&b),"partition overlap");seen|=b;}check(seen==((U(1)<<42)-1),"partition coverage");}int ns=0;for(int&s:sizes){in>>s;check(s>0,"class size");ns+=s;}check(in.good()&&ns==70,"metadata classes");int e=std::stoi(argv[2]),d=std::stoi(argv[3]);U N=std::stoull(argv[4]);check(N>0&&N<2147483648ULL,"nodes range");std::string dir=argv[5];switch(e){case 0:verify<0>(d,N,dir);break;case 1:verify<1>(d,N,dir);break;case 2:verify<2>(d,N,dir);break;case 3:verify<3>(d,N,dir);break;case 4:verify<4>(d,N,dir);break;case 5:verify<5>(d,N,dir);break;case 6:verify<6>(d,N,dir);break;case 7:verify<7>(d,N,dir);break;case 8:verify<8>(d,N,dir);break;default:throw std::runtime_error("budget range");}}catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 1;}}
