// Enumerate every one-symbol increment in each row of a set of actual base spectra.
#define LIFT_FACES_NO_MAIN
#include "../issue16-four-middle/lift_faces.cpp"

vector<Quartet> canonical_four(const vector<Quartet>& tab) {
    Quartet pm={0,1,2,3};vector<Quartet> best;
    do{
        vector<Quartet> t;
        for(auto c:tab)t.push_back({c[pm[0]],c[pm[1]],c[pm[2]],c[pm[3]]});
        sort(t.begin(),t.end());
        if(best.empty()||t<best)best=move(t);
    }while(next_permutation(pm.begin(),pm.end()));
    return best;
}

int main(int argc,char** argv) {
    if(argc!=6){cerr<<"extend_spectra q n min_high base_tables old_cores\n";return 2;}
    int q=stoi(argv[1]),n=stoi(argv[2]),min_high=stoi(argv[3]);
    Search check(q,n,0);check.read(argv[5]);
    ifstream input(argv[4]);if(!input)return 2;
    set<vector<Quartet>> all;
    string line;uint64_t expanded=0;
    while(getline(input,line)){
        vector<Quartet> c;istringstream tokens(line);string r;
        while(tokens>>r){if(r.size()!=4)return 2;c.push_back({r[0]-'0',r[1]-'0',r[2]-'0',r[3]-'0'});}
        if(int(c.size())!=q)return 2;
        for(int i=0;i<4;i++){
            int sum=0;for(auto v:c)sum+=v[i];if(sum!=n-1)return 2;
        }
        auto next=[&](auto&& visit,int i)->void{
            if(i==4){
                expanded++;int hi=0;
                for(auto a:c)hi+=*min_element(a.begin(),a.end())>0;
                if(hi<min_high)return;
                all.insert(canonical_four(c));return;
            }
            set<Quartet> options;
            for(int j=0;j<q;j++)if(c[j][i]<4&&options.insert(c[j]).second){
                c[j][i]++;visit(visit,i+1);c[j][i]--;
            }
        };
        next(next,0);
    }
    int local=0,known=0,retained=0;
    for(const auto& table:all){
        check.rows=table;bool ok=true;vector<vector<int>> faces;
        for(int d=0;d<4;d++){
            Triple rr{};int h=0;
            for(int i=0;i<4;i++)if(i!=d)rr[h++]=i;
            auto v=check.face(rr);int cost=0,hi=0;array<int,4> layer{};
            for(int x:v){
                cost+=check.ranks[x];int s=x/25+(x/5)%5+x%5;
                for(int level=0;level<4;level++)layer[level]+=max(0,s-8-level);
                hi+=s>=11;
            }
            if(cost>64||hi>3)ok=false;
            for(int level=0;level<4;level++)if(layer[level]>(4-level)*(4-level))ok=false;
            faces.push_back(move(v));
        }
        if(!ok)continue;
        local++;
        for(int i=0;i<q&&ok;i++)for(int j=0;j<i&&ok;j++)ok=check.compatible(table[i],table[j]);
        for(auto& v:faces)if(ok&&check.contains_core(v))ok=false;
        if(!ok)continue;
        known++;
        if(q<=14&&!check.small_subsets(4))continue;
        for(int j=0;j<q;j++){if(j)cout<<' ';for(int v:table[j])cout<<v;}
        cout<<'\n';retained++;
    }
    cerr<<"branches="<<expanded<<" high_orbits="<<all.size()<<" layers="<<local<<" known="<<known<<" kept="<<retained<<'\n';
}
