#include "rank_boxes.hpp"
#include <iostream>
#include <random>

using namespace issue16_boxes;
using Words=std::array<std::string,3>;

int lcs(const std::string& a,const std::string& b) {
    std::vector<int> row(b.size()+1);
    for (char x:a) {
        int prev=0;
        for (int j=1;j<=int(b.size());++j) {
            int d=row[j];
            row[j]=x==b[j-1] ? prev+1 : std::max(row[j],row[j-1]);
            prev=d;
        }
    }
    return row.back();
}

Mask direct(const Words& w,const CutGraph::Domains& d) {
    Mask out=0;
    for (Mask aa=d[0];aa;aa&=aa-1) for (Mask bb=d[1];bb;bb&=bb-1) for (Mask cc=d[2];cc;cc&=cc-1) {
        int cuts[3]={first(aa),first(bb),first(cc)};
        int lo[3],hi[3];
        for (int p=0;p<3;++p) {
            int u=pairs[p][0],v=pairs[p][1];
            lo[p]=lcs(w[u].substr(0,cuts[u]),w[v].substr(0,cuts[v]));
            hi[p]=3-lcs(w[u].substr(cuts[u]),w[v].substr(cuts[v]));
        }
        for (int x=lo[0];x<=hi[0];++x) for (int y=lo[1];y<=hi[1];++y)
            for (int z=lo[2];z<=hi[2];++z) out|=bit(16*x+4*y+z);
    }
    return out;
}

int main() {
    Words w{"000011","110000","10101"};
    std::vector<Col> cols{{4,4,2},{2,2,3},{2,3,3}};
    std::vector<Letter> state(cols.size());
    Positions pos{};
    std::array<bool,16> placed{};
    std::array<Col,16> n{};
    for (int r=0;r<3;++r) for (int j=0;j<int(w[r].size());++j) {
        int a=w[r][j]-'0'; placed[a]=true; pos[r][a][n[a][r]++]=j;
    }
    CutGraph cuts;
    cuts.configure(w);
    if (!intervals(cols,w,pos,placed,state,&cuts)) return 2;
    std::mt19937_64 rng(160644);
    for (int test=0;test<80;++test) {
        auto d=cuts.full;
        if (test) for (auto& m:d) m&=rng();
        if (cuts.cells(d)!=direct(w,d)) throw std::runtime_error("triangle-index disagreement");
    }
    // A 64-letter old row needs no 65-bit mask when no dense column is missing.
    std::vector<Col> sparse(16,{4,0,0});
    Words edge{};
    for (int a=0;a<16;++a) edge[0]+=std::string(4,char('0'+a));
    if (!rank_boxes_possible(sparse,edge)) throw std::runtime_error("64-symbol full old row");
    // With one occurrence still missing the last legal gap has bit index 63.
    Words boundary{std::string(63,'A'),"",""};
    CutGraph bound;
    bound.configure(boundary);
    if (bound.full[0]!=all || bound.full[1]!=1 || bound.full[2]!=1) return 3;
    Words saturated{};
    for (int a=0;a<7;++a) saturated[0]+=std::string(4,char('0'+a));
    saturated[1]=std::string(saturated[0].rbegin(),saturated[0].rend());
    for (int i=0;i<4;++i) for (int j=0;j<4;++j) saturated[2]+=char('0'+3+i-j);
    CutGraph strong;
    strong.configure(saturated);
    std::vector<Letter> empty;
    if (!intervals({},saturated,pos,placed,empty,&strong)) return 4;
    Mask strong_e=strong.cells(strong.full);
    if (strong_e!=direct(saturated,strong.full)) return 5;
    std::cout<<"{\"triangle_index_checks\":80,\"full_anchor_E_cells\":"
             <<pop(cuts.cells(cuts.full))<<",\"grid_anchor_E_cells\":"
             <<pop(strong_e)<<",\"boundary_checks\":2}\n";
}
