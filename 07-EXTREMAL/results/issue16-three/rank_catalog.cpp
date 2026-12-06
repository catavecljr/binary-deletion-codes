// Enumerate actual 64-bit rank images up to a certified cardinality cap.
// External axis order is AB, AC, BC for the supplied nonincreasing frequencies.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Mat=array<uint8_t,16>;
using Set=uint16_t;

void fill(vector<Mat>& out,Mat& x,int n,int m,int t) {
    if (t==n*m) { out.push_back(x); return; }
    int i=t/m,j=t%m,lo=0,hi=3-min(n-1-i,m-1-j);
    if (i) lo=max(lo,int(x[t-m]));
    if (j) lo=max(lo,int(x[t-1]));
    if (i&&j) lo=max(lo,1+x[t-m-1]);
    for (int v=lo;v<=hi;++v) { x[t]=uint8_t(v); fill(out,x,n,m,t+1); }
}
vector<Mat> matrices(int n,int m) {
    vector<Mat> out;
    Mat x{};
    fill(out,x,n,m,0);
    return out;
}

struct Layers {
    vector<Set> sets;
    vector<array<int,4>> ids;
    Layers(const vector<Mat>& cs,int n) {
        map<Set,int> index;
        for (const auto& c:cs) {
            array<Set,4> masks{};
            array<int,4> row{};
            for (int t=0;t<n;++t) masks[c[t]]|=Set(1u<<t);
            for (int z=0;z<4;++z) {
                auto [it,newset]=index.emplace(masks[z],int(index.size()));
                if (newset) sets.push_back(masks[z]);
                row[z]=it->second;
            }
            ids.push_back(row);
        }
    }
};

vector<uint8_t> heights(int g,int h) {
    // Remove first row-major point p. Any chain using p must start with p.
    vector<uint8_t> best(1u<<(g*h));
    array<Set,16> southeast{};
    for (int p=0;p<g*h;++p) for (int q=0;q<g*h;++q)
        if (q/h>p/h && q%h>p%h) southeast[p]|=Set(1u<<q);
    for (unsigned s=1;s<best.size();++s) {
        int p=__builtin_ctz(s);
        best[s]=max(int(best[s&(s-1)]),1+best[s&southeast[p]]);
    }
    return best;
}

string transposed(const Mat& m,int n,int k) {
    string s;
    for (int j=0;j<k;++j) for (int i=0;i<n;++i) s+=char('1'+m[i*k+j]);
    return s;
}

#ifndef ISSUE16_CATALOG_HELPERS_ONLY
int main(int argc,char** argv) {
  try {
    if (argc!=4 && argc!=6) throw invalid_argument("rank_catalog TYPE EXTRA OUT.tsv [PART PARTS]");
    string type=argv[1], path=argv[3];
    if (type.size()!=3 || type.find_first_not_of("1234")!=string::npos ||
        type[0]<type[1] || type[1]<type[2]) throw invalid_argument("type must be nonincreasing");
    int extra=stoi(argv[2]),part=argc==6?stoi(argv[4]):0,parts=argc==6?stoi(argv[5]):1;
    if (extra<0 || extra>4 || part<0 || parts<1 || part>=parts) throw invalid_argument("bad cap/part");
    // Internally reverse the input rows. Reverse all three axes and transpose
    // each matrix back for the file format. No matrix orbits are discarded.
    int f=type[2]-'0',g=type[1]-'0',h=type[0]-'0';
    int lower=f+g+h>8 ? f*g : g+2*f-2;
    int cap=lower+extra;
    auto aa=matrices(f,g),bb=matrices(f,h),cc=matrices(g,h);
    auto height=heights(g,h);
    Layers layers(cc,g*h);
    vector<uint8_t> sizes(layers.sets.size());
    vector<uint64_t> expanded(layers.sets.size());
    // A local pair (x,y), layer z, occupies the external cell (z,y,x).
    // spread translates a set of (x,y) values to the lower sixteen bits.
    vector<Set> spread(65536);
    for (int s=1;s<65536;++s) {
        int p=__builtin_ctz(unsigned(s));
        spread[s]=spread[s&(s-1)] | Set(1u<<(4*(p%4)+p/4));
    }
    unordered_map<uint64_t,array<uint16_t,3>> catalog;
    array<uint64_t,65> triple_sizes{};
    uint64_t pair_count=0, pruned=0, third_tested=0;
    for (size_t ai=part;ai<aa.size();ai+=parts) for (size_t bi=0;bi<bb.size();++bi) {
        ++pair_count;
        array<Set,16> locations{},pairs{};
        for (int i=0;i<f;++i) for (int j=0;j<g;++j) for (int k=0;k<h;++k) {
            int q=4*aa[ai][i*g+j]+bb[bi][i*h+k], t=j*h+k;
            locations[q]|=Set(1u<<t);
            pairs[t]|=Set(1u<<q);
        }
        int lb=0;
        for (Set s:locations) lb+=height[s];
        if (lb>cap) { ++pruned; continue; }
        array<Set,256> lo{},hi{};
        for (int s=1;s<(1<<min(8,g*h));++s) lo[s]=lo[s&(s-1)]|pairs[__builtin_ctz(unsigned(s))];
        for (int s=1;s<(1<<max(0,g*h-8));++s) hi[s]=hi[s&(s-1)]|pairs[8+__builtin_ctz(unsigned(s))];
        for (size_t i=0;i<layers.sets.size();++i) {
            Set s=layers.sets[i],bits=lo[s&255]|hi[s>>8];
            sizes[i]=__builtin_popcount(unsigned(bits));
            expanded[i]=spread[bits];
        }
        third_tested+=cc.size();
        for (size_t ci=0;ci<cc.size();++ci) {
            const auto& z=layers.ids[ci];
            int size=sizes[z[0]]+sizes[z[1]]+sizes[z[2]]+sizes[z[3]];
            if (size>cap) continue;
            ++triple_sizes[size];
            uint64_t mask=expanded[z[0]]|(expanded[z[1]]<<16)|(expanded[z[2]]<<32)|(expanded[z[3]]<<48);
            catalog.try_emplace(mask,array<uint16_t,3>{uint16_t(ai),uint16_t(bi),uint16_t(ci)});
        }
    }
    if (third_tested!=(pair_count-pruned)*cc.size()) throw logic_error("coverage mismatch");
    vector<uint64_t> order;
    for (const auto& item:catalog) order.push_back(item.first);
    sort(order.begin(),order.end());
    ofstream dst(path);
    if (!dst) throw runtime_error("cannot write catalog");
    array<uint64_t,65> mask_sizes{};
    for (uint64_t mask:order) {
        auto idx=catalog.at(mask);
        auto a=transposed(cc[idx[2]],g,h), b=transposed(bb[idx[1]],f,h), c=transposed(aa[idx[0]],f,g);
        uint64_t direct=0;
        for (int i=0;i<h;++i) for (int j=0;j<g;++j) for (int k=0;k<f;++k)
            direct|=uint64_t(1)<<(16*(a[i*g+j]-'1')+4*(b[i*f+k]-'1')+c[j*f+k]-'1');
        if (direct!=mask) throw logic_error("mask/witness mismatch");
        ++mask_sizes[__builtin_popcountll(mask)];
        dst<<hex<<setw(16)<<setfill('0')<<mask<<' '<<a<<' '<<b<<' '<<c<<'\n';
    }
    dst.close();
    if (!dst) throw runtime_error("catalog write failed");
    auto summary=[&](ostream& o) {
        o<<"{\"type\":\""<<type<<"\",\"extra\":"<<extra<<",\"lower\":"<<lower
         <<",\"cap\":"<<cap<<",\"part\":"<<part<<",\"parts\":"<<parts
         <<",\"matrix_counts\":["<<aa.size()<<','<<bb.size()<<','<<cc.size()<<']'
         <<",\"pairs\":"<<pair_count<<",\"pruned\":"<<pruned<<",\"third_tested\":"<<third_tested
         <<",\"masks\":"<<catalog.size()<<",\"by_size\":[";
        for (int i=0;i<=cap;++i) {
            if (i) o<<',';
            o<<'['<<triple_sizes[i]<<','<<mask_sizes[i]<<']';
        }
        o<<"]}\n";
    };
    ofstream meta(path+".json");
    summary(meta);
    meta.close();
    if (!meta) throw runtime_error("cannot write metadata");
    summary(cout);
  } catch (const exception& e) { cerr<<e.what()<<'\n'; return 2; }
  return 0;
}
#endif
