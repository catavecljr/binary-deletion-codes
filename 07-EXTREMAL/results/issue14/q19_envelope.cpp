// A hole is compulsory if no cut among the occurrences of a tile can give the
// rank point of another letter. Check ALL other letters' selected matches.
#define main ordinary_board_main
#include "q19_board.cpp"
#undef main
#include <map>
#include <set>

using Small=std::array<unsigned,9>;
constexpr Word full=(1u<<27)-1;
unsigned interval[8][8][8];

std::vector<Small> matrix_pool(int f,int g) {
    std::vector<Small> out; Small a{};
    auto rec=[&](auto &&self,int at)->void {
        if (at==f*g) {out.push_back(a);return;}
        int i=at/g,j=at%g;
        unsigned lo=0;
        if (i) lo=std::max(lo,a[at-g]);
        if (j) lo=std::max(lo,a[at-1]);
        if (i&&j) lo=std::max(lo,1+a[at-g-1]);
        for (unsigned r=lo;r<=unsigned(2-std::min(f-1-i,g-1-j));++r) {
            a[at]=r; self(self,at+1);
        }
    };
    rec(rec,0);
    return out;
}

using Cuts=std::array<unsigned,16>;
std::vector<Cuts> cut_masks(int f,int g,const std::vector<Small>& mats) {
    std::vector<Cuts> out;
    for (const auto &a:mats) {
        Cuts c{};
        for (int i=0;i<=f;++i) for (int j=0;j<=g;++j) {
            int low=i&&j ? 1+int(a[(i-1)*g+j-1]) : 0;
            int high=i<f&&j<g ? int(a[i*g+j])-1 : 2;
            for (int r=low;r<=high;++r) c[i*4+j]|=1u<<r;
        }
        out.push_back(c);
    }
    return out;
}

int generate(std::ostream &out) {
    for (int a=0;a<8;++a) for (int b=0;b<8;++b) for (int c=0;c<8;++c)
        for (int i=0;i<3;++i) for (int j=0;j<3;++j) for (int k=0;k<3;++k)
            if ((a>>i&1)&&(b>>j&1)&&(c>>k&1)) interval[a][b][c]|=1u<<(9*i+3*j+k);
    for (int f=1;f<=3;++f) for (int g=1;g<=3;++g) for (int h=1;h<=3;++h) {
        auto aa=matrix_pool(f,g),bb=matrix_pool(f,h),cc=matrix_pool(g,h);
        auto ca=cut_masks(f,g,aa),cb=cut_masks(f,h,bb),cz=cut_masks(g,h,cc);
        int minimum=28;
        std::set<std::pair<Word,Word>> pool;
        for (unsigned ax=0;ax<aa.size();++ax) for (unsigned by=0;by<bb.size();++by)
        for (unsigned czidx=0;czidx<cc.size();++czidx) {
            Word own=0;
            for (int i=0;i<f;++i) for (int j=0;j<g;++j) for (int k=0;k<h;++k)
                own|=1u<<(9*aa[ax][i*g+j]+3*bb[by][i*h+k]+cc[czidx][j*h+k]);
            minimum=std::min(minimum,pop(own));
            if (pop(own)>minimum+2) continue;
            Word feasible=own;
            for (int i=0;i<=f;++i) for (int j=0;j<=g;++j)
            for (int k=0;k<=h;++k) feasible|=interval[ca[ax][4*i+j]][cb[by][4*i+k]][cz[czidx][4*j+k]];
            Word holes=full^feasible;
            if (pop(holes)<=2) pool.emplace(own,holes);
        }
        int count=0;
        for (auto [x,y]:pool) if (pop(x)<=minimum+2) ++count;
        out<<f*100+g*10+h<<' '<<minimum<<' '<<count<<'\n';
        for (auto [x,y]:pool) if (pop(x)<=minimum+2) out<<x<<' '<<y<<'\n';
    }
    return 0;
}

int main(int argc,char **argv) {
    if (argc!=3) return 2;
    if (std::string(argv[1])=="emit") {std::ofstream out(argv[2]); if (!out) return 2; return generate(out);}
    std::stringstream spec(argv[2]); std::string token; std::vector<int> args;
    while (getline(spec,token,'_')) args.push_back(std::stoi(token));
    if (args.size()<3 || args.size()>5) return 2;
    int e=args.back();args.pop_back();int slack=args.back();args.pop_back();
    if (slack<0||slack>2||e<0||e>9) return 2;
    struct Kind {int type,price; std::vector<std::pair<Word,Word>> shapes;};
    std::vector<Kind> types; int type,price,n;
    std::ifstream in(argv[1]);if(!in)return 2;
    std::map<int,int> price_for;
    while (in>>type>>price>>n) {
        Kind kind{type,price,{}}; price_for[type]=price;
        for (int i=0;i<n;++i) {
            Word m,holes; if (!(in>>m>>holes)) return 2;
            kind.shapes.emplace_back(m,holes);
        }
        types.push_back(std::move(kind));
    }
    if (types.size()!=27) return 2;
    std::set<int> lengths;
    std::vector<Word> hole_sets{0};
    for (int i=0;i<27 && slack;++i) {
        hole_sets.push_back(1u<<i);
        for (int j=0;j<i && slack==2;++j) hole_sets.push_back((1u<<i)|(1u<<j));
    }
    std::uint64_t states=0;
    for (Word empty:hole_sets) {
        Solver solver; solver.marked=args;
        for (int m:args) solver.prices.push_back(price_for.at(m));
        int budget=slack-pop(empty);
        for (const auto &kind:types) {
            int v=kind.type, p=kind.price, x=v/100,y=v/10%10,z=v%10;
            bool marked=std::find(args.begin(),args.end(),v)!=args.end();
            std::set<Word> masks;
            for (auto [m,holes]:kind.shapes) {
                if ((holes&empty)!=holes || (m&empty)) continue;
                if (pop(m)-3*(x+y+z-6)<=budget || (marked && pop(m)-p<=budget)) masks.insert(m);
            }
            // Do not shrink masks here: an actual point removed from one tile
            // might be the only permitted occupant in another tile's envelope.
            for (Word m:masks) solver.buckets[top(m)].push_back({m,v,x,y,z,pop(m)-3*(x+y+z-6),p});
        }
        const auto &answers=solver.collect(full^empty,(1<<args.size())-1,e,budget);
        lengths.insert(answers.begin(),answers.end());
        states+=solver.memo.size();
    }
    std::cout<<"{\"marked\":[";
    for (unsigned i=0;i<args.size();++i) std::cout<<(i?",":"")<<'"'<<args[i]<<'"';
    std::cout<<"],\"slack\":"<<slack<<",\"e\":"<<e<<",\"length_pairs\":[";
    bool first=true;
    for (int p:lengths) {if(!first)std::cout<<',';first=false;std::cout<<'['<<p/32<<','<<p%32<<']';}
    std::cout<<"],\"states\":"<<states<<",\"declared_hole_sets\":"<<hole_sets.size()<<"}\n";
    return 0;
}
