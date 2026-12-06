#include "rank_boxes.hpp"
#include <iostream>

using Words=std::array<std::string,3>;

int check(Words w,int q) {
    std::vector<std::array<int,3>> cols(q);
    for (int r=0;r<3;++r) for (char c:w[r]) ++cols.at(c-'0')[r];
    int n=0;
    for (int mask=0;mask<(1<<q);++mask) {
        Words p;
        for (int r=0;r<3;++r) for (char c:w[r])
            if (mask&(1<<(c-'0'))) p[r]+=c;
        if (!rank_boxes_possible(cols,p)) throw std::runtime_error("rejected witness projection");
        ++n;
    }
    return n;
}

int main() {
    Words six{"55551111222233334444","66664444333322221111","21321432143255556666"};
    for (auto& w:six) for (char& c:w) --c;
    std::string a,b,w;
    for (int i=0;i<7;++i) a+=std::string(4,char('0'+i));
    b=std::string(a.rbegin(),a.rend());
    for (int i=0;i<4;++i) for (int j=0;j<4;++j) w+=char('0'+3+i-j);
    int count=check(six,6)+check({a,b,w},7)
        +check({"66661111222233000044445555","77775555444433330022221111",
                "03214032154032540366667777"},8);
    if (rank_boxes_possible({{4,4,4},{4,4,4}},{})) throw std::runtime_error("missed diagonal collision");
    if (rank_boxes_possible({{4,4,4},{1,1,1}},{"00001","00001","10000"}))
        throw std::runtime_error("missed five-chain");
    std::cout<<"{\"verified_projections\":"<<count<<",\"rejected_controls\":2}\n";
}
