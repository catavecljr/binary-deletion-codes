// Build all forward rows from distinct deletion outputs. Check K4 by its least vertex.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <memory>
#include <openssl/evp.h>
#include <stdexcept>
#include <vector>
using Bits = uint64_t;

void outputs(int word, int n, int pos, int remaining, int prefix,
             std::vector<uint16_t>& ball) {
    if (!remaining) {
        ball.push_back(prefix);
        return;
    }
    int used = 0;
    for (int i = pos; i <= n - remaining && used != 3; ++i) {
        int bit = (word >> (n - i - 1)) & 1;
        if ((used >> bit) & 1) continue;
        used |= 1 << bit;
        outputs(word, n, i + 1, remaining - 1, 2 * prefix + bit, ball);
    }
}

int main(int argc, char** argv) {
    if (argc != 4) throw std::runtime_error("usage: binary_shards n first_root past_last_root");
    const int n = std::stoi(argv[1]), first = std::stoi(argv[2]), stop = std::stoi(argv[3]);
    if ((n != 16 && n != 18) || first < 0 || stop <= first)
        throw std::runtime_error("invalid instance or interval");
    const int retained = n / 2 + 2;
    std::vector<int> words, freq(1 << retained);
    std::vector<std::vector<uint16_t>> balls;
    for (int x = 0; x < (1 << n); ++x) {
        int w = std::popcount(unsigned(x));
        if (w >= retained || n - w >= retained) continue;
        words.push_back(x);
        balls.emplace_back();
        outputs(x, n, 0, retained, 0, balls.back());
        for (int key : balls.back()) ++freq[key];
    }
    for (auto& ball : balls)
        std::sort(ball.begin(), ball.end(), [&](int a, int b){ return freq[a] > freq[b]; });
    const int count = int(words.size()), width = (count + 63) / 64;
    if (first >= count) throw std::runtime_error("empty root interval");
    std::vector<Bits> graph(size_t(count) * width);
    std::vector<std::vector<uint16_t>> active(count);
    auto row = [&](int i){ return graph.data() + size_t(i) * width; };
    uint64_t edges = 0;
    for (int tile = 0; tile < width; ++tile) {
        int base = tile * 64, end = std::min(count, base + 64);
        std::vector<Bits> postings(1 << retained);
        for (int j = base; j < end; ++j)
            for (int key : balls[j]) postings[key] |= Bits(1) << (j - base);
        const Bits valid = ~Bits(0) >> (64 - (end - base));
        for (int i = 0; i < end - 1; ++i) {
            Bits neighbors = valid;
            if (i >= base) neighbors &= ~Bits(0) << (i - base + 1);
            for (int key : balls[i]) {
                neighbors &= ~postings[key];
                if (!neighbors) break;
            }
            if (neighbors) {
                row(i)[tile] = neighbors;
                active[i].push_back(tile);
                edges += std::popcount(neighbors);
            }
        }
    }
    std::array<unsigned char,32> digest{};
    auto ctx = std::unique_ptr<EVP_MD_CTX, decltype(&EVP_MD_CTX_free)>(EVP_MD_CTX_new(), EVP_MD_CTX_free);
    if (!ctx || EVP_DigestInit_ex(ctx.get(), EVP_sha256(), nullptr) != 1) return 1;
    static_assert(std::endian::native == std::endian::little);
    for (int i = 0; i < count; ++i)
        if (EVP_DigestUpdate(ctx.get(), row(i), (count + 7) / 8) != 1) return 1;
    if (EVP_DigestFinal_ex(ctx.get(), digest.data(), nullptr) != 1) return 1;
    std::cout << "vertices=" << count << " edges=" << edges << " forward_sha256=";
    for (auto b : digest) std::cout << std::hex << std::setw(2) << std::setfill('0') << int(b);
    std::cout << std::dec << std::endl;
    std::vector<std::pair<int,Bits>> common;
    for (int start = first; start < std::min(stop, count); start += 1024) {
        uint64_t triangles = 0;
        int end = std::min({start + 1024, stop, count});
        for (int i = start; i < end; ++i) {
            for (int block : active[i]) {
                for (Bits js = row(i)[block]; js; js &= js - 1) {
                    int j = 64 * block + std::countr_zero(js);
                    common.clear();
                    const auto& scan = active[i].size() < active[j].size() ? active[i] : active[j];
                    for (int t : scan) {
                        Bits mask = row(i)[t] & row(j)[t];
                        if (mask) {
                            common.emplace_back(t, mask);
                            triangles += std::popcount(mask);
                        }
                    }
                    for (size_t k = 0; k < common.size(); ++k) {
                        auto [t,mask] = common[k];
                        for (Bits cs = mask; cs; cs &= cs - 1) {
                            int c = 64*t + std::countr_zero(cs);
                            for (size_t p = k; p < common.size(); ++p) {
                                auto [u,tail] = common[p];
                                if (Bits ds = row(c)[u] & tail) {
                                    std::cout << "K4 " << words[i] << ' ' << words[j] << ' '
                                              << words[c] << ' ' << words[64*u+std::countr_zero(ds)]
                                              << std::endl;
                                    return 2;
                                }
                            }
                        }
                    }
                }
            }
        }
        std::cout << "roots=[" << start << ',' << end << ") triangles=" << triangles
                  << " four_cliques=0" << std::endl;
    }
}
