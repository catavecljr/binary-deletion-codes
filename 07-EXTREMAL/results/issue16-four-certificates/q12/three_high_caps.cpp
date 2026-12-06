// Numeric private-face bounds for exactly three universally supported letters.
#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <set>
#include <string>
#include <vector>

using Triple=std::array<int,3>;
using Size=std::array<int,4>;

int benefit(int f) {
    int r=0;
    for (int level=1; level<=7; level+=2) r+=std::min(f,level);
    return r;
}

int rank(Triple t) {
    std::sort(t.begin(),t.end());
    int a=t[0],b=t[1],c=t[2];
    return a+b+c>8 ? a*b : std::max(b+2*a-2,(a*b*c+3)/4);
}

int cap(int f, const std::array<Triple,3>& cols) {
    Triple sums{};
    int ranks=0;
    int count11=0,count12=0;
    for (int t=0;t<3;t++) {
        const auto c=cols[t];
        sums[t]=c[0]+c[1]+c[2];
        ranks+=rank(c);
        count11+=sums[t]>=11;
        count12+=sums[t]>=12;
    }
    int bound=benefit(f);
    for (int mask=1;mask<8;mask++) {
        int s=0,k=0;
        for (int i=0;i<3;i++) if ((mask>>i)&1) {s+=sums[i]-8;k++;}
        bound=std::min(bound,benefit(f+k)-s);
    }
    for (int j=0;j<5;j++) {
        int n=(4-j)*(4-j);
        for (int s:sums) n-=std::max(0,s-8-j);
        if (n<0) return -1000;
        bound=std::min(bound,j*f+n);
    }
    if (count11>3||count12>1||ranks>64) return -1000;
    bound=std::min(bound,(64-ranks)/4);
    bound=std::min(bound,2*f+std::min(f,3-count11)+std::min(f,1-count12));
    return bound;
}

int main(int argc,char** argv) {
    if (argc<3||argc>5) {std::cerr<<"three_high_caps q n [shard parts]\n";return 2;}
    int q=std::stoi(argv[1]),n=std::stoi(argv[2]),shard=argc==5?std::stoi(argv[3]):0,parts=argc==5?std::stoi(argv[4]):1;
    if (q<3||q>25||n<5||shard<0||shard>=parts) return 2;
    std::array<Triple,64> rows;
    std::array<int,64> len{};
    std::array<std::array<int,6>,64> renaming{};
    for (int r=0;r<64;r++) {
        rows[r]={1+r/16,1+(r/4)%4,1+r%4};
        len[r]=rows[r][0]+rows[r][1]+rows[r][2];
        Triple p{0,1,2};int t=0;
        do {
            auto v=rows[r];
            renaming[r][t++]=16*(v[p[0]]-1)+4*(v[p[1]]-1)+v[p[2]]-1;
        } while(std::next_permutation(p.begin(),p.end()));
    }
    const int maxF=std::max(0,q-3-(n-12+3)/4);
    static int table[64][64][64][24];
    for (int a=0;a<64;a++) for (int b=a;b<64;b++) for (int c=b;c<64;c++) {
        std::array<Triple,3> cols;
        for (int j=0;j<3;j++) cols[j]={rows[a][j],rows[b][j],rows[c][j]};
        for (int f=0;f<=maxF;f++) table[a][b][c][f]=cap(f,cols);
    }
    long long canonical=0,highpass=0,potential=0,shapes=0;
    int maxPrivate=0;
    for(int i=0;i<4;i++) maxPrivate+=benefit((q-3)/4+(i<(q-3)%4));
    for (int a=0;a<64;a++) for (int b=a;b<64;b++) for (int c=b;c<64;c++) for (int d=c;d<64;d++) {
        Size r{a,b,c,d};
        bool keep=true;
        for (int p=1;p<6;p++) {
            Size x{};
            for (int i=0;i<4;i++)x[i]=renaming[r[i]][p];
            std::sort(x.begin(),x.end());
            if(x<r){keep=false;break;}
        }
        if (!keep)continue;
        if(canonical++%parts!=shard)continue;
        int total=len[a]+len[b]+len[c]+len[d];
        if (total+8*(q-3)+maxPrivate<4*n)continue;
        Size lens{len[a],len[b],len[c],len[d]};
        std::sort(lens.begin(),lens.end());
        if(lens[0]>10||lens[1]>11)continue;
        highpass++;
        const int* tab[4]={table[b][c][d],table[a][c][d],table[a][b][d],table[a][b][c]};
        Size mx{};
        for (int i=0;i<4;i++)mx[i]=q-3-(n-len[r[i]]+3)/4;
        bool any=false;
        for (int f0=0;f0<=mx[0];f0++)for (int f1=0;f1<=mx[1];f1++)
        for (int f2=0;f2<=mx[2];f2++)for (int f3=0;f3<=mx[3];f3++) {
            Size fs{f0,f1,f2,f3};
            if (f0+f1+f2+f3>q-3)continue;
            bool ordered=true;
            for (int i=1;i<4;i++)if(r[i]==r[i-1]&&fs[i]<fs[i-1])ordered=false;
            if(!ordered)continue;
            int room=8*(q-3)+total-4*n;
            for (int i=0;i<4;i++) room+=tab[i][fs[i]];
            if(room<0)continue;
            bool minimal=true;
            for(int j=1;j<6;j++){
                std::array<std::pair<int,int>,4> restored,original;
                for(int i=0;i<4;i++){restored[i]={renaming[r[i]][j],fs[i]};original[i]={r[i],fs[i]};}
                std::sort(restored.begin(),restored.end());
                Size h{};for(int i=0;i<4;i++)h[i]=restored[i].first;
                if(h==r&&restored<original){minimal=false;break;}
            }
            if(!minimal)continue;
            any=true;shapes++;
            for(int j=0;j<3;j++){for(int i=0;i<4;i++)std::cout<<rows[r[i]][j];std::cout<<' ';}
            for(int i=0;i<4;i++)std::cout<<fs[i]<<' ';
            std::cout<<room<<'\n';
        }
        potential+=any;
    }
    std::cerr<<"orbits="<<canonical<<" high_pass="<<highpass<<" viable_high="<<potential<<" shapes="<<shapes<<'\n';
}
