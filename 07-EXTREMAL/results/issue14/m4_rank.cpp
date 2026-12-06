// Enumerate the endpoint-rank matrix relaxation for sorted positive types at m=4.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <vector>

using Matrix = std::array<int, 16>;
using Mask = std::uint16_t;
constexpr int m = 4;

void extend(int rows, int cols, int pos, Matrix &a, std::vector<Matrix> &out) {
    if (pos == rows * cols) {
        out.push_back(a);
        return;
    }
    int i = pos / cols, j = pos % cols, lower = 0;
    if (i) lower = std::max(lower, a[pos-cols]);
    if (j) lower = std::max(lower, a[pos-1]);
    if (i && j) lower = std::max(lower, 1+a[pos-cols-1]);
    int upper = m-1 - std::min(rows-1-i, cols-1-j);
    for (int x = lower; x <= upper; ++x) {
        a[pos] = x;
        extend(rows, cols, pos+1, a, out);
    }
}

std::vector<Matrix> matrices(int rows, int cols) {
    std::vector<Matrix> out;
    Matrix a{};
    extend(rows, cols, 0, a, out);
    return out;
}

Matrix reverse_complement(Matrix a, int n) {
    std::reverse(a.begin(), a.begin()+n);
    for (int i = 0; i < n; ++i) a[i] = m-1-a[i];
    return a;
}

// Reversing all occurrence orders and complementing all three rank coordinates
// permutes matrix triples, preserving their image size. For a square A we can
// also exchange the first two words (transpose A and exchange B and C).
std::vector<Matrix> orbit(const Matrix &a, int f, int g) {
    std::vector<Matrix> images{a, reverse_complement(a,f*g)};
    if (f == g) {
        Matrix t=a;
        for (int i=0;i<f;++i) for (int j=0;j<g;++j) t[j*f+i]=a[i*g+j];
        images.push_back(t);
        images.push_back(reverse_complement(t,f*g));
    }
    std::sort(images.begin(),images.end());
    images.erase(std::unique(images.begin(),images.end()),images.end());
    return images;
}

// Rank C(j,k) partitions the (j,k) cells into four layers. Within each layer
// union all pairs (A(i,j),B(i,k)); its size contributes to the image exactly once.
struct Layers {
    std::vector<Mask> masks;
    std::vector<std::array<int,4>> ids;
    explicit Layers(const std::vector<Matrix> &all, int n) {
        std::map<Mask,int> index;
        for (const auto &c : all) {
            std::array<Mask,4> layers{};
            std::array<int,4> row{};
            for (int v=0;v<n;++v) layers[c[v]] |= Mask(1u<<v);
            for (int r=0;r<m;++r) {
                auto p=index.emplace(layers[r], static_cast<int>(index.size()));
                if (p.second) masks.push_back(layers[r]);
                row[r]=p.first->second;
            }
            ids.push_back(row);
        }
    }
};

unsigned direct_image(const Matrix &a,const Matrix &b,const Matrix &c,int f,int g,int h) {
    std::uint64_t bits=0;
    for (int i=0;i<f;++i) for (int j=0;j<g;++j) for (int k=0;k<h;++k)
        bits |= std::uint64_t(1) << (16*a[i*g+j]+4*b[i*h+k]+c[j*h+k]);
    return __builtin_popcountll(bits);
}

void print_matrix(const Matrix &a,int n) {
    std::cout << '[';
    for (int pos=0;pos<n;++pos) std::cout << (pos ? "," : "") << 1+a[pos];
    std::cout << ']';
}

int main(int argc,char **argv) {
    std::string type=argc==2 ? argv[1] : "";
    if (type.size()!=3 || type.find_first_not_of("1234")!=std::string::npos ||
        type[0]<type[1] || type[1]<type[2]) {
        std::cerr << "Usage: m4_rank 441|432|442|333|433|443|444\n"; return 2;
    }
    // Put the shortest index first, minimizing the number of (A,B) tables.
    int f=type[2]-'0',g=type[1]-'0',h=type[0]-'0';
    int required=m*(f+g+h-2*m);
    if (required<=0) return 2;
    auto aa=matrices(f,g), bb=matrices(f,h), cc=matrices(g,h);
    Layers layers(cc,g*h);
    std::vector<unsigned char> counts(layers.masks.size());
    int minimum=65;
    std::uint64_t minimizing=0, total=0;
    Matrix best_a{},best_b{},best_c{};
    int representatives=0;
    for (const auto &a : aa) {
        auto images=orbit(a,f,g);
        if (a!=images.front()) continue;
        ++representatives;
        for (const auto &b : bb) {
            std::array<Mask,16> pairs{};
            for (int i=0;i<f;++i) for (int j=0;j<g;++j) for (int k=0;k<h;++k)
                pairs[j*h+k] |= Mask(1u<<(4*a[i*g+j]+b[i*h+k]));
            // Split the 16-bit subset into two halves of at most eight cells.
            std::array<Mask,256> lo{},hi{};
            for (int s=1;s<(1<<std::min(8,g*h));++s)
                lo[s]=lo[s&(s-1)] | pairs[__builtin_ctz(unsigned(s))];
            for (int s=1;s<(1<<std::max(0,g*h-8));++s)
                hi[s]=hi[s&(s-1)] | pairs[8+__builtin_ctz(unsigned(s))];
            for (std::size_t r=0;r<counts.size();++r) {
                Mask t=layers.masks[r];
                counts[r]=__builtin_popcount(unsigned(lo[t&255] | hi[t>>8]));
            }
            for (std::size_t n=0;n<cc.size();++n) {
                const auto &id=layers.ids[n];
                int size=counts[id[0]]+counts[id[1]]+counts[id[2]]+counts[id[3]];
                if (size<minimum) {
                    minimum=size;
                    minimizing=0;
                    best_a=a; best_b=b; best_c=cc[n];
                }
                if (size==minimum) minimizing+=images.size();
            }
            total+=images.size()*cc.size();
        }
    }
    if (total!=std::uint64_t(aa.size())*bb.size()*cc.size() ||
        int(direct_image(best_a,best_b,best_c,f,g,h))!=minimum) return 3;
    std::cout << "{\"type\":\"" << type << "\",\"index_sizes\":["<<f<<','<<g<<','<<h
              <<"],\"matrix_counts\":["<<aa.size()<<','<<bb.size()<<','<<cc.size()
              <<"],\"first_matrix_orbits\":"<<representatives<<",\"triples\":"<<total
              <<",\"minimum\":"<<minimum<<",\"minimizers\":"<<minimizing
              <<",\"weight_target\":"<<required<<",\"witness_matrices\":[";
    print_matrix(best_a,f*g); std::cout<<','; print_matrix(best_b,f*h); std::cout<<',';
    print_matrix(best_c,g*h); std::cout<<"]}\n";
    return 0;
}
