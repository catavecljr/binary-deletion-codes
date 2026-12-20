// Four-row orientation search for sorted column-type histograms. All old
// obstructions are supplied independently in the same format as lift_faces.cpp.
#define LIFT_FACES_NO_MAIN
#include "../issue16-four-middle/lift_faces.cpp"

struct Option {Quartet col;array<int,24> cost{};array<int,4> projection{};};
using Limits=array<int,28>;

struct Orient {
    Search& common;
    vector<Quartet> anchor,other,chosen;
    vector<vector<Option>> domains;
    vector<Limits> min_remaining,max_remaining;
    unordered_map<string,bool> archive_cache;
    set<vector<int>> survivors;
    int q,n,f=0,bytes=0;
    bool first;
    uint64_t leaves=0;
    Orient(Search& s,bool stop):common(s),q(s.q),n(s.n),first(stop){}

    Option make(const Quartet& c)const{
        Option o;o.col=c;
        for(int d=0;d<4;++d){int id=0,sum=0;
            for(int j=0;j<4;++j)if(j!=d){id=5*id+c[j];sum+=c[j];}
            o.projection[d]=id;
            o.cost[6*d]=common.ranks[id];
            for(int k=0;k<4;++k)o.cost[6*d+1+k]=max(0,sum-8-k);
            o.cost[6*d+5]=sum>=11;
        }
        return o;
    }
    static Limits vector_cost(const Option&o){Limits v{};copy(o.col.begin(),o.col.end(),v.begin());
        copy(o.cost.begin(),o.cost.end(),v.begin()+4);return v;}
    static Limits ceilings(int n){
        Limits v{};fill(v.begin(),v.begin()+4,n);const int cap[6]={64,16,9,4,1,3};
        for(int d=0;d<4;++d)copy(cap,cap+6,v.begin()+4+6*d);
        return v;
    }
    bool archive(int d) {
        vector<int> dense;
        for(const auto& c:chosen){int p=0;bool full=true;for(int i=0;i<4;++i)if(i!=d){p=5*p+c[i];full=full&&c[i]>0;}
            if(full)dense.push_back(p);}
        if(dense.size()<2)return false;
        sort(dense.begin(),dense.end());string key=Search::key(dense);
        auto it=archive_cache.find(key);
        if(it!=archive_cache.end())return it->second;
        bool bad=common.contains_core(dense);
        if(archive_cache.size()>=100000)archive_cache.clear();
        archive_cache.emplace(move(key),bad);return bad;
    }
    bool any_old(){for(int d=0;d<4;++d)if(archive(d))return true;return false;}

    bool possible_primary() const {
        // If the first dual has slack below 8, some face simultaneously fills
        // layers 1 and 2. Its five columns of total >=10 have types 244,244,
        // 344,344,444 and the same short row. Try all face/short-row choices.
        if(70*q+360-32*n>=8)return true;
        for(int omit=0;omit<4;++omit)for(int short_row=0;short_row<4;++short_row){
            if(short_row==omit)continue;
            int used[5]={};bool allowed=true;
            for(const auto& c:chosen){
                int total=0;
                for(int i=0;i<4;++i)if(i!=omit)total+=c[i];
                if(total<10)continue;
                int s=c[short_row];++used[s];
                if(s<2||used[s]>(s==4?1:2)){allowed=false;break;}
                for(int i=0;i<4;++i)if(i!=short_row&&i!=omit&&c[i]!=4)allowed=false;
                if(!allowed)break;
            }
            if(allowed)return true;
        }
        return false;
    }

    static bool allowed(const Quartet&c,const Quartet&sig){
        for(int d=0;d<4;++d)if(sig[d]!=-1){
            int how=0,t=12;for(int i=0;i<4;++i)if(i!=d){how+=c[i]==4;t=min(t,c[i]);}
            if(how==2 && t>=2 && c[sig[d]]!=t)return false;
        }
        return true;
    }

    // Relax all cross-column and cross-row constraints. For each omitted
    // row and exact remaining length retain the least possible cost in
    // each face resource independently. An empty suffix only fills zero.
    using Costs=array<int,6>;
    vector<array<array<Costs,41>,4>> cheap;
    void prepare_suffix(){
        cheap.resize(domains.size()+1);
        for(auto &level:cheap)for(auto &row:level)for(auto &v:row)v.fill(1000);
        for(int r=0;r<4;r++)cheap.back()[r][0].fill(0);
        for(int j=int(domains.size())-1;j>=0;j--)
            for(int r=0;r<4;r++){
                bool seen[5]={};
                for(auto &o:domains[j]){
                    int w=o.col[r];
                    // All three costs and layers are symmetric in the
                    // surviving triple. A fixed omitted digit fixes them.
                    if(seen[w])continue;
                    seen[w]=true;
                    for(int t=w;t<=40;t++)for(int k=0;k<6;k++){
                        int &v=cheap[j][r][t][k];
                        v=min(v,o.cost[6*r+k]+cheap[j+1][r][t-w][k]);
                    }
                }
            }
    }
    bool fits(int j,const Limits &v)const{
        for(int r=0;r<4;r++){
            if(v[r]<0 || v[r]>40)return false;
            for(int k=0;k<6;k++)if(cheap[j][r][v[r]][k]>v[4+6*r+k])return false;
        }
        return true;
    }
    bool depth(int pos,Limits residual){
        common.check_time();
        for(int i=0;i<28;++i)if(min_remaining[pos][i]>residual[i] || (i<4&&max_remaining[pos][i]<residual[i]))return false;
        if(pos==int(domains.size())){
            ++leaves;
            common.rows=chosen;
            if(any_old() || !common.small_subsets(4))return false;
            Quartet p={0,1,2,3};vector<int> best;
            do{vector<int> v;for(const auto& c:chosen)v.push_back(125*c[p[0]]+25*c[p[1]]+5*c[p[2]]+c[p[3]]);
                sort(v.begin(),v.end());if(best.empty()||v<best)best=move(v);
            }while(next_permutation(p.begin(),p.end()));
            if(survivors.insert(best).second){for(int z:best)cout<<z/125<<z/25%5<<z/5%5<<z%5<<' ';cout<<'\n'<<flush;}
            return first;
        }
        for(const Option& o:domains[pos]){
            if(pos && other[pos]==other[pos-1] && o.col<chosen.back())continue;
            auto v=vector_cost(o);Limits left=residual;bool ok=true;
            for(int i=0;i<28;++i){left[i]-=v[i];if(left[i]<min_remaining[pos+1][i]||(i<4&&left[i]>max_remaining[pos+1][i])){ok=false;break;}}
            if(!ok || !fits(pos+1,left))continue;
            if(any_of(chosen.begin(),chosen.end(),[&](const Quartet& a){return !common.compatible(a,o.col);}))continue;
            chosen.push_back(o.col);
            if(possible_primary() && depth(pos+1,left))return true;
            chosen.pop_back();
        }
        return false;
    }

    bool signature(const Quartet& sig){
        chosen=anchor;auto caps=ceilings(n);
        for(const Quartet&a:anchor){if(!allowed(a,sig))return false;
            auto v=vector_cost(make(a));for(int i=0;i<28;++i)caps[i]-=v[i];}
        if(any_old())return false;
        map<Quartet,vector<Option>> options;
        for(Quartet c:other)if(!options.count(c)){
            Quartet type=c;auto& dom=options[type];
            do{
                if(!allowed(c,sig) || any_of(anchor.begin(),anchor.end(),[&](const Quartet& a){return !common.compatible(a,c);}))continue;
                chosen.push_back(c);bool neg=any_old();chosen.pop_back();
                if(!neg)dom.push_back(make(c));
            }while(next_permutation(c.begin(),c.end()));
            if(dom.empty())return false;
        }
        sort(other.begin(),other.end(),[&](const Quartet&a,const Quartet&b){
            if(options[a].size()!=options[b].size())return options[a].size()<options[b].size();
            return a<b;});
        domains.clear();for(const auto& c:other)domains.push_back(options[c]);
        min_remaining.assign(other.size()+1,Limits{});max_remaining=min_remaining;
        for(int j=int(other.size())-1;j>=0;--j){
            Limits least,maxi{};least.fill(1000);
            for(const auto& o:domains[j]){auto v=vector_cost(o);for(int i=0;i<28;++i){least[i]=min(least[i],v[i]);maxi[i]=max(maxi[i],v[i]);}}
            for(int i=0;i<28;++i){min_remaining[j][i]=min_remaining[j+1][i]+least[i];max_remaining[j][i]=max_remaining[j+1][i]+maxi[i];}
        }
        prepare_suffix();
        return fits(0,caps) && depth(0,caps);
    }

    bool histogram(const string& line){
        anchor.clear();other.clear();istringstream input(line);string s;vector<int> losses;
        while(input>>s){
            if(s.size()!=4 || !is_sorted(s.begin(),s.end()))throw runtime_error("expected sorted 4-type");
            Quartet c={s[0]-'0',s[1]-'0',s[2]-'0',s[3]-'0'};
            if(c[0]==4)throw runtime_error("a universal column requires separate handling");
            if(c[1]==4)losses.push_back(c[0]);else other.push_back(c);
        }
        if(int(other.size()+losses.size())!=q || losses.size()>4)throw runtime_error("invalid histogram");
        sort(losses.begin(),losses.end());f=losses.size();
        Quartet labels={-1,-1,-1,-1};
        for(int i=0;i<f;++i){Quartet c={4,4,4,4};c[i]=losses[i];labels[i]=losses[i];anchor.push_back(c);}
        for(int i=0;i<f;++i)for(int j=0;j<i;++j)if(!common.compatible(anchor[i],anchor[j]))return false;
        set<Quartet> sigs;
        for(int m=0;m<(1<<(2*f));++m){
            Quartet sig={-1,-1,-1,-1};bool valid=true;
            for(int d=0;d<f;++d){sig[d]=(m>>(2*d))&3;if(sig[d]==d)valid=false;}
            if(!valid)continue;
            Quartet best=sig;Quartet p={0,1,2,3};
            do{bool fixes=true;for(int i=0;i<4;++i)if(labels[i]!=labels[p[i]])fixes=false;
                if(!fixes)continue;
                Quartet t={-1,-1,-1,-1};for(int i=0;i<4;++i)if(sig[p[i]]>=0)t[i]=find(p.begin(),p.end(),sig[p[i]])-p.begin();
                best=min(best,t);
            }while(next_permutation(p.begin(),p.end()));
            sigs.insert(best);
        }
        for(const auto& sig:sigs)if(signature(sig))return true;
        return false;
    }
};

int main(int argc,char**argv){
    if(argc<7 || argc>9){cerr<<"orient_types q n cores.txt sorted.txt part parts [seconds] [first]\n";return 2;}
    try{
        int q=stoi(argv[1]),n=stoi(argv[2]),part=stoi(argv[5]),parts=stoi(argv[6]);
        if(q<2||q>23||n<1||parts<1||part<0||part>=parts)throw runtime_error("parameters");
        Search common(q,n,argc>=8?stoi(argv[7]):0);common.read(argv[3]);
        Orient o(common,argc==9);ifstream f(argv[4]);if(!f)throw runtime_error("histogram file");
        int rows=0,done=0;string line;
        while(getline(f,line)){
            if(rows++%parts!=part)continue;
            if(common.seconds && chrono::duration_cast<chrono::seconds>(chrono::steady_clock::now()-common.start).count()>=common.seconds){
                cerr<<"completed histograms="<<done<<"\n";throw runtime_error("local time budget: incomplete");}
            if(o.histogram(line)){cerr<<"first surviving histogram="<<rows-1<<"\n";return 0;}
            ++done;
            cerr<<"completed "<<rows-1<<" "<<o.survivors.size()<<endl;
        }
        cerr<<"q="<<q<<" n="<<n<<" part="<<part<<" parts="<<parts<<" histograms="<<done
            <<" oriented_leaves="<<o.leaves<<" final_orbits="<<o.survivors.size()<<"\n";
        return 0;
    }catch(const exception&e){cerr<<e.what()<<'\n';return 3;}
}
