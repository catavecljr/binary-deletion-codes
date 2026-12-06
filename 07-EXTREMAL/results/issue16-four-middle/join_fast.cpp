// Alternative face join. Index the admissible ternary profiles by a fixed pair
// of rows, then glue two faces only along their identical pair frequencies.
#define LIFT_FACES_NO_MAIN
#include "lift_faces.cpp"

struct Indexed {
    Search& s;
    unordered_map<string,vector<string>> by_pair;
    uint64_t attempts=0;
    explicit Indexed(Search& search):s(search){}

    static string pair_key(const string& face){
        string k=face;for(char& c:k)c=char(int(static_cast<unsigned char>(c))/5);return k;
    }
    void glue_groups(const string& v,int start){
        s.check_time();
        if(start==s.q){++attempts;s.finish();return;}
        int end=start+1;
        while(end<s.q && s.rows[start][0]==s.rows[end][0] && s.rows[start][1]==s.rows[end][1])++end;
        vector<int> choices;for(int i=start;i<end;++i)choices.push_back(int(static_cast<unsigned char>(v[i]))%5);
        do{
            bool ok=true;
            for(int i=start;i<end;++i){
                int val=choices[i-start];
                if(i>start && s.rows[i][2]==s.rows[i-1][2] && val<choices[i-start-1]){ok=false;break;}
                int at=(s.rows[i][0]>=s.lower2)+(s.rows[i][1]>=s.lower2)+(s.rows[i][2]>=s.lower2)+(val>=s.lower2);
                if(at<2 || max({s.rows[i][0],s.rows[i][1],s.rows[i][2],val})<s.lower1){ok=false;break;}
                s.rows[i][3]=val;
            }
            if(ok)glue_groups(v,end);
        }while(next_permutation(choices.begin(),choices.end()));
    }

    void run(){
        s.enumerate(0,0,s.n);
        for(const string& v:s.faces)by_pair[pair_key(v)].push_back(v);
        cerr<<"canonical triples="<<s.canonical_triples<<" cheap="<<s.cheap<<" good="<<s.good.size()
            <<" oriented="<<s.faces.size()<<" pair_groups="<<by_pair.size()<<'\n';
        for(const auto& base:s.good){
            for(int i=0;i<s.q;++i)s.rows[i]={base[i]/25,base[i]/5%5,base[i]%5,0};
            size_t count=size_t(-1);vector<int> best;Triple perm={0,1,2};string key;
            do{
                auto p=s.face(perm);auto k=pair_key(Search::key(p));
                size_t c=by_pair.at(k).size();if(c<count){count=c;best=move(p);key=move(k);}
            }while(next_permutation(perm.begin(),perm.end()));
            for(int i=0;i<s.q;++i)s.rows[i]={best[i]/25,best[i]/5%5,best[i]%5,0};
            for(const auto& target:by_pair.at(key))glue_groups(target,0);
        }
        for(const auto& v:s.result){for(int j=0;j<s.q;++j){int z=v[j];cout<<(j?" ":"")<<z/125<<z/25%5<<z/5%5<<z%5;}cout<<'\n';}
        cerr<<"q="<<s.q<<" n="<<s.n<<" indexed_extensions="<<attempts<<" compatible_face_joins="
            <<s.joined<<" final_orbits="<<s.result.size()<<"\n";
    }
};

int main(int argc,char**argv){
    if(argc<4 || argc>5){cerr<<"join_fast q n cores.txt [seconds]\n";return 2;}
    try{
        int q=stoi(argv[1]),n=stoi(argv[2]);if(q<2||q>19||n<1||n>4*q)throw runtime_error("parameters");
        Search s(q,n,argc==5?stoi(argv[4]):0);s.read(argv[3]);Indexed join(s);join.run();return 0;
    }catch(const exception&e){cerr<<e.what()<<'\n';return 3;}
}
