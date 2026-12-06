// Fixed two rows, exhaustive multiset third-row search. Input uses symbols
// chr('0'+i) in 0..15, as in the profile search. "-" is the empty word.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;
using Counts=array<int,16>;
using Masks=array<U,16>;
struct Bits{U a=0,b=0;};
struct Cut{};
U update(U s,U m){U x=s|m;return x&~(x-((s<<1)|1));}
bool ok(Bits s){return __builtin_popcountll(s.a)<=4 && __builtin_popcountll(s.b)<=4;}
int lo(U s){return __builtin_ctzll(s);}
bool weaker(U weak,U strong){
    while(weak){
        if(!strong || lo(weak)<lo(strong))return false;
        weak&=weak-1;strong&=strong-1;
    }
    return true;
}
Masks masks(const string& w){
    Masks m{};
    for(size_t i=0;i<w.size();i++)m[w[i]-'0']|=U(1)<<i;
    return m;
}
int ordinary(const string& a,const string& b){
    int dp[65]{};
    for(char x:a){int prev=0;for(size_t j=1;j<=b.size();j++){
        int old=dp[j];dp[j]=x==b[j-1]?prev+1:max(dp[j],dp[j-1]);prev=old;
    }}return dp[b.size()];
}
Counts count_word(const string& s){
    if(s.size()>64)throw invalid_argument("word length exceeds 64");
    Counts c{};for(char x:s){
        int i=x-'0';
        if(i<0 || i>=16 || ++c[i]>4)throw invalid_argument("bad letter or multiplicity");
    }return c;
}
struct CacheEntry{vector<Bits> states;};
struct Search{
    string a,b,hint,prefix,answer;
    Counts target,left,base{};
    Masks ma,mb;
    array<U,16> place{};
    U budget,cache_cap,nodes=0,cache_size=0,memo_hits=0,one_cuts=0,pair_cuts=0,cycle_cuts=0;
    int q;bool plain,found=false,unknown=false;
    unordered_map<U,CacheEntry> fail;
    Search(string aa,string bb,Counts t,int nq,string h,U limit,U max_cache,bool pl)
        :a(move(aa)),b(move(bb)),hint(move(h)),target(t),left(t),ma(masks(a)),mb(masks(b)),
         budget(limit),cache_cap(max_cache),q(nq),plain(pl){
        U p=1;int pos=0;
        for(int c=0;c<q;c++){
            place[c]=p;p*=5;base[c]=pos;pos+=target[c];
        }
    }
    Bits add(Bits s,int c)const{return {update(s.a,ma[c]),update(s.b,mb[c])};}
    Bits add_n(Bits s,int c,int n)const{while(n--)s=add(s,c);return s;}
    bool known(U key,Bits s)const{
        auto it=fail.find(key);if(it==fail.end())return false;
        for(Bits t:it->second.states)if((t.a==s.a && t.b==s.b) ||
            (!plain&&weaker(t.a,s.a)&&weaker(t.b,s.b)))return true;
        return false;
    }
    void remember(U key,Bits s){
        if(cache_size>=cache_cap)return;
        auto& v=fail[key].states;
        // A very large antichain costs more to scan than recomputing. Dropping
        // cache entries changes only performance.
        if(v.size()>=128)return;
        if(!plain){
            auto it=remove_if(v.begin(),v.end(),[&](Bits t){return weaker(s.a,t.a)&&weaker(s.b,t.b);});
            cache_size-=v.end()-it;v.erase(it,v.end());
        }
        v.push_back(s);++cache_size;
    }
    // The current shuffles specify relative order for individual remaining
    // occurrences. An obligation holding in every surviving shuffle is an edge
    // of the full suffix's necessary precedence graph.
    struct Projection{
        const Search& self;int x,y,nx,ny,valid=0;
        array<int,4> px{},py{},minx{5,5,5,5},miny{5,5,5,5};
        void scan(Bits s,int i,int j){
            if(i==nx && j==ny){
                ++valid;for(int k=0;k<nx;k++)minx[k]=min(minx[k],px[k]);
                for(int k=0;k<ny;k++)miny[k]=min(miny[k],py[k]);
                return;
            }
            if(i<nx){Bits t=self.add(s,x);if(ok(t)){px[i]=j;scan(t,i+1,j);}}
            if(j<ny){Bits t=self.add(s,y);if(ok(t)){py[j]=i;scan(t,i,j+1);}}
        }
    };
    U options(Bits s,U letters,const array<Bits,16>& all_one){
        if(plain)return letters;
        array<U,64> pred{};U remaining=0;
        for(U t=letters;t;t&=t-1){
            int x=lo(t),start=base[x]+target[x]-left[x];
            for(int k=0;k<left[x];k++){
                remaining|=U(1)<<(start+k);
                if(k)pred[start+k]|=U(1)<<(start+k-1);
            }
        }
        for(U t=letters;t;t&=t-1){
            int x=lo(t);
            for(U u=t&(t-1);u;u&=u-1){
                int y=lo(u);
                if(ok(add_n(all_one[x],y,left[y]))&&ok(add_n(all_one[y],x,left[x])))continue;
                Projection p{*this,x,y,left[x],left[y]};
                p.scan(s,0,0);
                if(!p.valid){++pair_cuts;return 0;}
                int sx=base[x]+target[x]-left[x],sy=base[y]+target[y]-left[y];
                for(int k=0;k<left[x];k++)if(p.minx[k])pred[sx+k]|=U(1)<<(sy+p.minx[k]-1);
                for(int k=0;k<left[y];k++)if(p.miny[k])pred[sy+k]|=U(1)<<(sx+p.miny[k]-1);
            }
        }
        U roots=0;
        for(U t=letters;t;t&=t-1){int x=lo(t);if(!pred[base[x]+target[x]-left[x]])roots|=U(1)<<x;}
        while(remaining){
            U ready=0;
            for(U t=remaining;t;t&=t-1){int k=lo(t);if(!(pred[k]&remaining))ready|=U(1)<<k;}
            if(!ready){++cycle_cuts;return 0;}remaining&=~ready;
        }
        return roots;
    }
    bool dfs(Bits s,U key,U letters){
        if(budget&&nodes>=budget)throw Cut{};
        ++nodes;if(!letters){answer=prefix;return true;}
        if(known(key,s)){++memo_hits;return false;}
        array<Bits,16> all_one{};
        for(U t=letters;t;t&=t-1){
            int x=lo(t);all_one[x]=add_n(s,x,left[x]);
            if(!ok(all_one[x])){++one_cuts;remember(key,s);return false;}
        }
        U choices=options(s,letters,all_one);
        int priority=-1;
        if(!hint.empty()){
            // Use the earliest still-available occurrence in the hint only for ordering.
            Counts skip{};for(int c=0;c<q;c++)skip[c]=target[c]-left[c];
            for(char ch:hint){int x=ch-'0';if(skip[x]){--skip[x];continue;}
                if(choices&(U(1)<<x)){priority=x;break;}}
        }
        while(choices){
            int x=priority>=0?priority:lo(choices);priority=-1;choices&=~(U(1)<<x);
            Bits next=add(s,x);--left[x];prefix+=char('0'+x);
            if(dfs(next,key-place[x],left[x]?letters:(letters&~(U(1)<<x))))return true;
            prefix.pop_back();++left[x];
        }
        remember(key,s);return false;
    }
    void run(){
        if(ordinary(a,b)>4)return;
        U key=0,letters=0;
        for(int i=0;i<q;i++){key+=place[i]*U(target[i]);if(target[i])letters|=U(1)<<i;}
        try{found=dfs({},key,letters);}catch(Cut&){unknown=true;}
        if(found && (count_word(answer)!=target || ordinary(a,answer)>4 || ordinary(b,answer)>4))
            throw logic_error("independent DP disagrees");
    }
};
U num(const string& s){
    if(s.empty()||s.find_first_not_of("0123456789")!=string::npos)throw invalid_argument("bad number");
    return stoull(s);
}
int main(int argc,char** argv){
    try{
        U cap=2000000,cache=500000;bool set=false,plain=false,from_three=false;
        for(int i=1;i<argc;i++){string v=argv[i];
            if(v=="--help"){cout<<"fixed_pair [budget; 0=unlimited] [--cache N] [--plain] [--from-three]\n"
                <<"stdin: A B target-digits [hint-C], or A B C with --from-three. '-' = empty word.\n";return 0;}
            if(v=="--from-three"){from_three=true;continue;}if(v=="--plain"){plain=true;continue;}
            if(v=="--cache"&&i+1<argc){cache=num(argv[++i]);continue;}
            if(set)throw invalid_argument("unexpected argument");
            cap=num(v);set=true;
        }
        string line;
        while(getline(cin,line)){
            istringstream in(line);string a,b,t,h,junk;
            if(!(in>>a))continue;
            if(!(in>>b>>t))throw invalid_argument("missing input fields");
            if(in>>h){if(from_three || in>>junk)throw invalid_argument("extra input fields");}
            if(a=="-")a.clear();
            if(b=="-")b.clear();
            if(h=="-")h.clear();
            Counts na=count_word(a),nb=count_word(b),target{};int q=0;
            if(from_three){
                if(t=="-")t.clear();
                h=t;target=count_word(t);
                for(int i=0;i<16;i++)if(target[i]||na[i]||nb[i])q=i+1;
            } else {
                if(t.size()>16 || t.find_first_not_of("01234")!=string::npos)throw invalid_argument("bad counts");
                q=int(t.size());for(int i=0;i<q;i++)target[i]=t[i]-'0';
                for(int i=q;i<16;i++)if(na[i]||nb[i])throw invalid_argument("fixed row outside alphabet");
                if(!h.empty()&&count_word(h)!=target)throw invalid_argument("hint multiplicities differ");
            }
            Search s(a,b,target,q,h,cap,cache,plain);s.run();
            cout<<"{\"status\":\""<<(s.found?"SAT":s.unknown?"UNKNOWN":"UNSAT")<<"\",\"nodes\":"<<s.nodes
                <<",\"memo_hits\":"<<s.memo_hits<<",\"one_cuts\":"<<s.one_cuts<<",\"pair_cuts\":"<<s.pair_cuts
                <<",\"cycle_cuts\":"<<s.cycle_cuts<<",\"plain\":"<<(plain?"true":"false")
                <<",\"fixed\":[\""<<a<<"\",\""<<b<<"\"],\"target\":\"";
            for(int i=0;i<q;i++)cout<<target[i];
            cout<<'"';
            if(s.found)cout<<",\"words\":[\""<<a<<"\",\""<<b<<"\",\""<<s.answer<<"\"]";
            cout<<'}'<<endl;
        }
        return 0;
    }catch(const exception& e){cerr<<e.what()<<'\n';return 2;}
}
