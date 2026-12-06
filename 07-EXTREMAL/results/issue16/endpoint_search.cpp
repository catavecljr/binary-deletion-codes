// Exhaustive search over two-letter projections. See --help for the stream format.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using namespace std;
using Column = array<int, 3>;
using Words = array<string, 3>;
using Choice = array<uint8_t, 3>;
// At most four copies of each letter per row. After '9', the witness alphabet
// continues with ':', ';', ... in increasing ASCII order, i.e. char('0'+j).
constexpr int max_letters = 16;

int lcs(const string& a, const string& b) {
    array<int, 4*max_letters+1> dp{};
    for (char x : a) {
        int prev = 0;
        for (size_t j = 1; j <= b.size(); ++j) {
            int old = dp[j];
            dp[j] = x == b[j-1] ? prev + 1 : max(dp[j], dp[j-1]);
            prev = old;
        }
    }
    return dp[b.size()];
}

bool compatible(const Words& w) {
    return lcs(w[0], w[1]) <= 4 && lcs(w[0], w[2]) <= 4 && lcs(w[1], w[2]) <= 4;
}

// For each copy of the new symbol, store the number of old copies preceding it.
struct Binary {
    array<int, 4> before{};
    uint8_t reverse = 0;
};

struct Domains {
    vector<Binary> binary;
    vector<string> strings;
    map<string, uint8_t> ids;
    array<array<vector<uint8_t>, 5>, 5> buckets;
    array<array<bool, 251>, 251> allowed{};
    map<pair<Column, Column>, vector<Choice>> cache;

    Domains() {
        for (int a = 0; a <= 4; ++a) for (int b = 0; b <= 4; ++b) {
            string w = string(a, '0') + string(b, '1');
            do {
                Binary p;
                int count = 0, n = 0;
                for (char x : w) {
                    if (x == '0') ++count;
                    else p.before[n++] = count;
                }
                auto id = static_cast<uint8_t>(binary.size());
                ids.emplace(w, id);
                buckets[a][b].push_back(id);
                binary.push_back(p);
                strings.push_back(w);
            } while (next_permutation(w.begin(), w.end()));
        }
        if (strings.size() != allowed.size()) throw logic_error("binary universe size");
        for (size_t i = 0; i < strings.size(); ++i) {
            binary[i].reverse = ids.at(string(strings[i].rbegin(), strings[i].rend()));
            for (size_t j = 0; j < strings.size(); ++j)
                allowed[i][j] = lcs(strings[i], strings[j]) <= 4;
        }
    }

    const vector<Choice>& get(Column old, Column added) {
        auto [it, fresh] = cache.try_emplace({old, added});
        if (fresh) {
            const auto& left = buckets[old[0]][added[0]];
            const auto& mid = buckets[old[1]][added[1]];
            const auto& right = buckets[old[2]][added[2]];
            for (auto a : left) for (auto b : mid) if (allowed[a][b])
                for (auto c : right) if (allowed[a][c] && allowed[b][c])
                    it->second.push_back({a,b,c});
        }
        return it->second;
    }
};

string key(vector<Column> cols) {
    // Row and alphabet relabeling preserve feasibility.
    array<int,3> perm{0,1,2};
    string best;
    do {
        vector<string> labels;
        for (auto c : cols) {
            string s;
            for (int i : perm) s += char('0' + c[i]);
            labels.push_back(s);
        }
        sort(labels.begin(), labels.end());
        string joined;
        for (const auto& s : labels) joined += s;
        if (best.empty() || joined < best) best = joined;
    } while (next_permutation(perm.begin(), perm.end()));
    return best;
}

// Gaps 0..|word| are the slots around the old word. The intersection of the
// allowed gaps from every old symbol fixes the slot of each new copy exactly.
using Four = array<int,4>;
struct Gaps { array<Four,3> lo{}, hi{}; };
struct Constraint {
    const vector<Choice>* options;
    array<array<int,6>,3> pos{};
    int old;
    // old-old binary projections against each earlier constraint in this extension
    vector<Choice> earlier;
};

struct Search {
    Domains& domains;
    set<string>& impossible;
    vector<Column> cols;
    vector<int> order;
    vector<vector<int>> neighbors;
    vector<int> core;
    Words answer;
    uint64_t budget, nodes = 0;
    int depth = 0;
    bool exhausted = false, found = false, cached = false;
    bool plain;
    map<uint64_t, vector<uint16_t>> triangle_index;
    size_t stored_indices = 0;

    Search(Domains& d, set<string>& no, vector<Column> p, uint64_t limit, bool use_plain)
        : domains(d), impossible(no), cols(move(p)), budget(limit), plain(use_plain) {}

    void choose_order() {
        vector<int> todo;
        for (int a = 0; a < int(cols.size()); ++a) todo.push_back(a);
        int first = 0;
        size_t best = size_t(-1);
        for (int a : todo) for (int b : todo) if (a < b) {
            auto n = domains.get(cols[a],cols[b]).size();
            if (n < best) { best = n; first = a; }
        }
        order.push_back(first);
        neighbors.emplace_back();
        todo.erase(find(todo.begin(),todo.end(),first));
        while (!todo.empty()) {
            vector<size_t> winner;
            int next = todo.front();
            for (int b : todo) {
                vector<size_t> sizes;
                for (int a : order) sizes.push_back(domains.get(cols[a],cols[b]).size());
                sort(sizes.begin(),sizes.end());
                if (winner.empty() || sizes < winner) { winner = sizes; next = b; }
            }
            auto olds = order;
            stable_sort(olds.begin(),olds.end(),[&](int a,int b) {
                return domains.get(cols[a],cols[next]).size() < domains.get(cols[b],cols[next]).size();
            });
            neighbors.push_back(move(olds));
            order.push_back(next);
            todo.erase(find(todo.begin(),todo.end(),next));
        }
    }

    void extend(const Words& w, int d) {
        depth = max(depth,d);
        if (d == int(cols.size())) { found = true; answer = w; return; }
        int added = order[d];
        vector<Constraint> constraints;
        for (int a : neighbors[d]) {
            Constraint c{&domains.get(cols[a],cols[added]), {}, a, {}};
            for (int row=0; row<3; ++row) {
                int k=0;
                c.pos[row][k++] = -1;
                for (int j=0; j<int(w[row].size()); ++j)
                    if (w[row][j] == char('0'+a)) c.pos[row][k++] = j;
                c.pos[row][k] = int(w[row].size());
            }
            if (!plain) for (const auto& prev : constraints) {
                Choice edge;
                for (int row=0; row<3; ++row) {
                    string projected;
                    for (char ch : w[row]) {
                        if (ch == char('0'+prev.old)) projected += '0';
                        if (ch == char('0'+a)) projected += '1';
                    }
                    edge[row] = domains.ids.at(projected);
                }
                c.earlier.push_back(edge);
            }
            constraints.push_back(c);
        }
        Gaps initial;
        for (int row=0; row<3; ++row) initial.hi[row].fill(int(w[row].size()));
        vector<Choice> selected(constraints.size());
        assign(w,d,constraints,0,initial,selected);
    }

    // ab fixes the old order in each row. ax and bx determine the gap of each
    // x: its two before-counts must be exactly those of a prefix of ab.
    bool triangle_ok(Choice ab, Choice ax, Choice bx) const {
        Words w;
        for (int r=0; r<3; ++r) {
            const auto& old = domains.strings[ab[r]];
            const auto& left = domains.strings[ax[r]];
            const auto& ac = domains.binary[ax[r]].before;
            const auto& bc = domains.binary[bx[r]].before;
            int n = int(count(left.begin(),left.end(),'1'));
            int gap = 0, zeros = 0;
            for (int j=0; j<n; ++j) {
                int next = ac[j]+bc[j]; // both arrays nondecreasing
                while (gap<next) {
                    zeros += old[gap]=='0';
                    w[r] += old[gap++];
                }
                if (zeros != ac[j]) return false;
                w[r] += '2';
            }
            w[r].append(old,gap,string::npos);
        }
        return compatible(w);
    }

    // Invert each two-edge assignment to all possible third-edge indices.
    // The six binary ids encode the multiplicities, hence also the uniquely
    // ordered bx domain. Bounded caches fall back to direct gap enumeration.
    const vector<uint16_t>* candidates(Choice ab, Choice ax, const vector<Choice>& options) {
        if (options.size()>1024) return nullptr;
        uint64_t id=0;
        for (auto x : ab) id=(id<<8)|x;
        for (auto x : ax) id=(id<<8)|x;
        auto it=triangle_index.find(id);
        if (it!=triangle_index.end()) return &it->second;
        if (triangle_index.size()>=200000 || stored_indices>=4000000) return nullptr;
        vector<uint16_t> valid;
        for (size_t j=0; j<options.size(); ++j)
            if (triangle_ok(ab,ax,options[j])) valid.push_back(static_cast<uint16_t>(j));
        stored_indices+=valid.size();
        return &triangle_index.emplace(id,move(valid)).first->second;
    }

    void assign(const Words& w, int d, const vector<Constraint>& cs, int i, const Gaps& g,
                vector<Choice>& selected) {
        int added = order[d];
        if (i == int(cs.size())) {
            Words next = w;
            for (int r=0; r<3; ++r) for (int j=cols[added][r]-1; j>=0; --j) {
                if (g.lo[r][j] != g.hi[r][j]) throw logic_error("undetermined gap");
                next[r].insert(g.lo[r][j],1,char('0'+added));
            }
            if (compatible(next)) extend(next,d+1);
            return;
        }
        const auto& c = cs[i];
        array<const vector<uint16_t>*,max_letters> filters{};
        const vector<uint16_t>* shortest=nullptr;
        if (!plain) for (int k=0; k<i; ++k) {
            filters[k]=candidates(c.earlier[k],selected[k],*c.options);
            if (filters[k] && (!shortest || filters[k]->size()<shortest->size()))
                shortest=filters[k];
            if (shortest && shortest->empty()) return;
        }
        size_t count=shortest ? shortest->size() : c.options->size();
        for (size_t j=0; j<count; ++j) {
            size_t idx=shortest ? (*shortest)[j] : j;
            bool included=true;
            for (int k=0; k<i; ++k) if (filters[k] && filters[k]!=shortest &&
                !binary_search(filters[k]->begin(),filters[k]->end(),idx)) {
                included=false;
                break;
            }
            if (!included) continue;
            const auto& t=(*c.options)[idx];
            if (budget && nodes == budget) { exhausted = true; return; }
            ++nodes;
            if (!plain && d == 1) {
                Choice rev;
                for (int r=0; r<3; ++r) rev[r] = domains.binary[t[r]].reverse;
                if (rev < t) continue; // simultaneous reversal of the three final words
            }
            Gaps next = g;
            bool ok = true;
            for (int r=0; ok && r<3; ++r) {
                const auto& before = domains.binary[t[r]].before;
                for (int j=0; j<cols[added][r]; ++j) {
                    int b = before[j];
                    next.lo[r][j] = max(g.lo[r][j],c.pos[r][b]+1);
                    next.hi[r][j] = min(g.hi[r][j],c.pos[r][b+1]);
                    if (next.lo[r][j] > next.hi[r][j]) { ok = false; break; }
                }
            }
            if (ok) {
                selected[i]=t;
                assign(w,d,cs,i+1,next,selected);
            }
            if (found || exhausted) return;
        }
    }

    void run() {
        // An absent restriction to a subset rules out the whole profile.
        if (!plain && !impossible.empty()) for (int mask=1; mask<(1<<cols.size()); ++mask) {
            vector<Column> subset;
            for (size_t i=0; i<cols.size(); ++i) if (mask & (1<<i)) subset.push_back(cols[i]);
            if (impossible.count(key(subset))) {
                for (size_t i=0; i<cols.size(); ++i) if (mask & (1<<i)) core.push_back(i);
                cached = true;
                return;
            }
        }
        choose_order();
        Words w;
        for (int r=0; r<3; ++r) w[r] = string(cols[order[0]][r],char('0'+order[0]));
        extend(w,1);
        if (!found && !exhausted) {
            // No branch reached depth+1. Reversal normalization only uses the
            // first pair and therefore also preserves existence of this prefix.
            core.assign(order.begin(), order.begin()+depth+1);
            sort(core.begin(), core.end());
            if (!plain) {
                vector<Column> sub;
                for (int i : core) sub.push_back(cols[i]);
                impossible.insert(key(sub));
            }
        }
    }
};

int main(int argc, char** argv) {
    if (argc==2 && string(argv[1])=="--help") {
        cout<<"endpoint_search [--plain] [node-budget, 0=unlimited]. Each stdin line is 1..16 "
              "three-digit columns (digits 0..4). UNSAT core is reusable input. SAT words and "
              "core_indices use zero-based input column indices. --plain disables the ternary "
              "index, cross-profile pruning and reversal normalization.\n";
        return 0;
    }
    try {
        uint64_t limit = 1000000;
        bool plain=false, has_limit=false;
        for (int i=1; i<argc; ++i) {
            string s = argv[i];
            if (s=="--plain" && !plain) { plain=true; continue; }
            if (has_limit || s.empty() || s.find_first_not_of("0123456789")!=string::npos)
                throw invalid_argument("invalid node budget");
            limit = stoull(s);
            has_limit=true;
        }
        Domains domains;
        set<string> impossible;
        string line;
        while (getline(cin,line)) {
            istringstream input(line);
            string token, profile;
            vector<Column> cols;
            while (input >> token) {
                if (token.size()!=3 || token.find_first_not_of("01234")!=string::npos)
                    throw invalid_argument("expected a three-digit column with digits 0..4");
                if (!profile.empty()) profile += ' ';
                profile += token;
                cols.push_back({token[0]-'0',token[1]-'0',token[2]-'0'});
            }
            if (cols.empty()) continue;
            if (cols.size()>max_letters) throw invalid_argument("profile has more than sixteen columns");
            Search s(domains,impossible,cols,limit,plain);
            s.run();
            cout<<"{\"profile\":\""<<profile<<"\",\"status\":\""
                <<(s.found?"SAT":s.exhausted?"UNKNOWN":"UNSAT")<<"\",\"nodes\":"<<s.nodes
                <<",\"max_depth\":"<<s.depth<<",\"cached\":"<<(s.cached?"true":"false")
                <<",\"plain\":"<<(plain?"true":"false");
            if (!s.core.empty()) {
                cout<<",\"core\":\"";
                for (size_t j=0; j<s.core.size(); ++j) {
                    if (j) cout<<' ';
                    for (int count : cols[s.core[j]]) cout<<count;
                }
                cout<<"\",\"core_indices\":[";
                for (size_t j=0; j<s.core.size(); ++j) {
                    if (j) cout<<',';
                    cout<<s.core[j];
                }
                cout<<']';
            }
            if (s.found) cout<<",\"words\":[\""<<s.answer[0]<<"\",\""<<s.answer[1]<<"\",\""<<s.answer[2]<<"\"]";
            cout<<"}"<<endl;
        }
    } catch (const exception& e) {
        cerr<<e.what()<<'\n';
        return 2;
    }
    return 0;
}
