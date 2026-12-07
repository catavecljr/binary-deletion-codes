#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using Row = std::array<int,4>;
constexpr int radix=22, tuples=radix*radix*radix*radix;
constexpr std::array<int,11> three{0,0,0,11,14,16,20,22,26,29,31};
constexpr std::array<int,10> four{0,0,0,0,12,15,18,21,24,27};
// A byte contains the number of rows and the target alphabet for an exclusion.
int index(const Row& sums) {return ((sums[0]*radix+sums[1])*radix+sums[2])*radix+sums[3];}
int reason(Row sums,int s) {
    std::sort(sums.begin(),sums.end(),std::greater<int>());
    for(int k: {4,3}) {
        const int last=k==4?9:10;
        for(int q=std::max(s,k);q<=last;q++) {
            const int goal=(k==4?four[q]:three[q])+1,e=q-s;
            int total=0,maximum=0;
            for(int i=0;i<k;i++){
                int d=std::max(0,(goal-sums[i]+3)/4);
                total+=d;maximum=std::max(maximum,d);
            }
            if(total<=2*e && maximum<=e)return k*16+q;
        }
    }
    return 0;
}
int main(int argc,char** argv) {
    if(argc!=2)return 2;
    std::ofstream cert(argv[1],std::ios::binary);
    if(!cert)return 2;
    std::vector<unsigned char> tab(8*tuples);
    for(int s=1;s<=7;s++) {
        int m=std::min(21,4*s);
        for(int a=0;a<=m;a++)for(int b=0;b<=m;b++)for(int c=0;c<=m;c++)for(int d=0;d<=m;d++){
            Row r{a,b,c,d};tab[s*tuples+index(r)]=reason(r,s);
        }
    }
    std::array<long long,8> input{},excluded{},left{};
    std::string line;
    while(std::getline(std::cin,line)){
        if(line.size()!=34)throw std::runtime_error("source row width");
        Row cols[7]{},sums{};int high=0;
        for(int a=0;a<7;a++){
            if(a && line[5*a-1]!=' ')throw std::runtime_error("bad delimiter");
            for(int r=0;r<4;r++){
                int x=line[5*a+r]-'0';
                if(x<0||x>4)throw std::runtime_error("bad multiplicity");
                cols[a][r]=x;sums[r]+=x;
            }
            high+=*std::min_element(cols[a].begin(),cols[a].end())>0;
        }
        if(sums!=Row{21,21,21,21})throw std::runtime_error("bad source lengths");
        ++input[high];sums={};int previous=0,s=0;unsigned char result[2]{};
        for(int j=1;j<128;j++){
            int mask=j^(j>>1),change=previous^mask,a=__builtin_ctz(unsigned(change));
            int sign=(mask&change)?1:-1;s+=sign;previous=mask;
            for(int r=0;r<4;r++)sums[r]+=sign*cols[a][r];
            int why=tab[s*tuples+index(sums)];
            if(why){result[0]=static_cast<unsigned char>(mask);result[1]=static_cast<unsigned char>(why);break;}
        }
        cert.write(reinterpret_cast<const char*>(result),2);
        if(result[0])++excluded[high];else ++left[high];
    }
    if(!cert)return 3;
    std::cout<<"high,input,excluded,remaining\n";
    for(int h=0;h<8;h++)std::cout<<h<<','<<input[h]<<','<<excluded[h]<<','<<left[h]<<'\n';
}
