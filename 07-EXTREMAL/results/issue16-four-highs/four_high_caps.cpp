// Enumerate private-face sizes for exactly four universal symbols.
// Compile with -I pointing at the directory that provides lift_faces.cpp.
#define LIFT_FACES_NO_MAIN
#include "lift_faces.cpp"

using RowIds = array<int,4>;
using SmallCaps = array<int8_t,5>;

int gain(int f) {
    return min(f,1)+min(f,3)+min(f,5)+min(f,7);
}

struct FourHigh {
    int q,n,piece,pieces;
    Search common;
    vector<Quartet> vectors;
    array<int,256> length{},shape{};
    array<uint32_t,256> sort_mask{};
    array<array<int,24>,256> change{};
    array<Quartet,24> perms{};
    map<Quartet,int> identifier;
    unordered_map<uint32_t,SmallCaps> capacity;
    array<uint64_t,6> stats{};

    FourHigh(int alphabet,int target,int shard,int count,const string& path):
        q(alphabet),n(target),piece(shard),pieces(count),common(4,12,0) {
        common.read(path);
        Quartet order{0,1,2,3};
        int count_perms=0;
        do { perms[count_perms++]=order; }while(next_permutation(order.begin(),order.end()));
        for (int a=1;a<=4;++a) for(int b=1;b<=4;++b)
        for (int c=1;c<=4;++c) for(int d=1;d<=4;++d) vectors.push_back({a,b,c,d});
        auto key=[](Quartet r) {
            Quartet s=r; sort(s.begin(),s.end());
            return make_tuple(r[0]+r[1]+r[2]+r[3],s,r);
        };
        sort(vectors.begin(),vectors.end(),[&](const Quartet& a,const Quartet& b){return key(a)<key(b);});
        for(int i=0;i<256;++i)identifier[vectors[i]]=i;
        for(int i=0;i<256;++i){
            auto v=vectors[i],sorted=v; sort(sorted.begin(),sorted.end());
            length[i]=v[0]+v[1]+v[2]+v[3]; shape[i]=identifier.at(sorted);
            for(int p=0;p<24;++p){
                Quartet next{};
                for(int j=0;j<4;++j)next[j]=v[perms[p][j]];
                change[i][p]=identifier.at(next);
                if(next==sorted)sort_mask[i]|=1u<<p;
            }
        }
    }

    SmallCaps face(RowIds rows,int omitted) {
        array<int,4> codes{};
        for(int j=0;j<4;++j)for(int i=0;i<4;++i)if(i!=omitted)codes[j]=4*codes[j]+vectors[rows[i]][j]-1;
        sort(codes.begin(),codes.end());
        uint32_t key=0;for(int c:codes)key=64*key+c;
        auto it=capacity.find(key);if(it!=capacity.end())return it->second;
        int ranks=0, count11=0,count12=0;
        array<int,4> gains{},layers{};
        vector<int> triple;
        for(int i=0;i<4;++i){
            int v=codes[i];
            int a=1+v/16,b=1+v/4%4,c=1+v%4,z=a+b+c-8;
            triple.push_back(25*a+5*b+c); ranks+=common.ranks[triple.back()];gains[i]=z;
            count11+=z>=3;count12+=z>=4;
            for(int j=0;j<4;++j)layers[j]+=max(0,z-j);
        }
        SmallCaps limits;limits.fill(-100);
        if(ranks<=64 && count11<=3 && count12<=1 && layers[0]<=16 &&
                layers[1]<=9 && layers[2]<=4 && layers[3]<=1 && !common.contains_core(triple)){
            sort(gains.begin(),gains.end(),greater<int>());
            for(int f=0;f<int(limits.size());++f) {
                int cap=gain(f),sum=0;
                for(int k=1;k<=4;++k){sum+=gains[k-1];cap=min(cap,gain(f+k)-sum);}
                for(int j=0;j<4;++j)cap=min(cap,j*f+(4-j)*(4-j)-layers[j]);
                cap=min(cap,(64-ranks)/4);
                cap=min(cap,2*f+min(f,3-count11)+min(f,1-count12));
                limits[f]=static_cast<int8_t>(cap);
            }
        }
        capacity.emplace(key,limits);
        return limits;
    }

    bool small_alphabet(const RowIds& r)const{
        // Puncturing high letters and truncating all rows gives N4(2,3,4)
        // and the three longest rows give N3(2,3,4).
        const int four[]={0,4,6,10,12},three[]={0,4,7,11,14};
        for(unsigned m=3;m<16;++m){
            const int l=__builtin_popcount(m);
            if(l<2)continue;
            Quartet sums{};
            for(int i=0;i<4;++i)for(int j=0;j<4;++j)if((m>>j)&1)sums[i]+=vectors[r[i]][j];
            sort(sums.begin(),sums.end());
            if(sums[0]>four[l]||sums[1]>three[l])return false;
        }
        return true;
    }

    void count(const RowIds& r, uint32_t anchor_mask) {
        // Every high-column permutation that gives a smaller row tuple must
        // make at least one of its least-shape rows equal to the sorted first row.
        uint32_t stabilizer=1;
        for(uint32_t bits=anchor_mask&~1u;bits;bits&=bits-1){
            int p=__builtin_ctz(bits);RowIds next{};
            for(int i=0;i<4;++i)next[i]=change[r[i]][p];
            sort(next.begin(),next.end());
            if(next<r)return;
            if(next==r)stabilizer|=1u<<p;
        }
        ++stats[0];
        int total=0;for(int x:r)total+=length[x];
        const int low=q-4;
        int best_private=0;for(int i=0;i<4;++i)best_private+=gain(low/4+(i<low%4));
        if(total+8*low+best_private<4*n || length[r[0]]>12 || length[r[1]]>14)return;
        if(!small_alphabet(r))return;
        ++stats[1];
        array<Quartet,4> columns{};
        for(int j=0;j<4;++j)for(int i=0;i<4;++i)columns[j][i]=vectors[r[i]][j];
        for(int j=0;j<4;++j)for(int k=0;k<j;++k)if(!common.compatible(columns[j],columns[k]))return;
        ++stats[2];
        array<SmallCaps,4> caps;
        Quartet mx{};
        int upper=8*low+total-4*n;
        for(int i=0;i<4;++i){
            mx[i]=low-(n-length[r[i]]+3)/4;
            if(mx[i]<0)return;
            if(mx[i]>=int(SmallCaps{}.size()))throw runtime_error("extend the face-size array");
            caps[i]=face(r,i);
            if(caps[i][0]<0)return;
            upper+=*max_element(caps[i].begin(),caps[i].begin()+mx[i]+1);
        }
        if(upper<0)return;
        ++stats[3];
        bool any=false;
        for(int a=0;a<=mx[0];++a)for(int b=(r[1]==r[0]?a:0);b<=mx[1];++b)
        for(int c=(r[2]==r[1]?b:0);c<=mx[2];++c)for(int d=(r[3]==r[2]?c:0);d<=min(mx[3],low-a-b-c);++d){
            Quartet fs{a,b,c,d};
            int room=8*low+total-4*n;
            for(int i=0;i<4;++i)room+=caps[i][fs[i]];
            if(room<0)continue;
            bool minimal=true;
            for(uint32_t bits=stabilizer&~1u;bits&&minimal;bits&=bits-1){
                int p=__builtin_ctz(bits);
                array<pair<int,int>,4> next,orig;
                for(int i=0;i<4;++i){next[i]={change[r[i]][p],fs[i]};orig[i]={r[i],fs[i]};}
                sort(next.begin(),next.end());if(next<orig)minimal=false;
            }
            if(!minimal)continue;
            any=true;++stats[5];
            for(auto col:columns){for(int v:col)cout<<v;cout<<' ';}
            for(int f:fs)cout<<f<<' ';
            cout<<room<<'\n';
        }
        stats[4]+=any;
    }

    void run() {
        for(int a=0;a<256;++a)if(shape[a]==a)
        for(int b=a;b<256;++b)for(int c=b;c<256;++c){
            if((a*657+b*17+c)%pieces!=piece)continue;
            for(int d=c;d<256;++d){
                RowIds r{a,b,c,d};uint32_t relevant=sort_mask[a];
                for(int i=1;i<4 && shape[r[i]]==a;++i)relevant|=sort_mask[r[i]];
                count(r,relevant);
            }
        }
        cerr<<"shard="<<piece<<"/"<<pieces<<" orbits="<<stats[0]<<" small="<<stats[1]
            <<" binary="<<stats[2]<<" face_upper="<<stats[3]<<" viable_high="<<stats[4]
            <<" size_orbits="<<stats[5]<<'\n';
    }
};

int main(int argc,char**argv){
    if(argc!=6){cerr<<"four_high_caps q n 185-cores.txt shard pieces\n";return 2;}
    try{
        int q=stoi(argv[1]),n=stoi(argv[2]),shard=stoi(argv[4]),parts=stoi(argv[5]);
        if(!((q==12&&n==35)||(q==14&&n==40)) || shard<0 || shard>=parts)throw runtime_error("invalid target or shard");
        FourHigh(q,n,shard,parts,argv[3]).run();return 0;
    }catch(const exception&e){cerr<<e.what()<<'\n';return 3;}
}
