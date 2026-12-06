// Bounded witness search. Output is JSONL. UNKNOWN has no exclusion meaning.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <random>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Clock = chrono::steady_clock;
using Triple = array<string,3>;
constexpr int MaxQ = 12, MaxN = 37;
const string alphabet = "0123456789ab";
int q = 9, n = 29;
mt19937_64 rng;
Clock::time_point deadline;
int pick(int count) { return int(uniform_int_distribution<int>(0,count-1)(rng)); }

// Strings internally use small integer byte values.
string decode(const string& s) {
    string t;
    for (char c : s) {
        auto i = alphabet.find(c);
        if (i >= size_t(q)) throw invalid_argument("letter outside alphabet");
        t += char(i);
    }
    return t;
}
string encode(const string& s) {
    string t;
    for (unsigned char c : s) t += alphabet.at(c);
    return t;
}
struct Word {
    string s;
    array<int,MaxQ> freq{};
    array<uint64_t,MaxQ> mask{};
    array<array<uint8_t,MaxQ>,MaxN+1> next{};
    array<unsigned,MaxN+1> support{};
    explicit Word(string t = {}) : s(move(t)) {
        if (s.size() > MaxN) throw logic_error("word too long");
        for (int i=int(s.size())-1;i>=0;--i) {
            unsigned c = static_cast<unsigned char>(s[i]);
            ++freq.at(c);
            mask[c] |= uint64_t(1)<<i;
            next[i] = next[i+1];
            next[i][c] = uint8_t(i+1);
            support[i] = support[i+1] | (1u<<c);
        }
    }
};
int fast_lcs(const string& a, const Word& b) {
    uint64_t state = 0;
    for (unsigned char c : a) {
        uint64_t x = state | b.mask[c];
        state = x & ~(x - ((state<<1)|1));
    }
    return __builtin_popcountll(state);
}
int standard_lcs(const string& a, const string& b) {
    array<int,MaxN+1> dp{};
    for (char c : a) {
        int prev = 0;
        for (size_t j=1;j<=b.size();++j) {
            int old = dp[j];
            dp[j] = c==b[j-1] ? prev+1 : max(dp[j],dp[j-1]);
            prev = old;
        }
    }
    return dp[b.size()];
}
// The earliest match on each side determines a unique recursion branch for
// every distinct common subsequence, even when it has many embeddings.
int patterns(const Word& a, const Word& b, int i, int j, int left) {
    unsigned letters = a.support[i] & b.support[j];
    if (left == 1) return __builtin_popcount(letters);
    int total = 0;
    while (letters) {
        int c = __builtin_ctz(letters);
        letters &= letters-1;
        total += patterns(a,b,a.next[i][c],b.next[j][c],left-1);
    }
    return total;
}
int bad(const Word& a, const Word& b) {
    return fast_lcs(a.s,b)<=4 ? 0 : patterns(a,b,0,0,5);
}
struct State {
    array<Word,3> w;
    array<int,3> conflict; // 01,12,20
    explicit State(const Triple& t) : w{Word(t[0]),Word(t[1]),Word(t[2])} {
        for (int i=0;i<3;++i) {
            if (int(w[i].s.size())!=n || *max_element(w[i].freq.begin(),w[i].freq.end())>4)
                throw invalid_argument("wrong length or multiplicity");
            conflict[i] = bad(w[i],w[(i+1)%3]);
        }
    }
    int count() const { return conflict[0]+conflict[1]+conflict[2]; }
};
bool verified(const State& p) {
    for (int i=0;i<3;++i) {
        if (int(p.w[i].s.size())!=n || *max_element(p.w[i].freq.begin(),p.w[i].freq.end())>4 ||
            standard_lcs(p.w[i].s,p.w[(i+1)%3].s)>4) return false;
    }
    return true;
}
void record(const string& status,uint64_t step,const State& s) {
    cout<<"{\"status\":\""<<status<<"\",\"iteration\":"<<step<<",\"q\":"<<q
        <<",\"n\":"<<n<<",\"common_length5\":"<<s.count()<<",\"words\":[";
    for(int i=0;i<3;i++) cout<<(i?",\"":"\"")<<encode(s.w[i].s)<<"\"";
    cout<<"],\"lcs_01_12_20\":[";
    for(int i=0;i<3;i++) cout<<(i?",":"")<<standard_lcs(s.w[i].s,s.w[(i+1)%3].s);
    cout<<"]}"<<endl;
}
// A greedy embedding in the second word gives the first successful five-
// letter pattern in cyclically rotated letter order. Used to direct edits.
bool sample_bad(const Word& a,const Word& b,int i,int j,int d,array<int,5>& where,int rotate) {
    if(d==5) return true;
    for(int k=0;k<q;k++) {
        int c=(rotate+k)%q, u=a.next[i][c],v=b.next[j][c];
        if(u && v && sample_bad(a,b,u,v,d+1,where,(rotate+5)%q)) {
            where[d]=u-1;return true;
        }
    }
    return false;
}
string mutate(const State& s,int row) {
    const Word& w=s.w[row];
    string t=w.s;
    int a=pick(n),b=pick(n),mode=pick(16);
    if (pick(3)==0) {
        int edge=pick(2)?row:(row+2)%3;
        if (s.conflict[edge]) {
            int other=(edge==row)?(row+1)%3:(row+2)%3;
            array<int,5> where{};
            if(sample_bad(w,s.w[other],0,0,0,where,pick(q))) a=where[pick(5)];
        }
    }
    if(mode<4) {
        int c=pick(q); if(w.freq[c]<4) t[a]=char(c);
    } else if(mode<8) {
        swap(t[a],t[b]);
    } else if(mode==8) {
        char x=t[a],y=t[b];
        for(char& c:t) { if(c==x)c=y;else if(c==y)c=x; }
    } else {
        int len=mode<14?1:min(n-a,2+pick(4));
        string part=t.substr(a,len);
        t.erase(a,len);
        t.insert(min(b,int(t.size())),part);
    }
    return t;
}

// Two frozen compatible rows: shorten the third to a feasible subsequence,
// then explore bounded single-letter insertions. Both tests are monotone.
bool grow(const string& u,const Word& a,const Word& b,int& budget,
          set<string>& seen,string& complete) {
    if (int(u.size())==n) {complete=u;return true;}
    if (!seen.insert(u).second) return false;
    array<int,MaxQ> freq{};
    for(unsigned char c:u) ++freq[c];
    vector<int> tries;
    for(int j=0;j<=int(u.size());++j)
        for(int c=0;c<q;++c) if(freq[c]<4 && (!j || u[j-1]!=c))
            tries.push_back(j*q+c);
    shuffle(tries.begin(),tries.end(),rng);
    for(int opt:tries) {
        if(budget<=0 || ((budget&1023)==0 && Clock::now()>=deadline)) return false;
        --budget;
        string v=u;
        v.insert(opt/q,1,char(opt%q));
        if(fast_lcs(v,a)<=4 && fast_lcs(v,b)<=4 && grow(v,a,b,budget,seen,complete))return true;
    }
    return false;
}
bool repair(State& s,int row,int cap) {
    int j=(row+1)%3,k=(row+2)%3;
    if(s.conflict[j])return false;
    const Word& b=s.w[j];const Word& c=s.w[k];
    string u=s.w[row].s;
    int extra=pick(4),cuts=0;
    while(cuts<7) {
        bool ok=fast_lcs(u,b)<=4 && fast_lcs(u,c)<=4;
        if(ok && extra--==0)break;
        int best=numeric_limits<int>::max(),ties=0;
        string chosen;
        for(int i=0;i<int(u.size());i++)if(!i||u[i]!=u[i-1]){
            string v=u;v.erase(i,1);Word w(v);
            int cost=bad(w,b)+bad(w,c);
            if(cost<best){best=cost;ties=0;}
            if(cost==best && pick(++ties)==0)chosen=move(v);
        }
        u=move(chosen);++cuts;
    }
    if(fast_lcs(u,b)>4 || fast_lcs(u,c)>4)return false;
    string complete;set<string> seen;
    if(!grow(u,b,c,cap,seen,complete))return false;
    s.w[row]=Word(complete);s.conflict.fill(0);
    return true;
}

vector<Triple> initial() {
    vector<Triple> initial9{
        {"66661111222888833000044445555","77775555444433330088822221111","03281403281540328540366667777"},
        {"66661111222233000088884445555","77775555844488433330022221111","03214803215480325480366667777"},
        {"66661118888222233000044445555","77775555444433330022228888111","03284032181854032540366667777"},
        {"66661111222233000044445558888","77778855558444433330022221111","03214032185403288540366667777"},
        {"86866681111222233000044445555","77775555444433330022221118661","03214032154032540366688887777"},
        {"66661111222233000044445558875","78887785555444433330022221111","03214032154032540366667777888"}
    };
    for(auto& t:initial9) {
        if(q==12){t[0]="9999"+t[0]+"bbbb";t[1]="aaaa"+t[1]+"9999";t[2]="bbbb"+t[2]+"aaaa";}
        for(auto& s:t)s=decode(s);
    }
    return initial9;
}
uint64_t number(const string& s) {
    if(s.empty()||s.find_first_not_of("0123456789")!=string::npos)
        throw invalid_argument("expected nonnegative integer");
    return stoull(s);
}
int main(int argc,char** argv) {
    try {
        uint64_t seed=1,iterations=1000000,seconds=120,repair_nodes=12000;
        Triple custom;bool supplied=false;
        for(int i=1;i<argc;i++){
            string arg=argv[i];
            if(arg=="--help"){
                cout<<"witness_search [--q 9|12] [--seed N] [--iterations N] [--seconds 1..86400] [--repair-nodes N] [--words U V W]\n";return 0;
            }
            if(arg=="--words" && i+3<argc){for(auto& s:custom)s=argv[++i];supplied=true;continue;}
            if(i+1==argc)throw invalid_argument("missing option value");
            auto v=number(argv[++i]);
            if(arg=="--q"){if(v!=9 && v!=12)throw invalid_argument("unsupported q");q=int(v);n=q==9?29:37;}
            else if(arg=="--seed")seed=v;
            else if(arg=="--iterations")iterations=v;
            else if(arg=="--seconds")seconds=v;
            else if(arg=="--repair-nodes")repair_nodes=v;
            else throw invalid_argument("unknown option");
        }
        if(seconds<1 || seconds>86400 || repair_nodes>10000000)throw invalid_argument("invalid bound");
        rng.seed(seed);deadline=Clock::now()+chrono::seconds(seconds);
        auto seeds=initial();if(supplied){for(string& s:custom)s=decode(s);seeds={custom};}
        vector<State> elite;
        for(const auto& t:seeds)elite.emplace_back(t);
        State best=*min_element(elite.begin(),elite.end(),[](auto& a,auto& b){return a.count()<b.count();}),cur=best;
        cout<<"{\"seed\":"<<seed<<",\"iterations\":"<<iterations<<",\"seconds\":"<<seconds
            <<",\"repair_nodes\":"<<repair_nodes<<"}"<<endl;
        uint64_t step=0;
        record("INITIAL",step,best);
        uniform_real_distribution<double> uniform(0,1);
        for(;step<iterations && best.count() && Clock::now()<deadline;++step){
            if(step%6000==0)cur=pick(3)?elite[pick(int(elite.size()))]:best;
            if(repair_nodes && step%700==0)for(int r=0;r<3;r++)if(repair(cur,r,int(repair_nodes))){best=cur;break;}
            if(!best.count())break;
            int row=pick(3),next=(row+1)%3,prev=(row+2)%3;
            string changed=mutate(cur,row);
            if(changed==cur.w[row].s)continue;
            Word v(move(changed));
            int x=bad(v,cur.w[next]),y=bad(v,cur.w[prev]);
            int delta=x+y-cur.conflict[row]-cur.conflict[prev];
            double temperature=.15+5.*(1.-double(step%1500)/1500);
            if(delta>0 && uniform(rng)>=exp(-delta/temperature))continue;
            cur.w[row]=move(v);cur.conflict[row]=x;cur.conflict[prev]=y;
            if(cur.count()<best.count()){
                best=cur;record("BEST",step,best);
                if(elite.size()<16)elite.push_back(best);else elite[seeds.size()+pick(int(elite.size()-seeds.size()))]=best;
            }
        }
        if(!best.count() && !verified(best))throw logic_error("dynamic-programming verifier disagrees");
        record(best.count()?"UNKNOWN":"SAT",step,best);
        return 0;
    }catch(const exception& e){cerr<<e.what()<<'\n';return 2;}
}
