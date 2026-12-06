// Bounded four-word construction search. Only an explicit verified quartet certifies a lower bound.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

constexpr int maxq=12, maxn=50;
int q,n;
mt19937 rng;
int pick(int k){return int(rng()%unsigned(k));}

struct Word {
    string s;
    array<int,maxq> count{};
    array<uint64_t,maxq> mask{};
    array<array<int,maxq>,maxn+1> next{};
    array<unsigned,maxn+1> support{};
    explicit Word(string a={}):s(move(a)) {
        for (int i=int(s.size())-1;i>=0;--i) {
            int x=s[i]-'0';
            if(x<0||x>=q||++count[x]>4)throw invalid_argument("letter or multiplicity");
            mask[x]|=uint64_t(1)<<i;
            next[i]=next[i+1]; next[i][x]=i+1;
            support[i]=support[i+1]|(1u<<x);
        }
    }
};

uint64_t step(uint64_t d,uint64_t e){uint64_t x=d|e;return x&~(x-((d<<1)|1));}
int lcs(const Word& a,const Word& b){uint64_t z=0;for(char c:a.s)z=step(z,b.mask[c-'0']);return __builtin_popcountll(z);}
int common(const Word& a,const Word& b,int i,int j,int left) {
    unsigned both=a.support[i]&b.support[j];
    if(left==1)return __builtin_popcount(both);
    int hits=0;
    while(both){int c=__builtin_ctz(both);both&=both-1;hits+=common(a,b,a.next[i][c],b.next[j][c],left-1);}
    return hits;
}
int cost(const Word& a,const Word& b){return lcs(a,b)<=4?0:common(a,b,0,0,5);}
struct State {
    array<Word,4> w;
    array<array<int,4>,4> conflicts{};
    int total=0;
    void replace(int r,Word candidate){
        for(int j=0;j<4;++j)if(j!=r){int score=cost(candidate,w[j]);total+=score-conflicts[r][j];conflicts[r][j]=conflicts[j][r]=score;}
        w[r]=move(candidate);
    }
};

string mutate(const Word& w){
    string t=w.s;int i=pick(n),j=pick(n),mode=pick(16);
    if(mode<5){int x=pick(q);if(w.count[x]<4)t[i]=char('0'+x);}
    else if(mode<9)swap(t[i],t[j]);
    else if(mode==9){char a=t[i],b=t[j];for(char& c:t){if(c==a)c=b;else if(c==b)c=a;}}
    else{int sz=mode<14?1:min(n-i,2+pick(4));string u=t.substr(i,sz);t.erase(i,sz);t.insert(min(j,int(t.size())),u);}
    return t;
}

bool extend(const array<Word,4>& w,int r,string& cur,array<int,maxq>& cnt,array<uint64_t,4> st,int& nodes) {
    if(int(cur.size())==n)return true;
    if(nodes--<=0)return false;
    int start=pick(q);
    for(int v=0;v<q;++v){int c=(start+v)%q;if(cnt[c]>=4)continue;
        auto ns=st;bool ok=true;for(int k=0;k<4&&ok;++k)if(k!=r){ns[k]=step(st[k],w[k].mask[c]);ok=__builtin_popcountll(ns[k])<=4;}
        if(!ok)continue;
        ++cnt[c];cur+=char('0'+c);if(extend(w,r,cur,cnt,ns,nodes))return true;--cnt[c];cur.pop_back();if(nodes<=0)return false;
    }return false;
}

int main(int argc,char** argv){
    if(argc!=9)throw invalid_argument("seek_four q n random_seed steps seed0 seed1 seed2 seed3");
    q=stoi(argv[1]);n=stoi(argv[2]);rng.seed(stoul(argv[3]));int steps=stoi(argv[4]);
    if(q<2||q>maxq||n<=4||n>maxn||n>4*q)throw invalid_argument("parameters");
    State init;
    for(int j=0;j<4;++j){string s=argv[5+j];if(s=="-")s.clear();while(int(s.size())>n)s.erase(pick(s.size()),1);
        while(int(s.size())<n){char c=char('0'+pick(q));if(count(s.begin(),s.end(),c)<4)s.insert(pick(s.size()+1),1,c);}init.replace(j,Word(s));}
    State now=init,best=init;
    for(int it=0;it<steps&&best.total;it++){
        int cycle=it%1300;
        if(cycle==0){now=(pick(4)?best:init);for(int j=0;j<pick(8);++j){int row=pick(4);now.replace(row,Word(mutate(now.w[row])));}}
        int row=pick(4);if(pick(4)){for(int j=0;j<4;++j){int k=(row+j)%4;if(now.conflicts[k][(k+1)%4]||now.conflicts[k][(k+2)%4]||now.conflicts[k][(k+3)%4]){row=k;break;}}}
        if(cycle%157==0){bool compatible=true;for(int i=0;i<4;i++)for(int j=0;j<i;j++)if(i!=row&&j!=row&&now.conflicts[i][j])compatible=false;
            if(compatible){string cur;array<int,maxq> cnt{};array<uint64_t,4> state{};int nodes=1300;if(extend(now.w,row,cur,cnt,state,nodes)){now.replace(row,Word(cur));best=now;break;}}}
        string t=mutate(now.w[row]);if(t==now.w[row].s)continue; Word trial(t);
        array<int,4> v{};int delta=0;for(int j=0;j<4;++j)if(j!=row){v[j]=cost(trial,now.w[j]);delta+=v[j]-now.conflicts[row][j];}
        double temp=(0.1+0.9*(1-cycle/1300.0))*(0.35+min(5.0,0.15*best.total));
        if(delta>0&&generate_canonical<double,24>(rng)>=exp(-delta/temp))continue;
        now.total+=delta;now.w[row]=move(trial);for(int j=0;j<4;++j)now.conflicts[row][j]=now.conflicts[j][row]=v[j];
        if(now.total<best.total)best=now;
    }
    cout<<"{\"q\":"<<q<<",\"n\":"<<n<<",\"status\":\""<<(best.total?"UNKNOWN":"SAT")<<"\",\"bad_patterns\":"<<best.total<<",\"words\":[";
    for(int i=0;i<4;i++)cout<<(i?",\"":"\"")<<best.w[i].s<<'"';
    cout<<"],\"pair_lcs\":[";int index=0;
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){int l=lcs(best.w[i],best.w[j]);if(!best.total&&l>4)throw logic_error("invalid SAT");cout<<(index++?",":"")<<l;}
    cout<<"]}\n";
}
