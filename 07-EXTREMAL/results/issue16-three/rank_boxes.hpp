#pragma once
// Necessary conditions for extending an actual projection to the entire profile.
// A false result depends on full_cols, even when only a few columns are placed.
#include <algorithm>
#include <array>
#include <cstdint>
#include <optional>
#include <stdexcept>
#include <string>
#include <vector>

namespace issue16_boxes {
using Mask=std::uint64_t;
using Col=std::array<int,3>;
constexpr Mask all=~Mask(0);
constexpr int pairs[3][2]={{0,1},{0,2},{1,2}};
inline int pop(Mask x) { return __builtin_popcountll(x); }
inline int first(Mask x) { return __builtin_ctzll(x); }
inline Mask bit(int i) { return Mask(1)<<i; }

inline int cost(Col c) {
    std::sort(c.begin(),c.end());
    if (!c[0]) return 0;
    return c[0]+c[1]+c[2]>8 ? c[0]*c[1] : c[1]+2*c[0]-2;
}

struct Matrix {
    int n=0,m=0;
    std::array<std::uint8_t,16> lo{},hi{};  // zero-based ranks
};
using Values=std::array<std::uint8_t,16>;
struct Letter {
    Col col{};
    Matrix mat[3];
    int lower=0,nbox=0;
    std::array<Mask,64> box{};
    Mask forced=0,possible=all;
    // An empty vector denotes no completed enumeration. Never use a truncated catalogue.
    bool exact=false;
    bool cut_boxes=false;
    std::vector<Mask> images;
};

inline unsigned interval_code(int lo,int hi) { return 4*lo+hi; }
struct Rectangles {
    std::array<Mask,4096> table{};
    Rectangles() {
        for (int a=0;a<4;++a) for (int b=a;b<4;++b)
        for (int c=0;c<4;++c) for (int d=c;d<4;++d)
        for (int e=0;e<4;++e) for (int f=e;f<4;++f) {
            auto& m=table[(interval_code(a,b)<<8)|(interval_code(c,d)<<4)|interval_code(e,f)];
            for (int x=a;x<=b;++x) for (int y=c;y<=d;++y) for (int z=e;z<=f;++z)
                m|=bit(16*x+4*y+z);
        }
    }
};

inline void matrix_list(const Matrix& k,int t,Values& v,std::vector<Values>& choices,int limit) {
    if (int(choices.size())>limit) return;
    if (t==k.n*k.m) { choices.push_back(v); return; }
    int i=t/k.m,j=t%k.m,lo=k.lo[t];
    if (i) lo=std::max(lo,int(v[t-k.m]));
    if (j) lo=std::max(lo,int(v[t-1]));
    if (i&&j) lo=std::max(lo,int(v[t-k.m-1])+1);
    for (int h=lo;h<=k.hi[t] && int(choices.size())<=limit;++h) {
        v[t]=std::uint8_t(h);
        matrix_list(k,t+1,v,choices,limit);
    }
}

inline bool narrow_images(Letter& x,int max_cells) {
    // Only enumerate small Cartesian products. The speculative probe limit
    // is fixed, and exceeding it leaves a sound interval relaxation.
    constexpr int product_limit=32;
    std::array<std::vector<Values>,3> cand;
    Values tmp{};
    int remaining=product_limit;
    for (int p=0;p<3;++p) {
        matrix_list(x.mat[p],0,tmp,cand[p],remaining);
        if (cand[p].empty()) return false;
        if (int(cand[p].size())>remaining) return true;
        remaining/=int(cand[p].size());
    }
    x.exact=true;
    for (const auto& a:cand[0]) for (const auto& b:cand[1]) for (const auto& c:cand[2]) {
        Mask m=0;
        for (int i=0;i<x.col[0];++i) for (int j=0;j<x.col[1];++j) for (int k=0;k<x.col[2];++k)
            m|=bit(16*a[i*x.col[1]+j]+4*b[i*x.col[2]+k]+c[j*x.col[2]+k]);
        if (pop(m)<=max_cells) x.images.push_back(m);
    }
    std::sort(x.images.begin(),x.images.end());
    x.images.erase(std::unique(x.images.begin(),x.images.end()),x.images.end());
    return !x.images.empty();
}

// Store the stronger local distinctness graph once per frequency type. If two
// occurrence triples have two coordinates increasing in the same direction,
// their rank triples differ by strict diagonal monotonicity in that pair.
inline const std::array<Mask,64>& distinct(Col col) {
    static const auto tables=[] {
        std::array<std::array<Mask,64>,125> out{};
        for (int f=1;f<=4;++f) for (int g=1;g<=4;++g) for (int h=1;h<=4;++h) {
            auto& a=out[25*f+5*g+h];
            int n=f*g*h;
            for (int i=0;i<n;++i) for (int j=0;j<n;++j) {
                int inc=(i/(g*h)<j/(g*h))+(i/h%g<j/h%g)+(i%h<j%h);
                int dec=(i/(g*h)>j/(g*h))+(i/h%g>j/h%g)+(i%h>j%h);
                if (inc>=2 || dec>=2) a[i]|=bit(j);
            }
        }
        return out;
    }();
    return tables[25*col[0]+5*col[1]+col[2]];
}

using Positions=std::array<std::array<std::array<int,4>,16>,3>;

// A bit names a gap in an old word (including both end gaps). A dense
// unplaced letter implies every old row has at most 63 entries: there are
// at most 16 labels and each has at most four copies in a full row.
struct CutGraph {
    using Domains=std::array<Mask,3>;
    Mask edge[3][4][64]{};
    Mask range[3][16][64]{};
    Domains full{};
    std::vector<std::pair<Domains,Mask>> cache;

    static Mask through(int k) { return k==63 ? all : bit(k+1)-1; }
    void configure(const std::array<std::string,3>& w) {
        for (int r=0;r<3;++r) {
            int n=int(w[r].size());
            if (n>=64) throw std::logic_error("missing dense letter in a full old row");
            full[r]=through(n);
        }
    }
    void layers(int p,int n,int m,const std::uint8_t (&pre)[65][65],
                const std::uint8_t (&suf)[65][65]) {
        for (int i=0;i<=n;++i) for (int j=0;j<=m;++j)
            for (int r=pre[i][j];r<=3-int(suf[i][j]);++r) edge[p][r][i]|=bit(j);
        for (int lo=0;lo<4;++lo) for (int i=0;i<=n;++i) {
            Mask m0=0;
            for (int hi=lo;hi<4;++hi) {
                m0|=edge[p][hi][i];
                range[p][interval_code(lo,hi)][i]=m0;
            }
        }
    }
    // For a fixed AB rank and cuts a,b, AC and BC must support the same c.
    Mask cells(const Domains& d) {
        for (const auto& item:cache) if (item.first==d) return item.second;
        Mask out=0;
        for (int x=0;x<4;++x) {
            unsigned plane=0;
            for (Mask aa=d[0];aa && plane!=65535;aa&=aa-1) {
                int a=first(aa);
                Mask ac[4];
                for (int y=0;y<4;++y) ac[y]=edge[1][y][a]&d[2];
                for (Mask bb=edge[0][x][a]&d[1];bb && plane!=65535;bb&=bb-1) {
                    int b=first(bb);
                    for (int y=0;y<4;++y) if (ac[y] && ((plane>>(4*y))&15)!=15)
                        for (int z=0;z<4;++z) if (ac[y]&edge[2][z][b]) plane|=1u<<(4*y+z);
                }
            }
            out|=Mask(plane)<<(16*x);
        }
        cache.emplace_back(d,out);
        return out;
    }
    bool constrain(Letter& letter) {
        Mask d[3][4]{};
        for (int r=0;r<3;++r) for (int i=0;i<letter.col[r];++i) d[r][i]=full[r];
        bool change;
        do {
            change=false;
            for (int r=0;r<3;++r) for (int i=1;i<letter.col[r];++i) {
                Mask& earlier=d[r][i-1]; Mask& later=d[r][i];
                Mask e=earlier&through(63-__builtin_clzll(later));
                Mask l=later&(~Mask(0)<<first(earlier));
                if (!e || !l) return false;
                if (e!=earlier || l!=later) change=true;
                earlier=e;later=l;
            }
            for (int p=0;p<3;++p) {
                int u=pairs[p][0],v=pairs[p][1];
                const auto& m=letter.mat[p];
                for (int i=0;i<m.n;++i) for (int j=0;j<m.m;++j) {
                    int t=i*m.m+j;
                    const Mask* neighborhood=range[p][interval_code(m.lo[t],m.hi[t])];
                    Mask& left=d[u][i]; Mask& right=d[v][j];
                    Mask supported_left=0,supported_right=0;
                    for (Mask z=left;z;z&=z-1) {
                        int cut=first(z);
                        Mask support=right&neighborhood[cut];
                        if (support) { supported_left|=bit(cut); supported_right|=support; }
                    }
                    if (!supported_left) return false;
                    if (left!=supported_left || right!=supported_right) change=true;
                    left=supported_left;right=supported_right;
                }
            }
        } while (change);
        Mask possible=0;
        int t=0;
        for (int i=0;i<letter.col[0];++i)
            for (int j=0;j<letter.col[1];++j) for (int k=0;k<letter.col[2];++k,++t) {
                Mask b=letter.box[t]&cells({d[0][i],d[1][j],d[2][k]});
                if (!b) return false;
                if (b!=letter.box[t]) letter.cut_boxes=true;
                letter.box[t]=b; possible|=b;
            }
        letter.possible&=possible;
        return true;
    }
};

inline bool intervals(const std::vector<Col>& cols,const std::array<std::string,3>& w,
                      const Positions& pos,const std::array<bool,16>& placed,
                      std::vector<Letter>& state,CutGraph* cuts=nullptr) {
    for (int p=0;p<3;++p) {
        int u=pairs[p][0],v=pairs[p][1],n=int(w[u].size()),m=int(w[v].size());
        std::uint8_t pre[65][65]{},suf[65][65]{};
        for (int i=0;i<n;++i) for (int j=0;j<m;++j)
            pre[i+1][j+1]=w[u][i]==w[v][j]?pre[i][j]+1:std::max(pre[i][j+1],pre[i+1][j]);
        if (pre[n][m]>4) return false;
        for (int i=n-1;i>=0;--i) for (int j=m-1;j>=0;--j)
            suf[i][j]=w[u][i]==w[v][j]?suf[i+1][j+1]+1:std::max(suf[i+1][j],suf[i][j+1]);
        if (cuts) cuts->layers(p,n,m,pre,suf);
        for (int a=0;a<int(cols.size());++a) {
            auto& mat=state[a].mat[p];
            mat.n=cols[a][u]; mat.m=cols[a][v];
            for (int i=0;i<mat.n;++i) for (int j=0;j<mat.m;++j) {
                int lo=std::min(i,j),hi=3-std::min(mat.n-i-1,mat.m-j-1);
                if (placed[a]) {
                    int x=pos[u][a][i],y=pos[v][a][j];
                    lo=pre[x][y]; hi=3-suf[x+1][y+1];
                }
                if (lo>hi) return false;
                int t=i*mat.m+j;
                mat.lo[t]=lo; mat.hi[t]=hi;
            }
        }
    }
    return true;
}

inline void boxes(Letter& x) {
    static const Rectangles rect;
    for (int i=0;i<x.col[0];++i) for (int j=0;j<x.col[1];++j) for (int k=0;k<x.col[2];++k) {
        int t[3]={i*x.col[1]+j,i*x.col[2]+k,j*x.col[2]+k};
        unsigned code=0;
        for (int p=0;p<3;++p)
            code=(code<<4)|interval_code(x.mat[p].lo[t[p]],x.mat[p].hi[t[p]]);
        x.box[x.nbox++]=rect.table[code];
    }
}

// Global Hall test on mandatory slots, implemented by augmenting paths. A
// chosen clique contributes distinct constrained slots; residual lower-bound
// slots may use any remaining possible cell of their own letter.
inline bool augment(int i,const std::vector<Mask>& slots,std::array<int,64>& owner,
                    Mask& occupied,Mask& seen) {
    Mask todo=slots[i]&~seen,free=todo&~occupied;
    if (free) {
        int z=first(free);
        occupied|=bit(z); owner[z]=i;
        return true;
    }
    while (todo) {
        int z=first(todo); seen|=bit(z);
        if (augment(owner[z],slots,owner,occupied,seen)) {owner[z]=i; return true;}
        todo&=~seen;
    }
    return false;
}

inline bool propagate(std::vector<Letter>& state) {
    for (;;) {
        Mask forced=0;
        int total=0;
        for (const auto& x:state) {
            if (forced&x.forced) return false;
            forced|=x.forced; total+=x.lower;
        }
        if (total>64) return false;
        bool changed=false;
        std::vector<Mask> slots;
        slots.reserve(64);
        for (auto& x:state) if (x.nbox) {
            Mask own=x.forced;
            Mask allow=x.possible & ~(forced&~own);
            int lower=x.lower,upper=64-(total-lower);
            if (x.exact) {
                Mask both=all,either=0;
                int best=65;
                for (Mask m:x.images) if (!(m&~allow) && !(own&~m) && pop(m)<=upper) {
                    both&=m; either|=m; best=std::min(best,pop(m));
                }
                if (best==65) return false;
                allow&=either; own|=both; lower=std::max(lower,best);
            }
            Mask possible=0;
            std::array<Mask,64> current{};
            for (int i=0;i<x.nbox;++i) {
                current[i]=x.box[i]&allow;
                if (!current[i]) return false;
                possible|=current[i];
                if (!(current[i]&(current[i]-1))) own|=current[i];
            }
            if (own&~possible) return false;
            std::array<int,64> todo{};
            int n=0;
            for (int i=0;i<x.nbox;++i) if (!(current[i]&own)) todo[n++]=i;
            std::sort(todo.begin(),todo.begin()+n,[&](int i,int j) {
                int a=pop(current[i]),b=pop(current[j]);
                return a==b ? i<j : a<b;
            });
            const auto& diff=distinct(x.col);
            Mask seen_ids=0;
            int chosen=0;
            std::array<Mask,64> clique{};
            for (int k=0;k<n;++k) {
                int i=todo[k];
                Mask same=seen_ids&~diff[i];
                while (same && !(current[i]&current[first(same)])) same&=same-1;
                if (!same) { seen_ids|=bit(i); clique[chosen++]=current[i]; }
            }
            int forced_count=pop(own);
            lower=std::max(lower,forced_count+chosen);
            if (lower>upper || pop(possible)<lower) return false;
            if (pop(possible)==lower) own=possible;
            if (own!=x.forced || lower!=x.lower || x.possible!=possible) changed=true;
            x.forced=own; x.lower=lower; x.possible=possible;
            if (!changed) {
                for (int k=0;k<chosen;++k) slots.push_back(clique[k]);
                for (int k=forced_count+chosen;k<lower;++k) slots.push_back(possible&~own);
            }
        }
        if (changed) continue;
        if (slots.size()+pop(forced)>64) return false;
        std::sort(slots.begin(),slots.end(),[](Mask a,Mask b) {return pop(a)<pop(b);});
        std::array<int,64> owner{};
        Mask occupied=0;
        for (int i=0;i<int(slots.size());++i) {
            Mask seen=0;
            if (!augment(i,slots,owner,occupied,seen)) return false;
        }
        return true;
    }
}
inline bool build_state(const std::vector<Col>& full_cols,const std::array<std::string,3>& partial,
                        std::vector<Letter>& state,std::array<bool,16>& placed,bool use_cuts=true) {
    if (full_cols.size()>16) throw std::invalid_argument("rank boxes support up to 16 labels");
    Positions pos{};
    std::array<Col,16> counts{};
    int total=0;
    for (int a=0;a<int(full_cols.size());++a) {
        for (int n:full_cols[a]) if (n<0 || n>4) throw std::invalid_argument("invalid multiplicity");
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
    int missing_cost=0;
    for (int a=0;a<int(full_cols.size());++a) if (!placed[a]) missing_cost+=state[a].lower;
    std::optional<CutGraph> cuts;
    bool nonempty=!partial[0].empty()||!partial[1].empty()||!partial[2].empty();
    if (use_cuts && missing_cost && nonempty) {
        cuts.emplace();
        cuts->configure(partial);
    }
    if (total>64 || !intervals(full_cols,partial,pos,placed,state,cuts?&*cuts:nullptr)) return false;
    if (cuts && pop(cuts->cells(cuts->full))<missing_cost) return false;
    for (int a=0;a<int(full_cols.size());++a) if (state[a].lower) {
        boxes(state[a]);
        if (placed[a] && !narrow_images(state[a],64-total+state[a].lower)) return false;
        if (!placed[a] && cuts && !cuts->constrain(state[a])) return false;
    }
    return true;
}
} // namespace issue16_boxes

inline bool rank_boxes_possible(const std::vector<std::array<int,3>>& full_cols,
                                const std::array<std::string,3>& partial) {
    using namespace issue16_boxes;
    std::vector<Letter> state(full_cols.size());
    std::array<bool,16> placed{};
    if (!build_state(full_cols,partial,state,placed)) return false;
    return propagate(state);
}
