// Adapted from GST v2.48 and v2.49 by Koji Okino (CC BY 4.0).
// Counts single-arc timing bins on odd stars up to k=103 without the chord formulas.
// GCC or Clang, C++17. Each active leaf graph is completed via its SCCs, then
// tested for arc minimality by graph search. Transitions retain every previously installed spoke.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
#include <unordered_map>

using Bits = unsigned __int128;
using Count = mpz_class;
struct Spokes {
    Bits out, in;
    bool contained_in(const Spokes& other) const {
        return !(out & ~other.out) && !(in & ~other.in);
    }
};
struct HashBits {
    std::size_t operator()(Bits b) const {
        return std::uint64_t(b) ^ (std::uint64_t(b >> 64) * 0x9e3779b97f4a7c15ULL);
    }
};
constexpr int max_arms = 103;
constexpr int time_slots = (max_arms + 1) / 2 + 1; // moves use one-based indices
using Adj = std::array<Bits,max_arms + 1>;
using Times = std::array<Count,time_slots>;
Bits bit(int i) { return Bits{1} << i; }
int first(Bits m) { auto lo=std::uint64_t(m); return lo ? __builtin_ctzll(lo) : 64+__builtin_ctzll(std::uint64_t(m>>64)); }
int pop(Bits m) { return __builtin_popcountll(std::uint64_t(m))+__builtin_popcountll(std::uint64_t(m>>64)); }

void add(Count& dst, const Count& n, const Count& scale=1) {
    mpz_addmul(dst.get_mpz_t(), n.get_mpz_t(), scale.get_mpz_t());
}
Bits reachable(const Adj& adj, int root) {
    Bits seen=bit(root), todo=seen;
    while (todo) {
        int u=first(todo);
        todo &= todo-1;
        Bits fresh=adj[u]&~seen;
        seen |= fresh;
        todo |= fresh;
    }
    return seen;
}

struct Active {
    Spokes spokes;
    Times paths{}; // indexed by the move that introduced the auxiliary arc

};

struct Host {
    int k,u,v;
    Bits full,root_rim;
    const Spokes root_spokes{1,1};
    std::array<Count,max_arms + 1> pairings{};
    std::array<Times,time_slots> bins{};

    std::unordered_map<Bits, std::vector<Active>, HashBits> active;
    Bits cycle_path = 0, cycle_boundary;

    Host(int arms, int tail, int head) : k(arms), u(tail), v(head), full(bit(k)-1),
        root_rim(1|bit(k-1)) {
        for (int x=v; x!=u; x=(x+1)%k) cycle_path |= bit(x);
        cycle_boundary = bit(u) | bit((v+k-1)%k);
        pairings[0]=1;
        for (int n=2;n<=k;n+=2) pairings[n]=pairings[n-2]*n*(n-1)/2;
    }
    Spokes canonical(Bits cut) const {
        return {((cut<<1)&full)|(cut>>(k-1)),cut};
    }
    // Candidate spokes already secure strong connectivity. Test all arcs that
    // could be bypassed. An arc with a unique exit or entrance is essential.
    bool minimal(const Adj& leaf, Bits out, Bits in) const {
        Adj adj=leaf, rev{};
        adj[k]=out;
        for (int x=0;x<k;++x) if (in&bit(x)) adj[x] |= bit(k);
        for (int x=0;x<=k;++x)
            for (Bits r=adj[x]; r; r&=r-1) rev[first(r)] |= bit(x);
        for (int x=0;x<=k;++x) {
            if (pop(adj[x])<2) continue;
            for (Bits r=adj[x];r;r&=r-1) {
                int y=first(r);
                if (pop(rev[y])<2) continue;
                adj[x] ^= bit(y);
                bool redundant = (reachable(adj,x)&bit(y)) != 0;
                adj[x] |= bit(y);
                if (redundant) return false;
            }
        }
        return true;
    }

    void completions(Bits cut, std::vector<Active>& states) {
        Adj leaf{},rev{};
        for(int x=0;x<k;++x) if (!(cut&bit(x))) {
            int y=(x+1)%k;
            leaf[x]=bit(y); rev[y]=bit(x);
        }
        leaf[u]|=bit(v); rev[v]|=bit(u);
        // The initial two spokes cannot be deleted on a chain using the arc.
        if (reachable(leaf,0)!=reachable(rev,0)) return;
        std::vector<Bits> out{0},in{0};
        auto extend=[](std::vector<Bits>& choices,Bits component) {
            if ((component&(component-1))==0) {
                for(auto& mask:choices) mask|=component;
                return;
            }
            std::vector<Bits> next;
            for(Bits old:choices) for(Bits c=component;c;c&=c-1)
                next.push_back(old|bit(first(c)));
            choices.swap(next);
        };
        for(Bits todo=full;todo;) {
            int x=first(todo);
            Bits downstream=reachable(leaf,x), upstream=reachable(rev,x);
            Bits c=downstream&upstream;
            todo&=~c;
            Bits choices=(c&1)?1:c;
            if (upstream==c) extend(out,choices);
            if (downstream==c) extend(in,choices);
        }
        for(Bits a:out) for(Bits b:in) if (minimal(leaf,a,b))
            states.push_back({{a,b},{}});
    }


    void process(Bits cut) {
        const int n=pop(cut);
        if (n%2) return;
        const int t=n/2;
        const bool isolated = u!=0 && v!=0 && (cut&root_rim)==root_rim;
        const bool cycle = ((cycle_path&1) || u==0) && !(cut&cycle_path)
                           && (cut&cycle_boundary)==cycle_boundary;
        if (!isolated && !cycle) return;
        std::vector<Active> states;
        completions(cut, states);
        for(auto& now:states) {
            for(Bits a=cut;a;a&=a-1) {
                Bits one=bit(first(a));
                for(Bits b=a&(a-1);b;b&=b-1) {
                    Bits before=cut^one^bit(first(b));
                    if (!before || (before&root_rim)==root_rim) {
                        Spokes prior=before?canonical(before):root_spokes;
                        if (prior.contained_in(now.spokes))
                            add(now.paths[t],before?pairings[n-4]:1);
                    }
                    const auto it=active.find(before);
                    if (it == active.end()) continue;
                    for(const auto& old:it->second)
                        if (old.spokes.contained_in(now.spokes))
                            for(int i=1;i<t;++i) add(now.paths[i],old.paths[i]);
                }
            }
            // Removal uses one rim deletion and the auxiliary deletion.
            for(Bits r=full^cut;r;r&=r-1) {
                Bits after=cut|bit(first(r));
                if (!now.spokes.contained_in(canonical(after))) continue;
                for(int i=1;i<=t;++i) add(bins[i][t+1],now.paths[i],pairings[k-n-1]);
            }
        }
        states.erase(std::remove_if(states.begin(), states.end(), [](const Active& state) {
            return std::none_of(state.paths.begin(), state.paths.end(), [](const Count& n) { return n!=0; });
        }), states.end());
        if (!states.empty()) active.emplace(cut,std::move(states));
    }

    void run(int last) {
        if (last<=3) {
            // process() can accept only cuts containing root_rim or cycle_boundary.
            // Enumerate those two families in increasing cut size, once per cut.
            for (int extra=0;extra<=2*(last-2);extra+=2) for (int which : {0,1}) {
                Bits base = which ? cycle_boundary : root_rim;
                if (!which && (u==0 || v==0)) continue;
                auto visit = [&](Bits mask) {
                    if (which && u!=0 && v!=0 && (mask&root_rim)==root_rim) return;
                    process(mask);
                };
                if (extra==0) { visit(base); continue; }
                for (Bits a=full^base; a; a&=a-1)
                    for (Bits b=a&(a-1); b; b&=b-1)
                        visit(base|bit(first(a))|bit(first(b)));
            }
            return;
        }
        if (u==0 || v==0) {
            // An incident chord keeps the start on an isolated leaf cycle.
            // The two boundary cuts are required. Enumerate outside submasks
            // in increasing order so every active predecessor is available.
            Bits free_bits = full & ~(cycle_path|cycle_boundary);
            Bits subset = 0;
            do {
                process(subset|cycle_boundary);
                subset=(subset-free_bits)&free_bits;
            } while (subset);
            return;
        }
        for(Bits cut=1;cut<=full;++cut) process(cut);
    }
};

void write_arc(int k,int u,int v,int last) {
    Host graph(k,u,v);
    graph.run(last);
    for(int j=2;j<=last;++j) for(int i=1;i<j;++i)
        std::cout<<k<<'\t'<<u<<'\t'<<v<<'\t'<<i<<'\t'<<j<<'\t'<<graph.bins[i][j]<<'\n';
}
int main(int argc,char** argv) {
    if(argc<3 || argc>5) return 2;
    int k=std::stoi(argv[1]);
    if(k<3 || k>max_arms || k%2==0) return 2;
    if(argc==3 && std::string(argv[2])=="--first") {
        for(int u=0;u<k;++u) for(int v=0;v<k;++v)
            if(v!=u && v!=(u+1)%k) write_arc(k,u,v,2);
        return 0;
    }
    if(argc<4) return 2;
    int u=std::stoi(argv[2]),v=std::stoi(argv[3]),last=argc==5?std::stoi(argv[4]):(k+1)/2;
    if(u<0 || u>=k || v<0 || v>=k || u==v || v==(u+1)%k) return 2;
    if(last!=2 && last!=3 && last!=(k+1)/2) return 2;
    if(last>(k+1)/2) return 2;
    if(k>13 && last>3 && !((u==0 && v<=20) || (v==0 && k-u<=20))) return 2;
    write_arc(k,u,v,last);
}
