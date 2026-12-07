// Identify two labels in an archived 22-letter quartet, then delete two positions per row.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <vector>

using std::array;
using std::string;
using std::vector;

struct Word {
    string text;
    array<uint64_t,128> masks{};
    explicit Word(const string& s):text(s){
        for(size_t j=0;j<s.size();++j)masks.at(static_cast<unsigned char>(s[j]))|=uint64_t{1}<<j;
    }
};

bool compatible(const Word& a,const Word& b){
    uint64_t d=0;
    for(unsigned char c:a.text){
        auto x=b.masks[c]|d;d=x&~(x-((d<<1)|1));
    }
    return __builtin_popcountll(d)<=4;
}

int main(int argc,char** argv){
    if(argc!=2)return 2;
    array<string,4> seed;
    for(auto& row:seed)if(!(std::cin>>row)||row.size()!=58)return 2;
    std::set<char> alphabet;
    for(auto& row:seed)alphabet.insert(row.begin(),row.end());
    if(alphabet.size()!=22)return 2;
    int pairs=0,with_domains=0;
    for(char a:alphabet)for(char b:alphabet){
        if(a>=b)continue;
        ++pairs;
        array<vector<Word>,4> dom;
        bool possible=true;
        for(int r=0;r<4;++r){
            string merged=seed[r];std::replace(merged.begin(),merged.end(),b,a);
            if(std::count(merged.begin(),merged.end(),a)>6){possible=false;break;}
            std::set<string> distinct;
            for(int i=0;i<58;++i)for(int j=i+1;j<58;++j){
                string word=merged;word.erase(j,1);word.erase(i,1);
                if(std::count(word.begin(),word.end(),a)<=4)distinct.insert(word);
            }
            for(auto& w:distinct)dom[r].emplace_back(w);
        }
        if(!possible)continue;
        ++with_domains;
        array<int,4> order={0,1,2,3};
        std::stable_sort(order.begin(),order.end(),[&](int i,int j){return dom[i].size()<dom[j].size();});
        using Relation=vector<vector<unsigned char>>;
        array<array<Relation,4>,4> adj;
        for(int i=0;i<4&&possible;++i)for(int j=i+1;j<4&&possible;++j){
            int x=order[i],y=order[j];auto& m=adj[i][j];
            m.assign(dom[x].size(),vector<unsigned char>(dom[y].size()));
            bool edge=false;
            for(size_t u=0;u<dom[x].size();++u)for(size_t v=0;v<dom[y].size();++v){
                m[u][v]=compatible(dom[x][u],dom[y][v]);edge|=bool(m[u][v]);
            }
            possible=edge;
        }
        if(!possible)continue;
        array<size_t,4> pick{};
        auto search=[&](auto&& visit,int i)->bool{
            if(i==4)return true;
            for(size_t x=0;x<dom[order[i]].size();++x){
                bool ok=true;
                for(int j=0;j<i;++j)if(!adj[j][i][pick[j]][x]){ok=false;break;}
                if(ok){pick[i]=x;if(visit(visit,i+1))return true;}
            }
            return false;
        };
        if(!search(search,0))continue;
        array<string,4> output;
        for(int i=0;i<4;++i)output[order[i]]=dom[order[i]][pick[i]].text;
        std::ofstream file(argv[1]);if(!file)return 2;
        file<<"{\"words\":[";
        for(int i=0;i<4;++i)file<<(i?",":"")<<'"'<<output[i]<<'"';
        file<<"]}\n";
        std::cout<<"witness "<<a<<' '<<b<<'\n';return 0;
    }
    std::cout<<"tested_pairs="<<pairs<<" cap_admissible="<<with_domains<<" witnesses=0\n";
}
