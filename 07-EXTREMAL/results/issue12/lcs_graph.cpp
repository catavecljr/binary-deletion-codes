// Independent forward graph: traverse the second word bit by bit and carry its LCS state.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <memory>
#include <openssl/evp.h>
#include <stdexcept>
#include <vector>

struct Instance {
    int n, threshold;
    std::vector<int> id, words;
    std::vector<unsigned char> row;
    unsigned symbols[2]{};
    int first = 0;
    uint64_t edges = 0;
    void visit(int prefix, int remaining, int ones, unsigned state) {
        if (((prefix+1) << remaining) - 1 <= first || ones > threshold ||
            n - remaining - ones > threshold || std::popcount(state) > threshold) return;
        if (remaining == 0) {
            int j = id[prefix];
            if (j < 0) throw std::runtime_error("weight mismatch");
            row[j / 8] |= 1u << (j % 8);
            ++edges;
            return;
        }
        for (int bit = 0; bit <= 1; ++bit) {
            unsigned x = state | symbols[bit];
            visit(2*prefix + bit, remaining-1, ones+bit, x & ~(x-((state<<1)|1u)));
        }
    }
};

int main() {
    const int n = 18, threshold = 10;
    Instance g{n,threshold};
    g.id.assign(1<<n, -1);
    for (int x = 0; x < (1<<n); ++x) {
        int ones = std::popcount(unsigned(x));
        if (std::max(ones,n-ones) > threshold) continue;
        g.id[x] = g.words.size();
        g.words.push_back(x);
    }
    g.row.resize((g.words.size()+7)/8);
    auto ctx = std::unique_ptr<EVP_MD_CTX, decltype(&EVP_MD_CTX_free)>(EVP_MD_CTX_new(), EVP_MD_CTX_free);
    if (!ctx || !EVP_DigestInit_ex(ctx.get(),EVP_sha256(),nullptr)) return 1;
    for (int x : g.words) {
        g.first = x;
        std::fill(g.row.begin(),g.row.end(),0);
        g.symbols[1] = 0;
        for (int j=0; j<n; ++j) g.symbols[1] |= ((x>>(n-1-j))&1u)<<j;
        g.symbols[0] = ((1u<<n)-1)^g.symbols[1];
        g.visit(0,n,0,0);
        if (!EVP_DigestUpdate(ctx.get(),g.row.data(),g.row.size())) return 1;
    }
    unsigned char digest[32];
    if (!EVP_DigestFinal_ex(ctx.get(),digest,nullptr)) return 1;
    std::cout << "vertices=" << g.words.size() << " edges=" << g.edges << " forward_sha256=";
    for (auto b : digest) std::cout << std::hex << std::setw(2) << std::setfill('0') << int(b);
    std::cout << '\n';
}
