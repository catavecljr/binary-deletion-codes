// Enumerate ordered private length totals for a three-word board with marked symbols.
// Build with g++ -O3 -std=c++17. Run q19_board masks.txt 113_2_4 > 113_2_4.json
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>

using Word = std::uint32_t;
struct Tile {
    Word mask;
    int type, x, y, z, cost, price;
};
int pop(Word x) {return __builtin_popcount(x);}
int top(Word x) {return 31-__builtin_clz(x);}
struct Solver {
    std::array<std::vector<Tile>,27> buckets;
    std::vector<int> marked, prices;
    std::unordered_map<std::uint64_t,std::vector<int>> memo;
    std::vector<std::array<int,3>> witness;

    const std::vector<int>& collect(Word board,int flags,int e,int slack) {
        const std::uint64_t key=(std::uint64_t(board)<<12)|(flags<<8)|(e<<3)|slack;
        auto insertion=memo.try_emplace(key);
        auto &answer=insertion.first->second;
        if (!insertion.second) return answer;
        if (!board) {
            if (!flags && !e && !slack) answer.push_back(0);
            return answer;
        }
        int credit=pop(board)-slack;
        for (unsigned i=0;i<marked.size();++i) if (flags&(1<<i)) credit-=prices[i];
        // At most one 333 on a board, since its diagonal contains 111.
        if (credit%3 || credit>3*(2*e+(e>0)) || credit < -9*e) return answer;
        std::array<bool,1024> seen{};
        auto add=[&](Word rest,int fl,int left,int budget,int off) {
            for (int p:collect(rest,fl,left,budget)) {
                if (!seen[p+off]) {
                    seen[p+off]=true;
                    answer.push_back(p+off);
                }
            }
        };
        int idx=top(board);
        if (slack) add(board^(Word(1)<<idx),flags,e,slack-1,0);
        for (const auto &t:buckets[idx]) {
            if ((t.mask&board)!=t.mask) continue;
            if (e && t.cost<=slack)
                add(board^t.mask,flags,e-1,slack-t.cost,32*t.x+t.y);
            for (unsigned i=0;i<marked.size();++i) {
                if (!(flags&(1<<i)) || marked[i]!=t.type) continue;
                if (pop(t.mask)-t.price<=slack)
                    add(board^t.mask,flags^(1<<i),e,slack-pop(t.mask)+t.price,0);
                break; // indistinguishable marks of exactly the same ordered profile
            }
        }
        return answer;
    }

    bool trace(Word board,int flags,int e,int slack,int target) {
        if (!board) return !flags && !e && !slack && !target;
        auto descend=[&](Word rest,int fl,int left,int budget,int goal) {
            if (goal<0) return false;
            const auto &opts=collect(rest,fl,left,budget);
            return std::find(opts.begin(),opts.end(),goal)!=opts.end() &&
                   trace(rest,fl,left,budget,goal);
        };
        int idx=top(board);
        if (slack && descend(board^(Word(1)<<idx),flags,e,slack-1,target)) return true;
        for (const auto &t:buckets[idx]) {
            if ((t.mask&board)!=t.mask) continue;
            if (e && t.cost<=slack && descend(board^t.mask,flags,e-1,slack-t.cost,target-32*t.x-t.y)) {
                witness.push_back({t.type,int(t.mask),0}); return true;
            }
            for (unsigned i=0;i<marked.size();++i) {
                if (!(flags&(1<<i)) || marked[i]!=t.type) continue;
                if (pop(t.mask)-t.price<=slack && descend(board^t.mask,flags^(1<<i),e,slack-pop(t.mask)+t.price,target)) {
                    witness.push_back({t.type,int(t.mask),int(i)+1}); return true;
                }
                break;
            }
        }
        return false;
    }
};

int main(int argc,char**argv) {
    if (argc!=3 && argc!=5) return 2;
    std::stringstream spec(argv[2]); std::string token;
    std::vector<int> args;
    while (getline(spec,token,'_')) args.push_back(std::stoi(token));
    if (args.size()<3 || args.size()>5) return 2;
    int e=args.back(); args.pop_back(); int slack=args.back(); args.pop_back();
    if (slack<0 || slack>2 || e<0 || e>9) return 2;
    Solver s; s.marked=args;
    std::unordered_map<int,int> price_for;
    std::ifstream in(argv[1]); if (!in) return 2;
    int type,price,n;
    while (in>>type>>price>>n) {
        price_for[type]=price;
        int x=type/100,y=type/10%10,z=type%10;
        bool marked=std::find(args.begin(),args.end(),type)!=args.end();
        std::vector<Word> masks(n);
        for (auto &m:masks) if (!(in>>m)) return 2;
        if (!marked && price-3*(x+y+z-6)>slack) continue;
        std::unordered_set<Word> lookup(masks.begin(),masks.end());
        for (Word m:masks) {
            int cost=pop(m)-3*(x+y+z-6);
            if (cost>slack && (!marked || pop(m)-price>slack)) continue;
            // Replacing a valid tile by a valid strict subset only frees cells.
            // The supplied masks have cardinalities between price and price+2.
            bool dominated=false;
            for (Word a=m; a && !dominated; a&=a-1) {
                Word keep=m^(a&-a);
                if (lookup.count(keep)) dominated=true;
                if (pop(m)>=price+2) for (Word b=a&(a-1);b && !dominated;b&=b-1)
                    if (lookup.count(keep^(b&-b))) dominated=true;
            }
            if (!dominated)
                s.buckets[top(m)].push_back({m,type,x,y,z,cost,price});
        }
    }
    if (price_for.size()!=27) return 2;
    for (auto a:args) s.prices.push_back(price_for.at(a));
    Word board=(Word(1)<<27)-1; int flags=(1<<args.size())-1;
    auto out=s.collect(board,flags,e,slack);
    std::sort(out.begin(),out.end());
    std::cout<<"{\"marked\":[";
    for (unsigned i=0;i<args.size();++i) std::cout<<(i?",":"")<<'"'<<args[i]<<'"';
    std::cout<<"],\"slack\":"<<slack<<",\"e\":"<<e<<",\"length_pairs\":[";
    for (unsigned i=0;i<out.size();++i) std::cout<<(i?",":"")<<'['<<out[i]/32<<','<<out[i]%32<<']';
    std::cout<<"],\"states\":"<<s.memo.size();
    if (argc==5) {
        if (!s.trace(board,flags,e,slack,32*std::stoi(argv[3])+std::stoi(argv[4]))) return 3;
        std::cout<<",\"trace\":[";
        for (unsigned i=0;i<s.witness.size();++i) {
            auto a=s.witness[i];
            std::cout<<(i?",":"")<<'['<<a[0]<<','<<a[1]<<','<<a[2]<<']';
        }
        std::cout<<']';
    }
    std::cout<<"}\n";
}
