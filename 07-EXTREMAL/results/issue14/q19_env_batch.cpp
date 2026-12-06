// Batched anchored weak-face envelope pass. Input targets are nine integers per row:
// marker types, slack, actual marker masks, private count, three private row lengths.
#define main ordinary_board_main
#include "q19_board.cpp"
#undef main
#include <map>
#include <set>

struct Rule {int v,price;Word mask,holes;};
using Test=std::array<int,9>;
int main(int argc,char**argv) {
    if(argc!=3) return 2;
    std::ifstream env(argv[1]),targets(argv[2]); if(!env||!targets)return 2;
    std::vector<Rule> rules;std::map<int,int> prices;int v,price,n;
    while(env>>v>>price>>n) {
        prices[v]=price;
        for(int i=0;i<n;++i) {
            Word m,h;if(!(env>>m>>h)) return 2;
            rules.push_back({v,price,m,h});
        }
    }
    if(prices.size()!=27)return 2;
    std::map<Test,bool> results;Test t;
    while(targets>>t[0]) {
        for(int i=1;i<9;++i) if(!(targets>>t[i]))return 2;
        if(t[2]<0 || t[2]>1) return 2;
        results.emplace(t,false);
    }
    constexpr Word full=(1u<<27)-1;
    for(int skip=-1;skip<27;++skip) {
        Word hole=skip<0 ? 0:1u<<skip;
        std::map<int,std::set<Word>> masks;
        for(const auto&r:rules) if(!(r.holes&~hole) && !(r.mask&hole)) masks[r.v].insert(r.mask);
        Solver s;
        for(const auto& [type,ms]:masks) {
            int x=type/100,y=type/10%10,z=type%10;
            for(Word m:ms) {
                int cost=pop(m)-3*(x+y+z-6);
                if(cost<=1-pop(hole))s.buckets[top(m)].push_back({m,type,x,y,z,cost,prices.at(type)});
            }
        }
        for(auto &[test,ok]:results) {
            if(ok)continue;
            auto [a,b,slack,ma,mb,e,x,y,z]=test;Word A=ma,B=mb;
            if(A&B || !masks[a].count(A)||!masks[b].count(B)) continue;
            int budget=slack-pop(hole)-pop(A)-pop(B)+prices.at(a)+prices.at(b);
            if(budget<0)continue;
            int surplus=(27-prices.at(a)-prices.at(b)-slack)/3;
            if(x+y+z!=6*e+surplus)return 3;
            const auto &vals=s.collect(full^hole^A^B,0,e,budget);
            ok=std::find(vals.begin(),vals.end(),32*x+y)!=vals.end();
        }
    }
    for(const auto &[test,ok]:results) {
        for(int value:test)std::cout<<value<<' ';
        std::cout<<int(ok)<<'\n';
    }
    return 0;
}
