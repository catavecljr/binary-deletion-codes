// Exact bounded search. All domains in a given call extend the same old words.
#include <algorithm>
#include <array>
#include <cstdint>
#include <functional>
#include <iostream>
#include <map>
#include <memory>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
#include "rank_boxes_catalog.hpp"
using namespace std;
using U=uint64_t;
using Col=array<int,3>;
using Triple=array<string,3>;
using Masks=array<U,16>;
using Slots=array<unsigned char,4>;
using Pattern=array<Slots,3>;
int first(U x){return __builtin_ctzll(x);}
U ones(int n){return n==64?~U(0):(U(1)<<n)-1;}
Masks maskof(const string& w){
    Masks m{};for(size_t i=0;i<w.size();i++)m[w[i]-'0']|=U(1)<<i;return m;
}
int lcs(const string& a,const Masks& m){
    U s=0;for(char c:a){U x=m[c-'0']|s;s=x&~(x-((s<<1)|1));}return __builtin_popcountll(s);
}
using Matrix=array<array<unsigned char,65>,65>;
Matrix prefix(const string& a,const string& b){
    Matrix t{};
    for(size_t i=0;i<a.size();i++)for(size_t j=0;j<b.size();j++)
        t[i+1][j+1]=a[i]==b[j]?t[i][j]+1:max(t[i][j+1],t[i+1][j]);
    return t;
}
string insertions(const string& old,Slots g,int k,char ch){
    string v;v.reserve(old.size()+k);int j=0;
    for(int i=0;i<k;i++){v.append(old,j,g[i]-j);v+=ch;j=g[i];}v.append(old,j,string::npos);return v;
}
struct Limit{};
struct Search;
struct Adj{
    int used=0;vector<U> valid;
};
struct Choice{
    Slots slots{};U used=0;array<U,3> neighbors{};
    array<array<U,4>,3> ordinal{};
    string word;Masks mask{};
};
struct Ext{
    Search& s;const Triple& base;Col c;char letter;
    array<array<array<U,64>,3>,3> edges{};
    array<array<array<array<array<U,64>,4>,4>,3>,3> ord_edge{};
    array<array<array<vector<U>,64>,4>,3> by_slot{};
    array<vector<Choice>,3> row;
    array<array<vector<Adj>,3>,3> adj;
    array<int,3> perm{0,1,2};
    Ext(Search& search,const Triple& w,Col col,char ch):s(search),base(w),c(col),letter(ch){}
    void prepare();
    void make_row(int r,int k,U possible,Choice state);
    const vector<U>& adjacent(int i,int j,int opt);
    bool each(const function<bool(const Pattern&)>& visit);
};
struct Domain{
    Col c;int symbol;vector<Pattern> data;
    bool complete;vector<unsigned char> live;
};
struct Search{
    vector<Col> cols;U budget,nodes=0,anchor_count=0,merges=0;int cap,depth=0;
    bool plain,preserve,sat=false,unknown=false,rank_boxes=false;
    U box_calls=0,box_rejections=0;
    const RankBoxCatalog* catalog=nullptr;
    bool ordered_labels=false;
    int part=0,parts=1;
    U partition_seen=0,partition_entered=0;
    Triple solution;vector<int> core;
    explicit Search(vector<Col> p,U b,int c,bool pl,bool pr):cols(move(p)),budget(b),cap(c),plain(pl),preserve(pr){}
    void tick(){if(budget && nodes>=budget)throw Limit{};++nodes;}
    bool pair_support(const Triple&,const Domain&,const Pattern&,const Domain&,const Pattern&);
    void visit(const Triple&,const vector<int>&);
    void start();
    bool normal(const string& word) const {
        array<int,16> where;
        where.fill(-1);
        for(size_t i=0;i<word.size();++i){
            int a=word[i]-'0';
            if(where[a]<0)where[a]=int(i);
        }
        for(size_t a=0;a<cols.size();++a)if(where[a]>=0)
            for(size_t b=a+1;b<cols.size();++b)
                if(where[b]>=0 && cols[a]==cols[b] && where[a]>where[b])return false;
        return true;
    }
};
void Ext::prepare(){
    array<U,3> initial,keep{};
    for(int r=0;r<3;r++)initial[r]=ones(c[r]?int(base[r].size())+1:1);
    for(int r=0;r<3;r++)for(int t=r+1;t<3;t++){
        if(!c[r]||!c[t]){
            for(U x=initial[r];x;x&=x-1)edges[r][t][first(x)]=initial[t];
            for(U x=initial[t];x;x&=x-1)edges[t][r][first(x)]=initial[r];
        }else{
            int nr=int(base[r].size()),nt=int(base[t].size());
            auto pre=prefix(base[r],base[t]);
            auto suf=prefix(string(base[r].rbegin(),base[r].rend()),string(base[t].rbegin(),base[t].rend()));
            for(int g=0;g<=nr;g++)for(int h=0;h<=nt;h++)if(pre[g][h]+1+suf[nr-g][nt-h]<=4){
                edges[r][t][g]|=U(1)<<h;edges[t][r][h]|=U(1)<<g;
                // With kth and lth new copies matched, all earlier or all
                // later new copies can replace the corresponding old LCS.
                for(int k=0;k<c[r];k++)for(int l=0;l<c[t];l++)
                    if(pre[g][h]+1+min(c[r]-1-k,c[t]-1-l)<=4 &&
                       min(k,l)+1+suf[nr-g][nt-h]<=4){
                        ord_edge[r][t][k][l][g]|=U(1)<<h;
                        ord_edge[t][r][l][k][h]|=U(1)<<g;
                    }
            }
        }
    }
    for(U a=initial[0];a;a&=a-1){
        int i=first(a);
        for(U b=edges[0][1][i];b;b&=b-1){
            int j=first(b);U third=edges[0][2][i]&edges[1][2][j];
            if(third){keep[0]|=U(1)<<i;keep[1]|=U(1)<<j;keep[2]|=third;}
        }
    }
    if(!keep[0])return;
    for(int r=0;r<3;r++){
        Choice state;state.neighbors=keep;
        for(int j=0;j<3;j++)state.ordinal[j].fill(keep[j]);
        make_row(r,0,keep[r],state);
        if(row[r].empty())return;
        int chunks=int((row[r].size()+63)/64);
        for(int k=0;k<c[r];k++)for(U g=keep[r];g;g&=g-1)
            by_slot[r][k][first(g)].assign(chunks,0);
        for(size_t j=0;j<row[r].size();j++)for(int k=0;k<c[r];k++)
            by_slot[r][k][row[r][j].slots[k]][j/64]|=U(1)<<(j%64);
    }
    stable_sort(perm.begin(),perm.end(),[&](int a,int b){return row[a].size()<row[b].size();});
    for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)adj[perm[i]][perm[j]].resize(row[perm[i]].size());
}
void Ext::make_row(int r,int k,U possible,Choice state){
    if(k==c[r]){
        state.word=insertions(base[r],state.slots,k,letter);state.mask=maskof(state.word);
        if(r==0 && s.ordered_labels && !s.normal(state.word))return;
        row[r].push_back(move(state));return;
    }
    while(possible){
        int g=first(possible);U remaining=possible;possible&=possible-1;
        s.tick();Choice next=state;bool ok=true;
        for(int j=0;j<3;j++)if(j!=r){
            next.neighbors[j]&=edges[r][j][g];if(!next.neighbors[j]){ok=false;break;}
            U floor=~U(0);
            for(int l=0;l<c[j];l++){
                U& a=next.ordinal[j][l];
                a&=ord_edge[r][j][k][l][g]&floor;
                if(!a){ok=false;break;}
                floor=~((U(1)<<first(a))-1);
            }
            if(!ok)break;
        }
        if(!ok)continue;
        next.slots[k]=static_cast<unsigned char>(g);next.used|=U(1)<<g;
        make_row(r,k+1,remaining,next);
    }
}
const vector<U>& Ext::adjacent(int a,int b,int ia){
    auto& e=adj[a][b][ia];
    if(e.used)return e.valid;
    e.used=1;e.valid.assign((row[b].size()+63)/64,~U(0));
    if(row[b].size()%64)e.valid.back()=ones(int(row[b].size()%64));
    const auto& p=row[a][ia];
    vector<U> one(e.valid.size());
    for(int l=0;l<c[b];l++){
        fill(one.begin(),one.end(),0);
        for(U x=p.ordinal[b][l];x;x&=x-1){
            const auto& group=by_slot[b][l][first(x)];
            for(size_t k=0;k<group.size();k++)one[k]|=group[k];
        }
        for(size_t k=0;k<one.size();k++)e.valid[k]&=one[k];
    }
    for(size_t k=0;k<e.valid.size();k++)for(U x=e.valid[k];x;x&=x-1){
        int bit=first(x);const auto& t=row[b][64*k+bit];s.tick();
        if(lcs(t.word,p.mask)>4)e.valid[k]&=~(U(1)<<bit);
    }
    return e.valid;
}
bool Ext::each(const function<bool(const Pattern&)>& emit){
    if(row[0].empty()||row[1].empty()||row[2].empty())return true;
    int a=perm[0],b=perm[1],c0=perm[2];Pattern p{};
    for(size_t i=0;i<row[a].size();i++){
        auto& bs=adjacent(a,b,int(i));p[a]=row[a][i].slots;
        for(size_t bj=0;bj<bs.size();bj++)for(U choices=bs[bj];choices;choices&=choices-1){
            int j=int(64*bj)+first(choices);
            auto& ac=adjacent(a,c0,int(i));auto& bc=adjacent(b,c0,j);p[b]=row[b][j].slots;
            for(size_t h=0;h<ac.size();h++)for(U both=ac[h]&bc[h];both;both&=both-1){
                int k=int(h*64)+first(both);s.tick();p[c0]=row[c0][k].slots;if(!emit(p))return false;
            }
        }
    }
    return true;
}
// For two inserted letters the multiset in every old gap is fixed. Independent
// permutations within those gaps give all simultaneous extensions of one row.
vector<string> woven(const string& old,const Slots& a,int na,char x,const Slots& b,int nb,char y){
    vector<string> ans;
    function<void(int,int,int,string&)> gen=[&](int g,int u,int v,string& w){
        if(u==na && v==nb){ans.push_back(w+old.substr(g));return;}
        int next=min(u<na?int(a[u]):1000,v<nb?int(b[v]):1000);
        size_t before=w.size();w.append(old,g,next-g);
        int i=u,j=v;while(i<na&&a[i]==next)++i;while(j<nb&&b[j]==next)++j;
        string block(i-u,x);block+=string(j-v,y);sort(block.begin(),block.end());
        size_t mark=w.size();
        do{w+=block;gen(next,i,j,w);w.resize(mark);}while(next_permutation(block.begin(),block.end()));
        w.resize(before);
    };
    string w;gen(0,0,0,w);return ans;
}
bool Search::pair_support(const Triple& w,const Domain& a,const Pattern& x,const Domain& b,const Pattern& y){
    ++merges;array<vector<string>,3> rows;
    for(int r=0;r<3;r++)rows[r]=woven(w[r],x[r],a.c[r],char(48+a.symbol),y[r],b.c[r],char(48+b.symbol));
    sort(rows.begin(),rows.end(),[](auto& u,auto& v){return u.size()<v.size();});
    vector<Masks> mids,last;for(const auto& t:rows[1])mids.push_back(maskof(t));
    for(const auto& t:rows[2])last.push_back(maskof(t));
    for(const string& v:rows[0])for(size_t j=0;j<mids.size();j++){
        tick();if(lcs(v,mids[j])>4)continue;
        for(const auto& m:last){tick();if(lcs(v,m)<=4&&lcs(rows[1][j],m)<=4)return true;}
    }
    return false;
}
void Search::visit(const Triple& w,const vector<int>& rest){
    depth=max(depth,int(core.size()-rest.size()));++anchor_count;
    if(ordered_labels && !normal(w[0]))return;
    if(parts>1 && core.size()-rest.size()==min<size_t>(3,core.size())){
        // Each complete extension passes through one deterministic projected
        // anchor. Hash collisions group anchors and preserve the partition.
        uint64_t h=14695981039346656037ULL;
        for(const auto& row:w){
            for(unsigned char c:row)h=(h^c)*1099511628211ULL;
            h=(h^255)*1099511628211ULL;
        }
        ++partition_seen;
        if(int(h%parts)!=part)return;
        ++partition_entered;
    }
    if(rest.empty()){solution=w;sat=true;return;}
    if(rank_boxes){
        ++box_calls;
        bool possible=catalog ? rank_boxes_catalog_possible(cols,w,*catalog,80000) : rank_boxes_possible(cols,w);
        if(!possible){++box_rejections;return;}
    }
    vector<Domain> ds;ds.reserve(rest.size());int choice=0;
    for(int symbol:rest){
        auto same=find_if(ds.begin(),ds.end(),[&](auto& d){return d.c==cols[symbol];});
        if(same!=ds.end() && !ordered_labels){Domain copy=*same;copy.symbol=symbol;ds.push_back(move(copy));continue;}
        Ext e(*this,w,cols[symbol],char('0'+symbol));e.prepare();
        Domain d{cols[symbol],symbol,{},false,{}};
        d.complete=e.each([&](const Pattern& p){d.data.push_back(p);return int(d.data.size())<=cap;});
        if(d.data.empty())return;
        d.live.assign(d.data.size(),1);
        if(ds.empty() || d.data.size()<ds[choice].data.size())choice=int(ds.size());
        ds.push_back(move(d));
        if(plain)break;
    }
    if(!plain){
        // Incomplete large domains may contain unexamined supports, so they
        // never eliminate a candidate. Only complete pairs participate.
        for(size_t i=0;i<ds.size();i++)for(size_t j=i+1;j<ds.size();j++){
            auto& a=ds[i];auto& b=ds[j];
            if(!a.complete||!b.complete)continue;
            vector<unsigned char> left(a.live.size()),right(b.live.size());
            for(size_t u=0;u<a.live.size();u++)if(a.live[u])
                for(size_t v=0;v<b.live.size();v++)if(b.live[v] && (!left[u]||!right[v]) &&
                    pair_support(w,a,a.data[u],b,b.data[v]))left[u]=right[v]=1;
            if(find(left.begin(),left.end(),1)==left.end())return;
            a.live=move(left);b.live=move(right);
        }
        if(!preserve)choice=int(min_element(ds.begin(),ds.end(),[](auto& a,auto& b){
            return count(a.live.begin(),a.live.end(),1)<count(b.live.begin(),b.live.end(),1);})-ds.begin());
        else choice=0;
    }
    auto& d=ds[choice];vector<int> todo=rest;todo.erase(find(todo.begin(),todo.end(),d.symbol));
    auto branch=[&](const Pattern& p){
        Triple next;for(int r=0;r<3;r++)next[r]=insertions(w[r],p[r],d.c[r],char('0'+d.symbol));
        visit(next,todo);return !sat;
    };
    if(d.complete){for(size_t i=0;i<d.data.size()&&!sat;i++)if(d.live[i])branch(d.data[i]);}
    else{Ext e(*this,w,d.c,char('0'+d.symbol));e.prepare();e.each(branch);}
}
struct BinaryTable{vector<string> words;vector<Masks> masks;};
map<pair<int,int>,BinaryTable> binary;
const BinaryTable& bin(int a,int b){
    auto [it,fresh]=binary.try_emplace({a,b});if(fresh){
        string w=string(a,'0')+string(b,'1');do{it->second.words.push_back(w);it->second.masks.push_back(maskof(w));}
        while(next_permutation(w.begin(),w.end()));
    }return it->second;
}
int binary_each(Col a,Col b,const function<bool(const Triple&)>& emit){
    array<const BinaryTable*,3> z;for(int r=0;r<3;r++)z[r]=&bin(a[r],b[r]);
    int count=0;
    for(const auto& p:z[0]->words)for(size_t j=0;j<z[1]->words.size();j++)if(lcs(p,z[1]->masks[j])<=4)
        for(size_t k=0;k<z[2]->words.size();k++)if(lcs(p,z[2]->masks[k])<=4&&lcs(z[1]->words[j],z[2]->masks[k])<=4){
            ++count;if(emit && !emit({p,z[1]->words[j],z[2]->words[k]}))return count;
        }
    return count;
}
map<pair<Col,Col>,int> binsizes;
int binsize(Col a,Col b){
    if(b<a)swap(a,b);
    auto [i,f]=binsizes.try_emplace({a,b});if(f)i->second=binary_each(a,b,{});return i->second;
}
void Search::start(){
    vector<int> all,sparse;
    for(size_t i=0;i<cols.size();i++){
        if(*min_element(cols[i].begin(),cols[i].end())==0)sparse.push_back(int(i));
        else all.push_back(int(i));
    }
    core=all;
    auto restore=[&](){
        // A letter shared by only two rows can be prepended to one and
        // appended to the other. A matched copy cannot mix with any old match.
        for(int i:sparse){
            bool appended=false;
            for(int r=0;r<3;r++)if(cols[i][r]){
                string x(cols[i][r],char(48+i));
                if(appended)solution[r]=x+solution[r];else solution[r]+=x;
                appended=true;
            }
        }
    };
    if(all.size()<2){
        Triple w;
        if(!all.empty())for(int r=0;r<3;r++)w[r]=string(cols[all[0]][r],char(48+all[0]));
        visit(w,{});restore();return;
    }
    int a=all[0],b=all[1];int best=binsize(cols[a],cols[b]);
    if(!preserve)for(int i:all)for(int j:all)if(i<j){int s=binsize(cols[i],cols[j]);if(s<best){best=s;a=i;b=j;}}
    if(!best){core={a,b};return;}
    vector<int> rest;for(int i:all)if(i!=a&&i!=b)rest.push_back(i);
    if(!preserve)stable_sort(rest.begin(),rest.end(),[&](int i,int j){
        return min(binsize(cols[a],cols[i]),binsize(cols[b],cols[i]))<min(binsize(cols[a],cols[j]),binsize(cols[b],cols[j]));});
    try{
        binary_each(cols[a],cols[b],[&](const Triple& p){
            tick();Triple rev,w=p;for(int r=0;r<3;r++)rev[r]=string(p[r].rbegin(),p[r].rend());
            if(!plain&&!ordered_labels&&rev<p)return true;
            for(string& v:w)for(char& c:v)c=char('0'+(c=='0'?a:b));
            visit(w,rest);return !sat;
        });
    }catch(Limit&){unknown=true;}
    if(sat)restore();
}
string fmt(const vector<Col>& c,const vector<int>& ids){
    string s;for(int i:ids){if(!s.empty())s+=' ';for(int x:c[i])s+=char(48+x);}return s;
}
int main(int argc,char** argv){
    try{
        U budget=3000000;int cap=12;bool plain=false,preserve=false,seen=false,rank_boxes=false;
        unique_ptr<RankBoxCatalog> catalog;
        bool ordered_labels=false;
        int part=0,parts=1;
        for(int k=1;k<argc;k++){
            string v=argv[k];
            if(v=="--help"){cout<<"anchor_search [budget; 0=unlimited] [--cap 1..256] [--plain] [--input-order] [--rank-boxes] [--catalog FILE] [--ordered-labels] [--part I --parts N]\n";return 0;}
            if(v=="--ordered-labels"){ordered_labels=true;continue;}
            if((v=="--parts" || v=="--part") && k+1<argc){
                int n=stoi(argv[++k]);
                (v=="--parts"?parts:part)=n;continue;
            }
            if(v=="--rank-boxes"){rank_boxes=true;continue;}
            if(v=="--catalog" && k+1<argc){catalog=make_unique<RankBoxCatalog>(argv[++k]);rank_boxes=true;continue;}
            if(v=="--plain"){plain=true;continue;}if(v=="--input-order"){preserve=true;continue;}
            bool set_cap=v=="--cap" && k+1<argc;if(set_cap)v=argv[++k];
            if(v.empty()||v.find_first_not_of("0123456789")!=string::npos)throw invalid_argument("bad option");
            auto n=stoull(v);
            if(set_cap){if(!n||n>256)throw invalid_argument("bad cap");cap=int(n);}
            else if(!seen){budget=n;seen=true;}else throw invalid_argument("extra budget");
        }
        if(part<0 || parts<1 || part>=parts)throw invalid_argument("invalid partition");
        string line;
        while(getline(cin,line)){
            istringstream in(line);string t;vector<Col> c;
            while(in>>t){if(t.size()!=3||t.find_first_not_of("01234")!=string::npos)throw invalid_argument("bad column");
                c.push_back({t[0]-48,t[1]-48,t[2]-48});}
            if(c.empty())continue;
            if(c.size()>16)throw invalid_argument("too many columns");
            Search s(c,budget,cap,plain,preserve);s.rank_boxes=rank_boxes;s.catalog=catalog.get();
            s.part=part;s.parts=parts;s.ordered_labels=ordered_labels;s.start();
            vector<int> ids(c.size());iota(ids.begin(),ids.end(),0);
            if(rank_boxes && !s.unknown && !s.sat)s.core=ids;
            cout<<"{\"profile\":\""<<fmt(c,ids)<<"\",\"status\":\""<<(s.sat?"SAT":s.unknown?"UNKNOWN":parts==1?"UNSAT":"PIECE_UNSAT")
                <<"\",\"nodes\":"<<s.nodes<<",\"max_depth\":"<<s.depth<<",\"anchors\":"<<s.anchor_count
                <<",\"merge_checks\":"<<s.merges<<",\"box_calls\":"<<s.box_calls<<",\"box_rejections\":"<<s.box_rejections
                <<",\"part\":"<<part<<",\"parts\":"<<parts<<",\"selected\":"<<s.partition_entered
                <<",\"partition_seen\":"<<s.partition_seen<<",\"plain\":"<<(plain?"true":"false");
            if(s.sat){cout<<",\"words\":[";
                for(int i=0;i<3;i++)cout<<(i?",\"":"\"")<<s.solution[i]<<"\"";
                cout<<']';}
            else if(!s.unknown && parts==1){cout<<",\"core\":\""<<fmt(c,s.core)<<"\",\"core_indices\":[";
                for(size_t i=0;i<s.core.size();i++)cout<<(i?",":"")<<s.core[i];
                cout<<']';}
            cout<<'}'<<endl;
        }
        return 0;
    }catch(const exception& e){cerr<<e.what()<<'\n';return 2;}
}
