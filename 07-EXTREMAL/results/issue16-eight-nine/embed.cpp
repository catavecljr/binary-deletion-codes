// Inject each smaller frequency table into a larger one after one common row permutation.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Column=array<int,4>;
using Perm=array<int,4>;
struct Profile{int width=0;vector<Column> cols;vector<int> totals;};
Profile parse(const string& line){
    istringstream in(line);string v;Profile s;
    while(in>>v){
        if(!s.width)s.width=int(v.size());
        if(int(v.size())!=s.width || (s.width!=3&&s.width!=4) || v.find_first_not_of("01234")!=string::npos)
            throw runtime_error("invalid profile");
        Column c{};for(int j=0;j<s.width;++j)c[j]=v[j]-'0';s.cols.push_back(c);
    }
    s.totals.assign(s.width,0);for(auto c:s.cols)for(int i=0;i<s.width;++i)s.totals[i]+=c[i];
    if(s.cols.empty()||s.cols.size()>31)throw runtime_error("invalid width");
    return s;
}
vector<Profile> load(const string& fname){
    ifstream in(fname);if(!in)throw runtime_error("missing "+fname);
    vector<Profile> v;string s;while(getline(in,s))if(!s.empty())v.push_back(parse(s));return v;
}

struct Embedding {
    array<int,31> assigned{};
    array<unsigned,31> domains{};
    unsigned capacity[4][5]{};
    vector<Perm> permutations;
    vector<vector<int>> maximum;
    explicit Embedding(const Profile& big){
        if(big.width!=4)throw runtime_error("expected four target rows");
        for(size_t i=0;i<big.cols.size();++i)for(int r=0;r<4;++r)for(int c=0;c<=big.cols[i][r];++c)
            capacity[r][c]|=1u<<i;
        Perm p{0,1,2,3};do{permutations.push_back(p);}while(next_permutation(p.begin(),p.end()));
        // Maximum equal row length over every subset of a given alphabet size.
        // The four-word archives have equal row lengths.  A positive-size subset
        // certificate here skips whole cardinality classes before matching.
        if(big.cols.size()<=16){
            int q=big.cols.size();maximum.assign(q+1,vector<int>(2,0));
            Column sums{};unsigned old=0;int k=0;
            for(unsigned i=1;i<(1u<<q);++i){
                unsigned g=i^(i>>1),b=g^old;old=g;int j=__builtin_ctz(b),sign=(g&b)?1:-1;k+=sign;
                for(int r=0;r<4;++r)sums[r]+=sign*big.cols[j][r];
                auto s=sums;sort(s.begin(),s.end());
                maximum[k][0]=max(maximum[k][0],s[0]);maximum[k][1]=max(maximum[k][1],s[1]);
            }
        }
    }
    bool assign(unsigned left,unsigned spent){
        if(!left)return true;
        int best=-1,n=100;
        for(unsigned b=left;b;b&=b-1){
            int i=__builtin_ctz(b),allowed=__builtin_popcount(domains[i]&~spent);
            if(allowed<n){n=allowed;best=i;if(!n)return false;}
        }
        for(unsigned v=domains[best]&~spent;v;v&=v-1){
            unsigned bit=v&-v;assigned[best]=__builtin_ctz(bit);
            if(assign(left^(1u<<best),spent|bit))return true;
        }
        return false;
    }
    bool one(const Profile& small,const Profile& target,Perm& match){
        size_t n=small.cols.size();if(n>target.cols.size())return false;
        if(!maximum.empty() && *min_element(small.totals.begin(),small.totals.end())>maximum[n][small.width==3])return false;
        for(const Perm& p:permutations){
            bool fail=false;unsigned total=0;
            for(size_t i=0;i<n;++i){
                Column c=small.cols[i];
                unsigned v=capacity[p[0]][c[0]]&capacity[p[1]][c[1]]&capacity[p[2]][c[2]];
                if(small.width==4)v&=capacity[p[3]][c[3]];
                if(!v){fail=true;break;}
                total|=v;domains[i]=v;
            }
            if(!fail && __builtin_popcount(total)>=int(n) && assign((1u<<n)-1,0)){match=p;return true;}
        }
        return false;
    }
};
int main(int argc,char**argv){
    if(argc!=4){cerr<<"embed_all cores.txt tables.txt first|all\n";return 2;}
    try{
        auto cores=load(argv[1]),tables=load(argv[2]);bool first=string(argv[3])=="first";
        int excluded=0;unsigned long long matches=0;
        for(size_t i=0;i<tables.size();++i){
            Embedding check(tables[i]);bool hit=false;
            for(size_t j=0;j<cores.size();++j){
                Perm p{};auto& core=cores[j];if(!check.one(core,tables[i],p))continue;
                cout<<i<<' '<<j<<' ';for(int r=0;r<core.width;++r)cout<<p[r];
                for(size_t c=0;c<core.cols.size();++c)cout<<' '<<check.assigned[c];
                cout<<'\n';hit=true;++matches;if(first)break;
            }
            excluded+=hit;
        }
        cerr<<"tables="<<tables.size()<<" cores="<<cores.size()<<" covered="<<excluded<<" matches="<<matches<<'\n';
    }catch(const exception& e){cerr<<e.what()<<'\n';return 3;}
}
