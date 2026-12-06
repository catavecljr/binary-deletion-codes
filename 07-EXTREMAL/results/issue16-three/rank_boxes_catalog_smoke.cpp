#include "rank_boxes_catalog.hpp"
#include <iostream>

int main(int argc,char** argv) {
    if (argc!=2) return 2;
    RankBoxCatalog catalog(argv[1]);
    const auto* type=catalog.get({4,4,1});
    if (!type || type->at[5]-type->at[4]!=264)
        throw std::runtime_error("expected all 264 exact 441 paths");
    std::array<std::string,3> words{};
    for (int i=0;i<7;++i) words[0]+=std::string(4,char('0'+i));
    words[1]=std::string(words[0].rbegin(),words[0].rend());
    for (int i=0;i<4;++i) for (int j=0;j<4;++j) words[2]+=char('0'+3+i-j);
    std::array<int,3> perm{0,1,2};
    int n=0;
    do {
        std::vector<std::array<int,3>> cols(7);
        for (int r=0;r<3;++r) for (char c:words[perm[r]]) ++cols[c-'0'][r];
        for (int mask=0;mask<128;++mask) {
            std::array<std::string,3> p{};
            for (int r=0;r<3;++r) for (char c:words[perm[r]])
                if (mask&(1<<(c-'0'))) p[r]+=c;
            if (!rank_boxes_catalog_possible(cols,p,catalog))
                throw std::runtime_error("rejected actual projection");
            if (mask%16==0 && !rank_boxes_catalog_possible(cols,p,catalog,1))
                throw std::runtime_error("scan budget rejected actual projection");
            ++n;
        }
    } while (std::next_permutation(perm.begin(),perm.end()));
    std::cout<<"{\"all_projections\":"<<n<<",\"budgeted_controls\":48}\n";
}
