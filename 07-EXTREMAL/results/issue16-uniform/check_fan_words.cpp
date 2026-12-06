// Independently stream the actual words and compute a strict match-chain length for every pair.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using namespace std;
static void check(bool ok,const char* msg) { if (!ok) throw runtime_error(msg); }
static uint32_t read32(istream& in) {
    unsigned char b[4];
    in.read(reinterpret_cast<char*>(b),4);
    check(bool(in),"truncated word");
    return uint32_t(b[0]) | (uint32_t(b[1])<<8) | (uint32_t(b[2])<<16) | (uint32_t(b[3])<<24);
}
struct Occurrences {
    uint8_t owners[4]{}, counts[4]{};
    uint8_t support=0;
    uint32_t positions[4][4]{};
};
int main(int argc,char** argv) {
    if (argc!=3) return 2;
    ifstream in(argv[1],ios::binary);
    ofstream matrix(argv[2]);
    char magic[4];in.read(magic,4);check(string(magic,4)=="FAN1","invalid file");
    auto k=read32(in),q=read32(in),n=read32(in);
    check(k>=3 && k<=216 && n>0 && q>0,"invalid header");
    vector<Occurrences> table(q);
    array<uint32_t,5> histogram{};
    matrix<<"first\tsecond\tlcs\n";
    for (uint32_t row=0;row<k;++row) {
        vector<array<uint32_t,4>> tails(row);
        for (auto& a:tails) a.fill(n);
        for (uint32_t p=0;p<n;++p) {
            auto x=read32(in);
            check(x<q,"out-of-range symbol");
            auto& o=table[x];
            for (int h=0;h<o.support && o.owners[h]!=row;++h) {
                auto& a=tails[o.owners[h]];
                // Descending positions prevent a second match using the same current occurrence.
                for (int j=o.counts[h]-1;j>=0;--j) {
                    uint32_t pos=o.positions[h][j];
                    auto it=lower_bound(a.begin(),a.end(),pos);
                    check(it!=a.end(),"a pair has a five-symbol common subsequence");
                    *it=pos;
                }
            }
            if (!o.support || o.owners[o.support-1]!=row) {
                check(o.support<4,"unexpected symbol support in this construction");
                o.owners[o.support++]=uint8_t(row);
            }
            int at=o.support-1;
            check(o.counts[at]<4,"multiplicity exceeds four");
            o.positions[at][o.counts[at]++]=p;
        }
        for (uint32_t i=0;i<row;++i) {
            auto size=count_if(tails[i].begin(),tails[i].end(),[&](auto v){return v<n;});
            ++histogram[size];matrix<<i<<'\t'<<row<<'\t'<<size<<'\n';
        }
    }
    check(in.peek()==char_traits<char>::eof(),"trailing data");
    check(none_of(table.begin(),table.end(),[](const auto& o){return o.support==0;}),"unused advertised symbol");
    matrix.close();check(bool(matrix),"matrix write failed");
    uint32_t pairs=0;for (auto v:histogram) pairs+=v;
    check(pairs==k*(k-1)/2,"incomplete pair count");
    cout<<"{\"k\":"<<k<<",\"q\":"<<q<<",\"n\":"<<n<<",\"pairs\":"<<pairs<<",\"histogram\":[";
    for (int i=0;i<=4;++i)cout<<(i?",":"")<<histogram[i];
    cout<<"]}\n";
}
