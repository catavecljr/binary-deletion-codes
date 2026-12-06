#pragma once
#include "rank_boxes.hpp"
#include <fstream>
#include <map>
#include <set>

// A rank-box catalogue MUST contain all actual image masks through its declared
// cap, including dominated supersets. Build this format with prepare_box_catalog.py.
namespace issue16_box_catalog {
using namespace issue16_boxes;

struct Domain {
    int cap=0;
    std::vector<Mask> masks; // sorted by cardinality, then by numeric value
    std::array<std::size_t,66> at{};
    std::array<Mask,65> unions{},intersections{};
    void finish() {
        std::sort(masks.begin(),masks.end(),[](Mask a,Mask b) {
            int x=pop(a),y=pop(b); return x==y ? a<b : x<y;
        });
        intersections.fill(all);
        std::size_t i=0;
        for (int k=0;k<=64;++k) {
            at[k]=i;
            while (i<masks.size() && pop(masks[i])==k) {
                unions[k]|=masks[i]; intersections[k]&=masks[i]; ++i;
            }
        }
        at[65]=i;
    }
};

inline int pair_axis(int a,int b) {
    if (a>b) std::swap(a,b);
    return a==0 ? b-1 : 2;
}

inline Domain orient(const Col& c,int cap,const std::vector<Mask>& raw) {
    std::array<int,3> src{0,1,2};
    std::stable_sort(src.begin(),src.end(),[&](int i,int j){return c[i]>c[j];});
    std::array<int,3> dst{};
    for (int i=0;i<3;++i) dst[src[i]]=i;
    int axes[3]={pair_axis(dst[0],dst[1]),pair_axis(dst[0],dst[2]),pair_axis(dst[1],dst[2])};
    Mask lookup[8][256]{};
    for (int j=0;j<8;++j) for (int x=1;x<256;++x) {
        int cell=8*j+__builtin_ctz(unsigned(x));
        int v[3]={cell/16,(cell/4)%4,cell%4};
        lookup[j][x]=lookup[j][x&(x-1)]|bit(16*v[axes[0]]+4*v[axes[1]]+v[axes[2]]);
    }
    Domain dom;
    dom.cap=cap; dom.masks.reserve(raw.size());
    for (Mask m:raw) {
        Mask mapped=0;
        for (int j=0;j<8;++j) mapped|=lookup[j][(m>>(8*j))&255];
        dom.masks.push_back(mapped);
    }
    dom.finish();
    return dom;
}

class RankBoxCatalog {
    std::map<Col,Domain> domains;
public:
    // When requested is empty prepare every distinct orientation. Otherwise
    // only prepare orientations used by this profile or batch of profiles.
    explicit RankBoxCatalog(const std::string& path,const std::vector<Col>& requested={}) {
        std::ifstream f(path);
        std::string token;
        if (!(f>>token) || token!="rank-box-catalog-v1") throw std::runtime_error("invalid catalogue header");
        std::set<Col> wanted(requested.begin(),requested.end());
        std::set<std::string> types;
        while (f>>token && token!="end") {
            if (token.size()!=3 || token.find_first_not_of("1234")!=std::string::npos ||
                token[0]<token[1] || token[1]<token[2] || !types.insert(token).second)
                throw std::runtime_error("invalid catalogue type");
            Col c{token[0]-'0',token[1]-'0',token[2]-'0'};
            int cap;
            std::size_t n;
            if (!(f>>cap>>n) || cap<cost(c) || cap>64) throw std::runtime_error("invalid mask cap");
            std::vector<Mask> raw;
            raw.reserve(n);
            for (std::size_t i=0;i<n;++i) {
                std::string s;
                if (!(f>>s) || s.size()!=16 || s.find_first_not_of("0123456789abcdef")!=std::string::npos)
                    throw std::runtime_error("invalid mask");
                Mask m=std::stoull(s,nullptr,16);
                if ((i && m<=raw.back()) || pop(m)<cost(c) || pop(m)>cap)
                    throw std::runtime_error("invalid mask order or size");
                raw.push_back(m);
            }
            std::sort(c.begin(),c.end());
            do {
                if (wanted.empty() || wanted.count(c)) domains.emplace(c,orient(c,cap,raw));
            } while (std::next_permutation(c.begin(),c.end()));
        }
        if (token!="end" || f>>token) throw std::runtime_error("invalid catalogue end");
    }
    const Domain* get(Col c) const {
        auto it=domains.find(c); return it==domains.end()?nullptr:&it->second;
    }
};

struct Stamp {
    Mask forced=0,possible=0;
    int lower=-1,upper=-1;
    bool same(const Letter& x,int hi) const {
        return lower==x.lower && upper==hi && forced==x.forced && possible==x.possible;
    }
};

// Hitting a smaller box implies hitting every box containing it. A mandatory
// occupied cell already hits any box containing that cell.
inline std::vector<Mask> minimal_boxes(const Letter& x) {
    std::vector<Mask> out,tmp;
    for (int j=0;j<x.nbox;++j) if (!(x.box[j]&x.forced)) tmp.push_back(x.box[j]&x.possible);
    std::sort(tmp.begin(),tmp.end(),[](Mask a,Mask b) {
        int p=pop(a),q=pop(b); return p==q?a<b:p<q;
    });
    for (Mask v:tmp) {
        bool implied=false;
        for (Mask u:out) if (!(u&~v)) { implied=true; break; }
        if (!implied) out.push_back(v);
    }
    return out;
}

inline bool filter(std::vector<Letter>& state,const std::array<bool,16>& placed,
                   const RankBoxCatalog& catalog,std::size_t scan_limit) {
    std::array<Stamp,16> last{};
    const bool bounded=scan_limit!=0;
    for (;;) {
        if (!propagate(state)) return false;
        int total=0;
        for (const auto& x:state) total+=x.lower;
        bool changed=false;
        for (int a=0;a<int(state.size());++a) {
            auto& x=state[a];
            if (!x.nbox || x.exact) continue;
            int upper=64-total+x.lower;
            const Domain* d=catalog.get(x.col);
            if (!d || d->cap<upper || last[a].same(x,upper)) continue;
            last[a]={x.forced,x.possible,x.lower,upper};
            auto from=d->at[x.lower],to=d->at[upper+1];
            if (from==to) return false;
            Mask any=0,every=all;
            int lowest=65;
            for (int k=x.lower;k<=upper;++k) if (d->at[k]<d->at[k+1]) {
                any|=d->unions[k]; every&=d->intersections[k]; lowest=std::min(lowest,k);
            }
            // Unplaced letters already satisfy every universal rank box.
            // When all masks in the size range obey the current occupancy
            // constraints their exact marginals are available in O(upper-lower).
            if (placed[a] || (any&~x.possible) || (x.forced&~every)) {
                // Skip this entire optional refinement if its scan budget is
                // insufficient. A prefix of a catalogue can never refute a state.
                if (bounded && to-from>scan_limit) continue;
                if (bounded) scan_limit-=to-from;
                auto boxes=placed[a]?minimal_boxes(x):std::vector<Mask>{};
                any=0; every=all; lowest=65;
                std::vector<Mask> small;
                int count=0;
                for (std::size_t j=from;j<to;++j) {
                    Mask m=d->masks[j];
                    if ((m&~x.possible)||(x.forced&~m)) continue;
                    bool ok=true;
                    for (Mask b:boxes) if (!(b&m)) {ok=false;break;}
                    if (!ok) continue;
                    any|=m; every&=m; lowest=std::min(lowest,pop(m)); ++count;
                    if (count<=128) small.push_back(m);
                }
                if (!count) return false;
                if (count<=128) {
                    x.images=std::move(small); x.exact=true; changed=true;
                }
            }
            Mask new_forced=x.forced|every, new_possible=x.possible&any;
            if (new_forced!=x.forced || new_possible!=x.possible || lowest>x.lower) changed=true;
            x.forced=new_forced; x.possible=new_possible; x.lower=std::max(x.lower,lowest);
        }
        if (!changed) return true;
    }
}
} // namespace issue16_box_catalog

using RankBoxCatalog=issue16_box_catalog::RankBoxCatalog;

inline bool rank_boxes_catalog_possible(const std::vector<std::array<int,3>>& full_cols,
        const std::array<std::string,3>& partial,const RankBoxCatalog& catalog,
        std::size_t scan_limit=0) {
    using namespace issue16_boxes;
    if (full_cols.size()>16) throw std::invalid_argument("rank boxes support up to 16 labels");
    Positions pos{};
    std::array<Col,16> counts{};
    std::array<bool,16> placed{};
    std::vector<Letter> state(full_cols.size());
    int total=0;
    for (int a=0;a<int(full_cols.size());++a) {
        for (int n:full_cols[a]) if (n<0||n>4) throw std::invalid_argument("invalid multiplicity");
        state[a].col=full_cols[a]; total+=(state[a].lower=cost(full_cols[a]));
    }
    for (int r=0;r<3;++r) for (int j=0;j<int(partial[r].size());++j) {
        int a=partial[r][j]-'0';
        if (a<0 || a>=int(full_cols.size()) || counts[a][r]>=4)
            throw std::invalid_argument("invalid projection");
        placed[a]=true; pos[r][a][counts[a][r]++]=j;
    }
    for (int a=0;a<int(full_cols.size());++a)
        if (placed[a] && counts[a]!=full_cols[a]) throw std::invalid_argument("partial column");
    if (total>64 || !intervals(full_cols,partial,pos,placed,state)) return false;
    for (int a=0;a<int(full_cols.size());++a) if (state[a].lower) {
        boxes(state[a]);
        if (placed[a] && !narrow_images(state[a],64-total+state[a].lower)) return false;
    }
    return issue16_box_catalog::filter(state,placed,catalog,scan_limit);
}
