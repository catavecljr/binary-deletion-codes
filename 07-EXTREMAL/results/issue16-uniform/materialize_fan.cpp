// Materialize the words, including every ordinary face, with integral short-role quotas.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <queue>
#include <stdexcept>
#include <vector>

using namespace std;
using Word = vector<uint32_t>;
static void require(bool ok, const char* message) { if (!ok) throw runtime_error(message); }
static int choose2(int n) { return n*(n-1)/2; }
static int choose3(int n) { return int(int64_t(n)*(n-1)*(n-2)/6); }
static int index_of(int a, int b, int c) {
    array<int,3> v{a,b,c};
    sort(v.begin(),v.end());
    require(v[0]>=0 && v[0]<v[1] && v[1]<v[2],"invalid face");
    return choose3(v[2])+choose2(v[1])+v[0];
}
struct Face {
    array<int,3> v{};
    int owner=-1, first=-1, split=0, offset=-1;
    bool fixed=false, internal=false;
};
struct Group { int alphabet=0, offset=0; vector<int> members; vector<Word> rows; };
struct Piece {
    int face, group, secondary;
    int64_t numerator, denominator;
    bool operator<(const Piece& other) const {
        auto left=numerator*other.denominator, right=other.numerator*denominator;
        if (left!=right) return left<right;
        if (secondary!=other.secondary) return secondary<other.secondary;
        return face<other.face;
    }
};
static void repeat(Word& out,int value,int copies) { out.insert(out.end(),copies,uint32_t(value)); }
static void ordinary(const Face& f,int v,Word& out) {
    const int off=f.offset;
    if (v==f.owner) {
        for (int i=0;i<4;++i) for (int j=0;j<4;++j) {
            if (f.split && i==j) out.push_back(off+7);
            out.push_back(off+3+i-j);
        }
    } else if (v==f.first) {
        for (int d=0;d<7;++d) {
            repeat(out,off+d,4);
            if (f.split && d==3) repeat(out,off+7,f.split);
        }
    } else {
        for (int d=6;d>=0;--d) {
            if (f.split && d==3) {
                repeat(out,off+d,4-f.split);
                repeat(out,off+7,4);
            } else repeat(out,off+d,4);
        }
    }
}
static void balance(vector<Face>& faces,const vector<int>& quotas) {
    const int k=quotas.size();
    vector<int> count(k);
    vector<vector<int>> choices(k*k);
    auto offer=[&](int id) {
        const auto& f=faces[id];
        for (int v:f.v) if (v!=f.owner) choices[f.owner*k+v].push_back(id);
    };
    for (int id=0;id<int(faces.size());++id) {
        auto& f=faces[id];
        if (!f.fixed) { f.owner=f.v[(f.v[0]+f.v[1]+f.v[2])%3]; offer(id); }
        ++count[f.owner];
    }
    for (int start=0;start<k;++start) while (count[start]>quotas[start]) {
        vector<int> parent(k,-1), previous_face(k,-1);
        queue<int> pending;
        pending.push(start); parent[start]=start; int target=-1;
        while (!pending.empty() && target<0) {
            int u=pending.front();pending.pop();
            for (int v=0;v<k;++v) {
                if (parent[v]>=0) continue;
                auto& candidates=choices[u*k+v];
                while (!candidates.empty() && faces[candidates.back()].owner!=u) candidates.pop_back();
                if (candidates.empty()) continue;
                parent[v]=u;previous_face[v]=candidates.back();
                if (count[v]<quotas[v]) { target=v;break; }
                pending.push(v);
            }
        }
        require(target>=0,"short quota cannot be met");
        --count[start]; ++count[target];
        for (int v=target;v!=start;v=parent[v]) {
            int id=previous_face[v];
            require(!faces[id].fixed && faces[id].owner==parent[v],"augmenting path");
            faces[id].owner=v;
            offer(id);
        }
    }
    require(count==quotas,"quota mismatch");
}
static void put32(ostream& out,uint32_t v) {
    const char b[]{char(v),char(v>>8),char(v>>16),char(v>>24)};
    out.write(b,4);
}
int main(int argc,char** argv) {
    if (argc!=3) return 2;
    ifstream in(argv[1]);
    ofstream out(argv[2],ios::binary);
    int k,q,n;
    require(bool(in>>k>>q>>n) && k>=3 && k<=216 && q>0 && n>0,"input header");
    vector<int> quotas(k);
    for (int& v:quotas) in>>v;
    vector<Face> faces(choose3(k));
    for (int c=2;c<k;++c) for (int b=1;b<c;++b) for (int a=0;a<b;++a)
        faces[index_of(a,b,c)].v={a,b,c};
    int ng,offset=0;in>>ng;
    require(ng==0 || ng==1,"the exported instance uses at most one ten-word block");
    vector<Group> groups(ng);
    vector<int> height(k,1),member(k,-1);
    for (int g=0;g<ng;++g) {
        auto& group=groups[g];int m;in>>m>>group.alphabet;group.offset=offset;offset+=group.alphabet;
        for (int i=0;i<m;++i) {
            int v,len;in>>v>>len;
            require(v>=0 && v<k && member[v]==-1 && len>0,"block row");
            member[v]=i;height[v]=0;group.members.push_back(v);group.rows.emplace_back(len);
            for (auto& x:group.rows.back()) { in>>x; require(x<uint32_t(group.alphabet),"block alphabet"); }
        }
        for (int c=2;c<m;++c) for (int b=1;b<c;++b) for (int a=0;a<b;++a) {
            auto& f=faces[index_of(group.members[a],group.members[b],group.members[c])];
            f.fixed=f.internal=true;f.owner=group.members[c];
        }
    }
    int splits;in>>splits;
    for (int i=0;i<splits;++i) {
        int a,b,v,x;in>>a>>b>>v>>x;
        require(max({a,b,v})<k && x>=1 && x<=3,"split role");
        auto& f=faces[index_of(a,b,v)];
        require(!f.fixed,"repeated or internal split");
        f.fixed=true;f.owner=v;f.first=a;f.split=x;
    }
    int edge_count;in>>edge_count;
    vector<pair<int,int>> edges(edge_count);
    for (auto& [a,b]:edges) { in>>a>>b;require(0<=a && a<b && b<k,"bad edge"); }
    require(bool(in),"incomplete plan");
    balance(faces,quotas);
    for (auto& f:faces) if (!f.internal) {
        f.offset=offset;offset+=7+(f.split!=0);
        if (!f.split) f.first=*(find_if(f.v.begin(),f.v.end(),[&](int v){return v!=f.owner;}));
    }
    require(offset+edge_count==q,"alphabet count");
    out.write("FAN1",4); put32(out,k);put32(out,q);put32(out,n);
    for (int i=0;i<k;++i) {
        vector<Piece> pieces;
        if (member[i]>=0) pieces.push_back({-1,0,0,0,1});
        for (int j=0;j<k;++j) for (int l=j+1;l<k;++l) if (i!=j && i!=l) {
            int f=index_of(i,j,l);
            if (faces[f].internal) continue;
            const int64_t a=j-i,b=l-i;
            int64_t num=(height[j]-height[i])*b*b-(height[l]-height[i])*a*a;
            int64_t den=a*b*(l-j);
            if (den<0) { den=-den;num=-num; }
            pieces.push_back({f,-1,int(a*b),num,den});
        }
        sort(pieces.begin(),pieces.end());
        Word w;w.reserve(n);
        for (int e=edge_count-1;e>=0;--e) if (edges[e].first==i) repeat(w,offset+e,4);
        for (const auto& p:pieces) {
            if (p.group<0) ordinary(faces[p.face],i,w);
            else for (auto x:groups[p.group].rows[member[i]]) w.push_back(groups[p.group].offset+x);
        }
        for (int e=0;e<edge_count;++e) if (edges[e].second==i) repeat(w,offset+e,4);
        require(w.size()==uint32_t(n),"an actual row has the wrong length");
        for (auto x:w) put32(out,x);
    }
    out.close();require(bool(out),"write error");
    cout<<"k="<<k<<" q="<<q<<" n="<<n<<" faces="<<faces.size()<<" symbols="<<int64_t(k)*n<<"\n";
}
