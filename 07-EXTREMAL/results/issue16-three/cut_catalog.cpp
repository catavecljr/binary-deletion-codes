// Compile with -I path/to/q9-search/catalog. Reuse the audited enumeration
// primitives, but examine every tight matrix triple before deduplicating masks.
#define ISSUE16_CATALOG_HELPERS_ONLY
#include "rank_catalog.cpp"

using Cuts=array<array<uint64_t,5>,5>;

Cuts cut_slabs(const Mat& a,int n,int m,int axis) {
    Cuts out{};
    for(int i=0;i<=n;++i) for(int j=0;j<=m;++j) {
        int lo=i && j ? a[(i-1)*m+j-1]+1 : 0;
        int hi=i<n && j<m ? a[i*m+j]-1 : 3;
        for(int p=0;p<64;++p) {
            int rank=(p>>(2*axis))&3;
            if(lo<=rank && rank<=hi) out[i][j]|=uint64_t(1)<<p;
        }
    }
    return out;
}

uint64_t holes(uint64_t mask,const Cuts& a,const Cuts& b,const Cuts& c,int f,int g,int h) {
    for(int i=0;i<=f;++i) for(int j=0;j<=g;++j) if(a[i][j]) {
        for(int k=0;k<=h;++k) mask |= a[i][j] & b[i][k] & c[j][k];
        if(mask==~uint64_t(0)) return 0;
    }
    return ~mask;
}

int main(int argc,char** argv) {
    try {
        bool emit_all=argc>1 && string(argv[argc-1])=="--all";
        if(emit_all) --argc;
        if(argc!=4 && argc!=6) throw invalid_argument("cut_catalog TYPE SLACK out.tsv [part parts] [--all]");
        string type=argv[1];
        if(type.size()!=3 || type.find_first_not_of("1234")!=string::npos ||
            type[0]<type[1] || type[1]<type[2]) throw invalid_argument("expected sorted positive type");
        int f=type[2]-'0',g=type[1]-'0',h=type[0]-'0',slack=stoi(argv[2]);
        int part=argc==6?stoi(argv[4]):0,parts=argc==6?stoi(argv[5]):1;
        if(slack<0 || slack>4 || parts<1 || part<0 || part>=parts) throw invalid_argument("invalid cap/shard");
        int lower=f+g+h>8?f*g:g+2*f-2,cap=lower+slack;
        auto aa=matrices(f,g),bb=matrices(f,h),cs=matrices(g,h);
        Layers layers(cs,g*h);
        auto height=heights(g,h);
        vector<Cuts> aslab,bslab,cslab;
        for(const auto& a:aa) aslab.push_back(cut_slabs(a,f,g,0));
        for(const auto& b:bb) bslab.push_back(cut_slabs(b,f,h,1));
        for(const auto& c:cs) cslab.push_back(cut_slabs(c,g,h,2));
        vector<int> size(layers.sets.size());
        vector<Set> portion(layers.sets.size());
        map<uint64_t,array<int,3>> kept;
        using Variant=pair<uint64_t,array<int,3>>;
        map<uint64_t,vector<Variant>> minimal_holes;
        array<uint64_t,65> raw{},passes{},distinct{};
        uint64_t pairs=0,pruned=0;
        ofstream allfile;
        if(emit_all) {
            allfile.open(string(argv[3])+".all");
            if(!allfile) throw runtime_error("cannot open complete triple stream");
        }
        for(int ai=part;ai<int(aa.size());ai+=parts) for(int bi=0;bi<int(bb.size());++bi) {
            ++pairs;
            array<Set,16> positions{},bits{};
            for(int i=0;i<f;++i) for(int j=0;j<g;++j) for(int k=0;k<h;++k) {
                int w=4*bb[bi][h*i+k]+aa[ai][g*i+j], t=h*j+k;
                positions[w] |= Set(1u<<t);
                bits[t] |= Set(1u<<w);
            }
            int lb=0;
            for(auto s:positions) lb+=height[s];
            if(lb>cap) { ++pruned; continue; }
            array<Set,256> lo{},hi{};
            for(unsigned s=1;s<256;++s) {
                int bit=__builtin_ctz(s);
                lo[s]=lo[s&(s-1)]|bits[bit];
                hi[s]=hi[s&(s-1)]|bits[8+bit];
            }
            for(size_t t=0;t<layers.sets.size();++t) {
                auto s=layers.sets[t];
                portion[t]=lo[s&255]|hi[s>>8];
                size[t]=__builtin_popcount(unsigned(portion[t]));
            }
            for(int ci=0;ci<int(cs.size());++ci) {
                const auto& z=layers.ids[ci];
                int used=size[z[0]]+size[z[1]]+size[z[2]]+size[z[3]];
                if(used>cap) continue;
                ++raw[used];
                uint64_t mask=0;
                for(int k=0;k<4;++k) mask|=uint64_t(portion[z[k]])<<(16*k);
                auto blocked=holes(mask,aslab[ai],bslab[bi],cslab[ci],f,g,h);
                if(__builtin_popcountll(blocked)>cap-used) continue;
                ++passes[used];
                if(emit_all) {
                    allfile<<hex<<setw(16)<<setfill('0')<<mask<<' '<<setw(16)<<blocked<<' '
                           <<transposed(cs[ci],g,h)<<' '<<transposed(bb[bi],f,h)<<' '
                           <<transposed(aa[ai],f,g)<<'\n';
                }
                kept.try_emplace(mask,array<int,3>{ai,bi,ci});
                auto& all=minimal_holes[mask];
                if(none_of(all.begin(),all.end(),[&](const Variant& v){return (v.first&blocked)==v.first;})) {
                    all.erase(remove_if(all.begin(),all.end(),[&](const Variant& v){
                        return (v.first&blocked)==blocked;
                    }),all.end());
                    all.push_back({blocked,{ai,bi,ci}});
                }
            }
        }
        if(parts==1 && ((type=="442" && raw[8]!=103056) || (type=="443" && raw[12]!=70952)))
            throw runtime_error("tight total mismatch");
        if(emit_all) {
            allfile.close();
            if(!allfile) throw runtime_error("cannot write complete triple stream");
        }
        ofstream out(argv[3]),holefile(string(argv[3])+".holes");
        for(const auto& kv:kept) {
            auto ix=kv.second;
            out<<hex<<setw(16)<<setfill('0')<<kv.first<<' '
               <<transposed(cs[ix[2]],g,h)<<' '<<transposed(bb[ix[1]],f,h)<<' '
               <<transposed(aa[ix[0]],f,g)<<'\n';
            ++distinct[__builtin_popcountll(kv.first)];
            for(const auto& v:minimal_holes.at(kv.first)) {
                auto j=v.second;
                holefile<<hex<<setw(16)<<setfill('0')<<kv.first<<' '<<setw(16)<<v.first<<' '
                        <<transposed(cs[j[2]],g,h)<<' '<<transposed(bb[j[1]],f,h)<<' '
                        <<transposed(aa[j[0]],f,g)<<'\n';
            }
        }
        out.close();
        holefile.close();
        if(!out || !holefile) throw runtime_error("cannot write cut catalogue");
        auto receipt=[&](ostream& o) {
            o<<"{\"rule\":\"cut-holes\",\"all_triples\":"<<(emit_all?"true":"false")<<",\"type\":\""<<type<<"\",\"extra\":"<<slack
             <<",\"cap\":"<<cap<<",\"lower\":"<<lower<<",\"part\":"<<part<<",\"parts\":"<<parts
             <<",\"pairs\":"<<pairs<<",\"pruned\":"<<pruned<<",\"third_tested\":"<<(pairs-pruned)*cs.size()
             <<",\"matrix_counts\":["<<aa.size()<<','<<bb.size()<<','<<cs.size()<<"],\"masks\":"<<kept.size()
             <<",\"raw_counts\":[";
            for(int k=0;k<=cap;++k) o<<(k?",":"")<<raw[k];
            o<<"],\"by_size\":[";
            for(int k=0;k<=cap;++k) o<<(k?",":"")<<'['<<passes[k]<<','<<distinct[k]<<']';
            o<<"]}\n";
        };
        ofstream meta(string(argv[3])+".json");
        receipt(meta);
        meta.close();
        if(!meta) throw runtime_error("cannot write receipt");
        receipt(cout);
        return 0;
    } catch(const exception& e) { cerr<<e.what()<<'\n'; return 2; }
}
