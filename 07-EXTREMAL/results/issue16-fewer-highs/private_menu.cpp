// Exhaust a single three-row multiset with fixed oriented deficits.
// An unfinished search returns OPEN and supplies no exclusion.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using Triple=std::array<int,3>;
using Pattern=std::vector<Triple>;
struct Letter {Triple c; int price;};
struct Obstruction {Pattern columns;};
std::vector<Letter> letters;
std::vector<Obstruction> forbidden;
int total(Triple c) {return c[0]+c[1]+c[2];}
int code(Triple c) {return 100*c[0]+10*c[1]+c[2];}
Triple decode(int n) {return {n/100,n/10%10,n%10};}
int price(Triple c) {
    std::sort(c.begin(),c.end());
    int r=total(c)>8 ? c[0]*c[1] : std::max(c[1]+2*c[0]-2,(c[0]*c[1]*c[2]+3)/4);
    return r-4*(total(c)-8);
}
bool assign(const std::vector<unsigned>& mask,int i,unsigned used) {
    if(i==int(mask.size()))return true;
    for(unsigned avail=mask[i]&~used;avail;avail&=avail-1) {
        unsigned b=avail&-avail;
        if(assign(mask,i+1,used|b))return true;
    }
    return false;
}
bool violates(const Pattern& cols) {
    for(const auto& cut:forbidden) {
        if(cut.columns.size()>cols.size())break;
        std::vector<unsigned> mask;
        for(Triple a:cut.columns) {
            unsigned v=0;
            for(unsigned j=0;j<cols.size();++j)
                if(a[0]<=cols[j][0] && a[1]<=cols[j][1] && a[2]<=cols[j][2])v|=1U<<j;
            if(!v)break;
            mask.push_back(v);
        }
        if(mask.size()!=cut.columns.size())continue;
        std::sort(mask.begin(),mask.end(),[](unsigned a,unsigned b){return __builtin_popcount(a)<__builtin_popcount(b);});
        if(assign(mask,0,0))return true;
    }
    return false;
}
std::array<int,5> add(std::array<int,5> h,Triple c) {
    int v=total(c);
    for(int j=0;j<4;++j)h[j]+=std::max(0,v-8-j);
    h[4]+=v>=11;
    return h;
}
struct Search {
    int nodes=0;
    int limit;
    Pattern cols;
    bool open=false;
    bool visit(int left,int first,Triple need,int fee,std::array<int,5> layers) {
        if(++nodes>limit){open=true;return false;}
        if(left==0)return total(need)==0 && !violates(cols);
        for(int i=first;i<int(letters.size());++i) {
            Triple c=letters[i].c,rest=need;
            if(letters[i].price>fee)break;
            bool feasible=true;
            for(int j=0;j<3;++j) {
                rest[j]-=4-c[j];
                if(rest[j]<0 || rest[j]>3*(left-1))feasible=false;
            }
            if(!feasible)continue;
            auto next=add(layers,c);
            if(next[0]>16||next[1]>9||next[2]>4||next[3]>1||next[4]>3)continue;
            cols.push_back(c);
            if(visit(left-1,i,rest,fee-letters[i].price,next))return true;
            cols.pop_back();
            if(open)return false;
        }
        return false;
    }
};
int main(int argc,char** argv) {
    assert(argc==4);
    std::ifstream cuts(argv[1]),tasks(argv[2]);assert(cuts && tasks);
    int n;
    while(cuts>>n) {
        Pattern p;
        for(int j=0;j<n;++j){int v;cuts>>v;p.push_back(decode(v));}
        forbidden.push_back({p});
    }
    std::sort(forbidden.begin(),forbidden.end(),[](const auto& a,const auto& b){return a.columns.size()<b.columns.size();});
    for(int i=1;i<=4;++i)for(int j=1;j<=4;++j)for(int k=1;k<=4;++k) {
        Triple c={i,j,k};letters.push_back({c,price(c)});
    }
    std::sort(letters.begin(),letters.end(),[](const auto& a,const auto& b){return a.price==b.price?a.c<b.c:a.price<b.price;});
    int id,e,fee,cv;Triple need;
    while(tasks>>id>>e>>fee>>cv>>need[0]>>need[1]>>need[2]) {
        assert(e>=0 && e<=24 && fee>=0);
        Triple c=decode(cv);
        Search test{0,std::stoi(argv[3]),{c},false};
        bool ok=test.visit(e,0,need,fee,add({},c));
        std::cout<<id<<' '<<(ok?"COUNTS":test.open?"OPEN":"EXCLUDED")<<' '<<test.nodes;
        if(ok)for(auto x:test.cols)std::cout<<' '<<code(x);
        std::cout<<'\n';
    }
    assert(tasks.eof());
}
