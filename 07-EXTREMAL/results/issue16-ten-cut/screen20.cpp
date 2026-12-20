// One witness per rejected table. Independently enumerate seven-bit masks
// and the 7+7 subset convolution, and require identical decisions.
#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <string>
using namespace std;
using Row=array<int,4>;
using Seven=array<int,7>;
int main(int argc,char** argv){
    assert(argc==4);
    ifstream in(argv[1]); ofstream cut(argv[2]),live(argv[3]);
    assert(in && cut && live);
    vector<Seven> choices;
    array<vector<int>,8> half;
    for(int i=0;i<128;i++)half[__builtin_popcount(i)].push_back(i);
    for(int m=0;m<(1<<14);m++)if(__builtin_popcount(m)==7){
        Seven s{}; int k=0;
        for(int i=0;i<14;i++)if(m>>i&1)s[k++]=i;
        choices.push_back(s);
    }
    assert(choices.size()==3432);
    // For each lexicographically ordered tuple containing zero, try
    // the tuple then its complement, using explicit four-row sums.
    sort(choices.begin(),choices.end());
    vector<Seven> paired;
    for(const Seven& s:choices)if(s[0]==0){
        Seven other{}; int m=0;
        for(int i=0;i<14;i++)if(!binary_search(s.begin(),s.end(),i))other[m++]=i;
        assert(m==7);
        paired.push_back(s);
        paired.push_back(other);
    }
    assert(paired.size()==choices.size());
    choices.swap(paired);
    string line; int n=0,hit=0;
    while(getline(in,line)){
        assert(line.size()==69);
        array<Row,14> cols{};
        uint32_t packed[14]={};
        for(int i=0;i<14;i++)for(int j=0;j<4;j++){
            int d=line[5*i+j]-'0';
            assert(0<=d && d<=4);
            cols[i][j]=d;
            packed[i]|=uint32_t(d)<<(8*j);
        }
        bool found=false;
        for(const auto& s:choices){
            Row sum{};
            for(int i:s)for(int j=0;j<4;j++)sum[j]+=cols[i][j];
            if(sum[0]>=21 && sum[1]>=21 && sum[2]>=21 && sum[3]>=21){
                cut<<n;
                for(int i:s)cut<<'\t'<<i;
                for(int v:sum)cut<<'\t'<<v;
                cut<<'\n';found=true;hit++;break;
            }
        }
        // Each byte holds a sum <=28. Adding 107 sets the high bit
        // precisely for a sum >=21 and cannot carry into the next byte.
        uint32_t a[128]={},b[128]={};
        for(int m=1;m<128;m++){
            int j=__builtin_ctz(m);
            a[m]=a[m&(m-1)]+packed[j];
            b[m]=b[m&(m-1)]+packed[j+7];
        }
        bool check=false;
        for(int k=0;k<=7&&!check;k++)for(int u:half[k]){
            for(int v:half[7-k])if(((a[u]+b[v]+0x6b6b6b6bu)&0x80808080u)==0x80808080u){
                check=true;break;
            }
            if(check)break;
        }
        assert(found==check);
        if(!found)live<<n<<'\n';
        n++;
    }
    cut.close();live.close();
    assert(!cut.fail()&&!live.fail()&&in.eof()&&n>0);
    cout<<n<<" "<<hit<<" "<<n-hit<<"\n";
}
