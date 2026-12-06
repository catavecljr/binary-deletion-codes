// Exact four-word search for small alphabets. A capped run only certifies SAT.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;

struct Word {
    string text;
    array<uint32_t, 8> masks{};
    explicit Word(string value):text(move(value)) {
        for (size_t i=0; i<text.size(); ++i) masks.at(text[i]-'0') |= uint32_t(1)<<i;
    }
};

uint32_t step(uint32_t d, uint32_t positions) {
    uint32_t x=d|positions;
    return x & ~(x-((d<<1)|1u));
}

int lcs(const Word& a, const Word& b) {
    uint32_t d=0;
    for (char c : a.text) d=step(d,b.masks[c-'0']);
    return __builtin_popcount(d);
}

struct Search {
    int q,n;
    uint64_t first_limit=0, anchors=0, nodes=0, triangles=0;
    vector<Word> neighbors;
    array<string,4> answer;
    bool done=false,unknown=false;

    string normalized(const string& s) {
        array<char,8> by_letter{};
        char next='0';
        string out;
        for (char c: s) {
            if (!by_letter[c-'0']) by_letter[c-'0']=next++;
            out+=by_letter[c-'0'];
        }
        return out;
    }

    void append_neighbors(const Word& a, string& b, array<int,8>& used, uint32_t score) {
        ++nodes;
        if (int(b.size())==n) {
            neighbors.emplace_back(b);
            return;
        }
        for (int c=0;c<q;++c) if (used[c]<4) {
            uint32_t next=step(score,a.masks[c]);
            if (__builtin_popcount(next)>4) continue;
            ++used[c]; b+=char('0'+c);
            append_neighbors(a,b,used,next);
            --used[c]; b.pop_back();
        }
    }

    void test_anchor(const string& first) {
        ++anchors;
        Word a(first);
        neighbors.clear();
        string b;
        array<int,8> used{};
        append_neighbors(a,b,used,0);
        for (size_t i=0;i<neighbors.size();++i) {
            vector<size_t> next;
            for (size_t j=i+1;j<neighbors.size();++j)
                if (lcs(neighbors[i],neighbors[j])<=4) next.push_back(j);
            for (size_t j=0;j<next.size();++j) for (size_t k=j+1;k<next.size();++k) {
                ++triangles;
                if (lcs(neighbors[next[j]], neighbors[next[k]])<=4) {
                    answer={first,neighbors[i].text,neighbors[next[j]].text,neighbors[next[k]].text};
                    done=true;
                    return;
                }
            }
        }
        if (first_limit && anchors>=first_limit) unknown=true;
    }

    void enumerate(string& s, array<int,8>& used,int labels) {
        if (int(s.size())==n) {
            string rev(s.rbegin(),s.rend());
            if (s<=normalized(rev)) test_anchor(s);
            return;
        }
        for (int c=0;c<min(q,labels+1);++c) if (used[c]<4) {
            ++used[c]; s+=char('0'+c);
            enumerate(s,used,max(labels,c+1));
            --used[c]; s.pop_back();
            if (done||unknown) return;
        }
    }
};

int main(int argc, char** argv) {
    if (argc<3 || argc>5) throw invalid_argument("small_four Q N [max_first_words; 0=all] [explicit-first-word]");
    Search s{};
    s.q=stoi(argv[1]); s.n=stoi(argv[2]);
    if (s.q<2 || s.q>8 || s.n<=4 || s.n>31 || s.n>4*s.q) throw invalid_argument("q,n outside search range");
    if (argc>=4) s.first_limit=stoull(argv[3]);
    if (argc==5) {
        string initial=argv[4];
        if (int(initial.size())!=s.n) throw invalid_argument("length");
        for (char c:initial) if (c<'0'||c>='0'+s.q||count(initial.begin(),initial.end(),c)>4)
            throw invalid_argument("first word alphabet or multiplicity");
        s.test_anchor(initial);
        if (!s.done) s.unknown=true;
    } else {
        array<int,8> counts{};
        string w;
        s.enumerate(w,counts,0);
    }
    cout<<"{\"q\":"<<s.q<<",\"n\":"<<s.n<<",\"status\":\""<<(s.done?"SAT":s.unknown?"UNKNOWN":"UNSAT")
        <<"\",\"anchors\":"<<s.anchors<<",\"neighbor_nodes\":"<<s.nodes<<",\"triangle_checks\":"<<s.triangles;
    if (s.done) {
        cout<<",\"words\":[";
        for (int i=0;i<4;++i) cout<<(i?",\"":"\"")<<s.answer[i]<<'"';
        cout<<']';
    }
    cout<<"}\n";
}
