// Exhaust all ternary face histograms, then join a fourth row by its three faces.
// Compile with g++ -std=c++17 -O2. This is a necessary-condition enumerator.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>

using namespace std;
using Triple = array<int,3>;
using Quartet = array<int,4>;
const vector<int> triple_bounds={0,4,7,11,14,16,20,22,26,29,31};
const vector<int> four_bounds={0,4,6,10,12,15,18,22,25,28,31,33,36,38,41,43,46,48,50,52};
int tri_bound(int a){return a<int(triple_bounds.size())?triple_bounds[a]:(8*a+16)/3;}
int four_bound(int size){
    if(size<int(four_bounds.size()))return four_bounds.at(size);
    if(size==20)return 54;
    return min({(70*size+360)/32,(50*size+328)/24,(32*size+256)/16});
}

struct Obstruction {
    vector<Triple> columns;
    vector<array<unsigned,125>> domains;
};

struct Search {
    int q,n,seconds;
    int lower2, lower1;
    chrono::steady_clock::time_point start=chrono::steady_clock::now();
    vector<Quartet> rows;
    vector<Obstruction> cores;
    vector<vector<int>> good;
    unordered_set<string> faces;
    set<vector<int>> result;
    array<int,125> ranks{};
    array<vector<uint32_t>,25> bin_domains;
    unordered_map<int,bool> binary_cache;
    uint64_t nodes=0, canonical_triples=0, cheap=0, extensions=0,joined=0;

    Search(int letters,int length,int budget):q(letters),n(length),seconds(budget),
        lower2(n-tri_bound(q-1)),lower1(n-four_bound(q-1)),rows(q){
        for(int a=0;a<=4;++a)for(int b=0;b<=4;++b)for(int c=0;c<=4;++c){
            Triple t={a,b,c};sort(t.begin(),t.end());
            int x=t[0],y=t[1],z=t[2];
            ranks[25*a+5*b+c]=!x?0:x+y+z>8?x*y:max(y+2*x-2,(x*y*z+3)/4);
        }
        for(int a=0;a<=4;++a)for(int b=0;b<=4;++b){
            vector<int> bits(a,0);bits.insert(bits.end(),b,1);set<uint32_t> masks;
            do{
                uint32_t mask=0;
                for(unsigned sub=0;sub<(1u<<bits.size());++sub){
                    if(__builtin_popcount(sub)!=5)continue;
                    int x=0;
                    for(unsigned i=0;i<bits.size();++i)if(sub>>i&1u)x=2*x+bits[i];
                    mask|=uint32_t(1)<<x;
                }
                masks.insert(mask);
            }while(next_permutation(bits.begin(),bits.end()));
            vector<uint32_t> v(masks.begin(),masks.end());
            sort(v.begin(),v.end(),[](auto x,auto y){return __builtin_popcount(x)<__builtin_popcount(y);});
            for(uint32_t m:v){
                auto &kept=bin_domains[5*a+b];
                if(none_of(kept.begin(),kept.end(),[m](uint32_t e){return (m&e)==e;}))kept.push_back(m);
            }
        }
    }

    void read(const string &path){
        ifstream f(path);if(!f)throw runtime_error("missing cores");
        string line;
        while(getline(f,line)){
            istringstream in(line);string c;Obstruction k;
            while(in>>c){if(c.size()!=3)throw runtime_error("expected three digits");
                k.columns.push_back({c[0]-'0',c[1]-'0',c[2]-'0'});}
            if(k.columns.empty() || int(k.columns.size())>q)continue;
            Triple p={0,1,2};
            do{
                array<unsigned,125> masks{};
                for(int a=0;a<=4;++a)for(int b=0;b<=4;++b)for(int c=0;c<=4;++c){
                    Triple t={a,b,c};
                    for(size_t j=0;j<k.columns.size();++j){
                        bool ok=true;
                        for(int i=0;i<3;++i)if(k.columns[j][i]>t[p[i]])ok=false;
                        if(ok)masks[25*a+5*b+c]|=1u<<j;
                    }
                }
                if(find(k.domains.begin(),k.domains.end(),masks)==k.domains.end())k.domains.push_back(masks);
            }while(next_permutation(p.begin(),p.end()));
            cores.push_back(move(k));
        }
    }

    void check_time(){
        if((++nodes&65535u)==0 && seconds &&
          chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-start).count()>=seconds)
            throw runtime_error("local time budget: incomplete");
    }

    static bool assign_binary(const vector<const vector<uint32_t>*> &d,size_t i,uint32_t used){
        if(i==d.size())return true;
        for(uint32_t m:*d[i])if(!(m&used) && assign_binary(d,i+1,used|m))return true;
        return false;
    }
    bool compatible(const Quartet&a,const Quartet&b){
        Quartet indices;for(int r=0;r<4;++r)indices[r]=5*a[r]+b[r];
        sort(indices.begin(),indices.end());int key=0;for(int v:indices)key=25*key+v;
        auto saved=binary_cache.find(key);if(saved!=binary_cache.end())return saved->second;
        vector<const vector<uint32_t>*> d;for(int i:indices)d.push_back(&bin_domains[i]);
        sort(d.begin(),d.end(),[](auto x,auto y){return x->size()<y->size();});
        bool ans=assign_binary(d,0,0);binary_cache.emplace(key,ans);return ans;
    }

    static bool match(const vector<unsigned>& adj,unsigned remaining,unsigned used){
        if(!remaining)return true;
        int min_count=100,which=-1;
        for(unsigned b=remaining;b;b&=(b-1)){
            int i=__builtin_ctz(b);int d=__builtin_popcount(adj[i]&~used);
            if(d<min_count){min_count=d;which=i;}
        }
        if(min_count==0)return false;
        for(unsigned b=adj[which]&~used;b;b&=(b-1)){
            unsigned v=b&-b;
            if(match(adj,remaining^(1u<<which),used|v))return true;
        }
        return false;
    }

    bool contains_core(const vector<int>& cols)const{
        for(const Obstruction& k:cores){
            unsigned all=(1u<<k.columns.size())-1;
            for(const auto& masks:k.domains){
                unsigned possible=0;int nonempty=0;
                for(int c:cols){possible|=masks[c];nonempty+=masks[c]!=0;}
                if(possible!=all || nonempty<int(k.columns.size()))continue;
                vector<unsigned> adj(k.columns.size());
                for(size_t j=0;j<cols.size();++j)for(unsigned b=masks[cols[j]];b;b&=(b-1))
                    adj[__builtin_ctz(b)]|=1u<<j;
                if(match(adj,all,0))return true;
            }
        }
        return false;
    }

    vector<int> face(const Triple& p)const{
        vector<int> v;for(const Quartet&r:rows)v.push_back(25*r[p[0]]+5*r[p[1]]+r[p[2]]);
        sort(v.begin(),v.end());return v;
    }
    static string key(const vector<int>& v){return string(v.begin(),v.end());}

    bool small_subsets(int width,bool explain=false)const{
        // The second-shortest of the four restricted rows must be bounded by
        // N3 and the shortest by N4. For three rows only N3 enters.
        Quartet sum{};int size=0;unsigned previous=0;
        for(unsigned j=1;j<(1u<<q);++j){
            unsigned g=j^(j>>1), changed=g^previous;previous=g;
            int index=__builtin_ctz(changed),sign=(g&changed)?1:-1;size+=sign;
            for(int r=0;r<width;++r)sum[r]+=sign*rows[index][r];
            if(size==q || size<2)continue;
            int tri=tri_bound(size),above=0;int least=1000;
            for(int r=0;r<width;++r){above+=sum[r]>tri;least=min(least,sum[r]);}
            if(above>=3 || (width==4 && least>four_bound(size))){
                if(explain){cerr<<"reject subset="<<g<<" letters="<<size<<" rows=";
                    for(int r=0;r<width;++r)cerr<<(r?",":"")<<sum[r];
                    cerr<<'\n';}
                return false;
            }
            if(size==9){
                for(int i=0;i<width;++i)for(int k=i+1;k<width;++k)for(int h=k+1;h<width;++h){
                    if(min({sum[i],sum[k],sum[h]})<29)continue;
                    if(max({sum[i],sum[k],sum[h]})>29)return false;
                    for(unsigned subset=g;subset;subset&=subset-1){
                        const Quartet& c=rows[__builtin_ctz(subset)];
                        Triple a={c[i],c[k],c[h]};sort(a.begin(),a.end());
                        if(a[1]!=4 || a[2]!=4 || (a[0]!=1 && a[0]!=2))return false;
                    }
                }
            }
        }
        return true;
    }

    void record_face(){
        vector<int> col=face({0,1,2});
        Triple p={0,1,2};
        do{if(face(p)<col)return;}while(next_permutation(p.begin(),p.end()));
        ++canonical_triples;
        int cost=0,hi=0;array<int,4> layer{};
        for(const Quartet&r:rows){
            int c=25*r[0]+5*r[1]+r[2];cost+=ranks[c];int s=r[0]+r[1]+r[2];
            for(int d=0;d<4;++d)layer[d]+=max(0,s-8-d);
            hi+=s>=11;
        }
        if(cost>64 || hi>3)return;
        for(int j=0;j<4;++j)if(layer[j]>(4-j)*(4-j))return;
        if(!small_subsets(3))return;
        ++cheap;
        if(contains_core(col))return;
        good.push_back(col);
        do{faces.insert(key(face(p)));}while(next_permutation(p.begin(),p.end()));
    }

    void enumerate(int r,int j,int remaining){
        check_time();
        if(j==q){
            if(remaining)return;
            if(r<2)enumerate(r+1,0,n);
            else if(r==2)record_face();
            else finish();
            return;
        }
        int low=max(0,remaining-4*(q-j-1)),high=min(4,remaining);
        if(j>0 && equal(rows[j].begin(),rows[j].begin()+r,rows[j-1].begin()))low=max(low,rows[j-1][r]);
        // Every column in a full table has at least two rows >= lower2 and one
        // >= lower1 by deleting that letter and applying the smaller alphabet bounds.
        int at=0,one=0;
        for(int i=0;i<r;++i){at+=rows[j][i]>=lower2;one+=rows[j][i]>=lower1;}
        if(at+4-r<2)return;
        if(at+3-r<2)low=max(low,lower2);
        if(!one && r==3)low=max(low,lower1);
        for(int c=low;c<=high;++c){rows[j][r]=c;enumerate(r,j+1,remaining-c);}
    }

    void finish(){
        ++extensions;
        for(const Triple &p:{Triple{0,1,3},Triple{0,2,3},Triple{1,2,3}})
            if(!faces.count(key(face(p))))return;
        ++joined;
        bool explain=q==8 && n==26;
        if(explain){cerr<<"join";for(const auto& r:rows)cerr<<' '<<r[0]<<r[1]<<r[2]<<r[3];cerr<<'\n';}
        for(int i=0;i<q;++i)for(int j=0;j<i;++j)if(!compatible(rows[i],rows[j])){
            if(explain)cerr<<"reject binary columns="<<j<<","<<i<<'\n';
            return;
        }
        if(!small_subsets(4,explain))return;
        Quartet p={0,1,2,3};vector<int> best;
        do{vector<int> option;
            for(const Quartet& t:rows)option.push_back(125*t[p[0]]+25*t[p[1]]+5*t[p[2]]+t[p[3]]);
            sort(option.begin(),option.end());if(best.empty() || option<best)best=move(option);
        }while(next_permutation(p.begin(),p.end()));
        result.insert(move(best));
    }

    void run(){
        enumerate(0,0,n);
        cerr<<"canonical triples="<<canonical_triples<<" cheap="<<cheap<<" good="<<good.size()
            <<" oriented="<<faces.size()<<"\n";
        for(const auto& v:good){
            for(int j=0;j<q;++j)rows[j]={v[j]/25,v[j]/5%5,v[j]%5,0};
            enumerate(3,0,n);
        }
        for(const auto& v:result){for(int j=0;j<q;++j){
            int z=v[j];cout<<(j?" ":"")<<z/125<<z/25%5<<z/5%5<<z%5;
        }cout<<'\n';}
        cerr<<"q="<<q<<" n="<<n<<" extensions="<<extensions<<" compatible_face_joins="<<joined
            <<" final_orbits="<<result.size()<<" nodes="<<nodes<<"\n";
    }
};

#ifndef LIFT_FACES_NO_MAIN
int main(int argc,char**argv){
    if(argc<4 || argc>5){cerr<<"usage: lift_faces q n cores.txt [seconds]\n";return 2;}
    try{
        int q=stoi(argv[1]),n=stoi(argv[2]);
        if(q<2 || q>19 || n<1 || n>4*q)throw runtime_error("parameters out of range");
        Search s(q,n,argc==5?stoi(argv[4]):0);s.read(argv[3]);s.run();return 0;
    }catch(const exception&e){cerr<<e.what()<<'\n';return 3;}
}
#endif
