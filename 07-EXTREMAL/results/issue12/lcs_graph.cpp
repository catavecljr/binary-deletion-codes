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
    std::vector<std::vector<int>> forward;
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
            forward[id[first]].push_back(j);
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
    g.forward.resize(g.words.size());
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
    std::cout << std::dec << std::endl;

    // Reorient by increasing degree, breaking ties by vertex number. Every K4
    // has one least pair in this order. Its two later members must be adjacent.
    const int count = g.words.size();
    std::vector<int> degree(count);
    for (int u=0; u<count; ++u) {
        degree[u] += g.forward[u].size();
        for (int v : g.forward[u]) ++degree[v];
    }
    std::vector<std::vector<int>> later(count);
    for (int u=0; u<count; ++u)
        for (int v : g.forward[u]) {
            if (degree[u]<=degree[v]) later[u].push_back(v);
            else later[v].push_back(u);
        }
    std::vector<int> mark(count,-1), shared;
    uint64_t triangles = 0;
    for (int u=0; u<count; ++u) {
        for (int v : later[u]) mark[v]=u;
        for (int v : later[u]) {
            shared.clear();
            for (int w : later[v]) if (mark[w]==u) shared.push_back(w);
            triangles += shared.size();
            for (size_t i=0; i<shared.size(); ++i)
                for (size_t j=0; j<i; ++j) {
                    int a=std::min(shared[i],shared[j]), b=std::max(shared[i],shared[j]);
                    if (std::binary_search(g.forward[a].begin(),g.forward[a].end(),b)) {
                        std::cout << "K4 words: " << g.words[u] << ' ' << g.words[v] << ' '
                                  << g.words[a] << ' ' << g.words[b] << '\n';
                        return 2;
                    }
                }
        }
    }
    std::cout << "triangles=" << triangles << " four_cliques=0\n";
}
