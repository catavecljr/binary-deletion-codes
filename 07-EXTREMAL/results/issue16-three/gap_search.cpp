// Independent exact three-word LCS search by insertions into actual words.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Col=array<int,3>;
using Words=array<string,3>;
using Mask=uint64_t;
using LetterMasks=array<Mask,16>;
using Table=array<array<unsigned char,65>,65>;
using Graph=array<array<array<Mask,64>,3>,3>;

Mask all(int count){return count==64?~Mask(0):((Mask(1)<<count)-1);}
int size_of(Mask x){return __builtin_popcountll(x);}
int first(Mask x){return __builtin_ctzll(x);}
LetterMasks masks(const string& w){
    LetterMasks ans{};
    for(size_t j=0;j<w.size();j++)ans[w[j]-'0']|=Mask(1)<<j;
    return ans;
}
int lcs(const string& w,const LetterMasks& m){
    Mask s=0;
    for(char a:w){Mask x=m[a-'0']|s;s=x&~(x-((s<<1)|1));}
    return size_of(s);
}
Table prefix(const string& a,const string& b){
    Table t{};
    for(size_t i=0;i<a.size();i++)for(size_t j=0;j<b.size();j++)
        t[i+1][j+1]=a[i]==b[j]?t[i][j]+1:max(t[i][j+1],t[i+1][j]);
    return t;
}
using BinaryKey=array<int,6>;
map<BinaryKey,int> domain_sizes;
// Exact size of a projected two-letter domain, for ordering only.
int tightness(Col a,Col b){
    BinaryKey key{a[0],a[1],a[2],b[0],b[1],b[2]};
    auto it=domain_sizes.find(key);
    if(it!=domain_sizes.end())return it->second;
    array<vector<string>,3> words;
    array<vector<LetterMasks>,3> bits;
    for(int r=0;r<3;r++){
        string s=string(a[r],'0')+string(b[r],'1');
        do{words[r].push_back(s);bits[r].push_back(masks(s));}
        while(next_permutation(s.begin(),s.end()));
    }
    array<vector<vector<int>>,2> adj;
    for(int i=0;i<2;i++)for(const auto& s:words[i]){
        vector<int> v;
        for(size_t k=0;k<bits[2].size();k++)if(lcs(s,bits[2][k])<=4)v.push_back(int(k));
        adj[i].push_back(move(v));
    }
    int total=0;
    for(size_t i=0;i<words[0].size();i++)for(size_t j=0;j<words[1].size();j++)
        if(lcs(words[0][i],bits[1][j])<=4){
            const auto& x=adj[0][i];const auto& y=adj[1][j];
            for(int k:x)total+=binary_search(y.begin(),y.end(),k);
        }
    domain_sizes[key]=total;
    return total;
}
vector<int> order_cols(const vector<Col>& c,bool input_order){
    vector<int> remain(c.size()),done;
    iota(remain.begin(),remain.end(),0);
    if(input_order || c.size()<2)return remain;
    int a=0,b=1,best=tightness(c[0],c[1]);
    for(size_t i=0;i<c.size();i++)for(size_t j=i+1;j<c.size();j++){
        int value=tightness(c[i],c[j]);
        if(value<best){a=int(i);b=int(j);best=value;}
    }
    done={a,b};
    remain.erase(remove_if(remain.begin(),remain.end(),[&](int j){return j==a||j==b;}),remain.end());
    while(!remain.empty()){
        vector<int> best_scores;int next=remain.front();
        for(int j:remain){
            vector<int> score;
            for(int i:done)score.push_back(tightness(c[i],c[j]));
            sort(score.begin(),score.end());
            if(best_scores.empty() || score<best_scores){best_scores=score;next=j;}
        }
        done.push_back(next);remain.erase(find(remain.begin(),remain.end(),next));
    }
    return done;
}
uint64_t combinations(int g,int k){
    uint64_t v=1;for(int j=1;j<=k;j++)v=v*(g+j-1)/j;return v;
}
string insert_at(const string& old,char ch,const array<int,4>& g,int count){
    string out;out.reserve(old.size()+count);
    int last=0;
    for(int k=0;k<count;k++){out.append(old,last,g[k]-last);out+=ch;last=g[k];}
    out.append(old,last,string::npos);return out;
}
struct Search;
struct Extension{
    Search& search;const Words& old;const Col added;const char ch;const int d;
    Graph graph{};
    array<Mask,3> avail{};
    array<int,3> rows{0,1,2};
    Words chosen;
    array<LetterMasks,3> bits{};
    array<array<int,4>,3> slots{};
    Extension(Search& search,const Words& w,int d,int symbol,Col col);
    void run();
    void groups(int ri,array<Mask,3> allowed,int used,Mask candidates);
};
struct Search{
    vector<Col> cols;vector<int> order;uint64_t limit,nodes=0;
    int depth=0;bool plain,unknown=false,found=false;
    Words answer;
    bool tick(){
        if(limit && nodes>=limit){unknown=true;return false;}
        ++nodes;return true;
    }
    void visit(const Words& w,int d){
        depth=max(depth,d);
        if(size_t(d)==cols.size()){found=true;answer=w;return;}
        int a=order[d];
        Extension ext(*this,w,d,a,cols[a]);ext.run();
    }
    Search(vector<Col> c,uint64_t cap,bool p,bool preserve)
        :cols(move(c)),order(order_cols(cols,preserve)),limit(cap),plain(p){}
};
Extension::Extension(Search& s,const Words& w,int depth,int symbol,Col col)
    :search(s),old(w),added(col),ch(char('0'+symbol)),d(depth){}
void Extension::run(){
    // With at most 16 symbols, before any insertion every old row has <=60
    // positions (61 gaps). An absent new symbol needs no choice in this row.
    for(int r=0;r<3;r++)avail[r]=all(added[r]?int(old[r].size())+1:1);
    for(int r=0;r<3;r++)for(int s=r+1;s<3;s++){
        if(search.plain || !added[r] || !added[s]){
            for(Mask i=avail[r];i;i&=i-1)graph[r][s][first(i)]=avail[s];
            for(Mask j=avail[s];j;j&=j-1)graph[s][r][first(j)]=avail[r];
        }else{
            auto pre=prefix(old[r],old[s]);
            auto suf=prefix(string(old[r].rbegin(),old[r].rend()),string(old[s].rbegin(),old[s].rend()));
            int nr=int(old[r].size()),ns=int(old[s].size());
            for(int i=0;i<=nr;i++)for(int j=0;j<=ns;j++)
                if(pre[i][j]+1+suf[nr-i][ns-j]<=4){
                    graph[r][s][i]|=Mask(1)<<j;graph[s][r][j]|=Mask(1)<<i;
                }
        }
    }
    if(!search.plain){
        array<Mask,3> kept{};
        for(Mask i=avail[0];i;i&=i-1){
            int a=first(i);
            for(Mask j=graph[0][1][a];j;j&=j-1){
                int b=first(j);
                Mask thirds=graph[0][2][a]&graph[1][2][b];
                if(thirds){kept[0]|=Mask(1)<<a;kept[1]|=Mask(1)<<b;kept[2]|=thirds;}
            }
        }
        avail=kept;
        if(!avail[0] || !avail[1] || !avail[2])return;
    }
    stable_sort(rows.begin(),rows.end(),[&](int a,int b){
        return combinations(size_of(avail[a]),added[a])<combinations(size_of(avail[b]),added[b]);});
    groups(0,avail,0,avail[rows[0]]);
}
void Extension::groups(int ri,array<Mask,3> allowed,int used,Mask candidates){
    const int r=rows[ri];
    if(used==added[r]){
        chosen[r]=insert_at(old[r],ch,slots[r],used);
        for(int k=0;k<ri;k++)if(lcs(chosen[r],bits[rows[k]])>4)return;
        bits[r]=masks(chosen[r]);
        if(ri==2)search.visit(chosen,d+1);
        else groups(ri+1,allowed,0,allowed[rows[ri+1]]);
        return;
    }
    while(candidates && !search.found && !search.unknown){
        int gap=first(candidates);Mask remaining=candidates;
        candidates&=candidates-1;
        if(!search.tick())return;
        auto next=allowed;bool ok=true;
        for(int k=ri+1;k<3;k++){
            int other=rows[k];next[other]&=graph[r][other][gap];
            if(!next[other]){ok=false;break;}
        }
        if(!ok)continue;
        slots[r][used]=gap;
        if(!search.plain && ri && used+1>=2 && used+1<added[r]){
            string partial=insert_at(old[r],ch,slots[r],used+1);
            for(int k=0;k<ri;k++)if(lcs(partial,bits[rows[k]])>4){ok=false;break;}
        }
        if(ok)groups(ri,next,used+1,remaining);
    }
}
string format(const vector<Col>& cols,const vector<int>& ids){
    string s;for(int i:ids){if(!s.empty())s+=' ';for(int v:cols[i])s+=char('0'+v);}return s;
}
int main(int argc,char** argv){
    try{
        uint64_t budget=3000000;bool plain=false,preserve=false,seen_budget=false;
        for(int i=1;i<argc;i++){
            string s=argv[i];
            if(s=="--help"){cout<<"gap_search [node-budget; 0=unlimited] [--plain] [--input-order]. stdin: 1..16 three-digit columns per line.\n";return 0;}
            if(s=="--plain")plain=true;
            else if(s=="--input-order")preserve=true;
            else if(!seen_budget && !s.empty() && s.find_first_not_of("0123456789")==string::npos){
                budget=stoull(s);seen_budget=true;
            }else throw invalid_argument("bad option");
        }
        string line;
        while(getline(cin,line)){
            istringstream in(line);vector<Col> cols;string t;
            while(in>>t){
                if(t.size()!=3 || t.find_first_not_of("01234")!=string::npos)throw invalid_argument("bad column");
                cols.push_back({t[0]-'0',t[1]-'0',t[2]-'0'});
            }
            if(cols.empty())continue;
            if(cols.size()>16)throw invalid_argument("too many columns");
            Search s(cols,budget,plain,preserve);Words base{};
            int j=s.order[0];for(int r=0;r<3;r++)base[r]=string(cols[j][r],char('0'+j));
            s.visit(base,1);
            vector<int> ids(cols.size());iota(ids.begin(),ids.end(),0);
            cout<<"{\"profile\":\""<<format(cols,ids)<<"\",\"status\":\""
                <<(s.found?"SAT":s.unknown?"UNKNOWN":"UNSAT")<<"\",\"nodes\":"<<s.nodes
                <<",\"max_depth\":"<<s.depth<<",\"plain\":"<<(plain?"true":"false");
            if(s.found){
                cout<<",\"words\":[";
                for(int r=0;r<3;r++)cout<<(r?",\"":"\"")<<s.answer[r]<<"\"";
                cout<<']';
            }else if(!s.unknown){
                vector<int> core(s.order.begin(),s.order.begin()+s.depth+1);
                sort(core.begin(),core.end());cout<<",\"core\":\""<<format(cols,core)<<"\",\"core_indices\":[";
                for(size_t i=0;i<core.size();i++)cout<<(i?",":"")<<core[i];
                cout<<']';
            }
            cout<<'}'<<endl;
        }
        return 0;
    }catch(const exception& e){cerr<<e.what()<<'\n';return 2;}
}
