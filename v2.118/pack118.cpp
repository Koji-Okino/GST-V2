#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <zlib.h>
struct Row{uint16_t q=0,n=0;int32_t child[7]={};};static_assert(sizeof(Row)==32);
int main(int argc,char**argv){try{if(argc!=4)throw std::runtime_error("input budget directory");std::ifstream in(argv[1]);char c;int e=std::stoi(argv[2]);std::string dir=argv[3];uint64_t total=0,edges=0;gzFile out=nullptr;int part=-1;
 auto next=[&](){char z;do{if(!in.get(z))throw std::runtime_error("Unexpected EOF");}while(z==' '||z=='\n'||z=='\r'||z=='\t');return z;};
 if(next()!='[')throw std::runtime_error("outer array");while(true){c=next();if(c==']')break;if(c!= '[')throw std::runtime_error("row");Row r;int q;in>>q;r.q=q;while((c=next())==','){if(r.n>=7)throw std::runtime_error("arity");in>>r.child[r.n++];}if(c!=']'||r.n<2)throw std::runtime_error("row close");if(total%1000000==0){if(out&&gzclose(out)!=Z_OK)throw std::runtime_error("gzip close");part++;std::string path=dir+"/strategyI"+std::to_string(e)+"_"+std::to_string(part)+".bin.gz";out=gzopen(path.c_str(),"wb9");if(!out)throw std::runtime_error("gzip open");}if(gzwrite(out,&r,sizeof r)!=sizeof r)throw std::runtime_error("gzip write");total++;edges+=r.n;c=next();if(c==']')break;if(c!=',')throw std::runtime_error("comma");}
 if(out&&gzclose(out)!=Z_OK)throw std::runtime_error("gzip close");std::cout<<"{\"e\":"<<e<<",\"nodes\":"<<total<<",\"edges\":"<<edges<<",\"parts\":"<<part+1<<",\"record_bytes\":32,\"nodes_per_part\":1000000}\n";
 }catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 1;}}
