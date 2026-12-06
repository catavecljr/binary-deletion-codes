// Search for a fourth word against three fixed words. The suffix bound counts
// the largest monochromatic subsequence possible for each available letter.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using State=std::array<uint64_t,3>;
struct Search {
    int q,n;
    long long nodes=0,limit;
    bool exhausted=false;
    std::array<State,32> masks{};
    std::string word,solution;

    bool advance(const State& old,int c,State& next)const{
        for(int i=0;i<3;++i){
            uint64_t x=old[i]|masks[c][i];
            next[i]=x&~(x-((old[i]<<1)|1));
            if(__builtin_popcountll(next[i])>4)return false;
        }
        return true;
    }
    bool search(State state,std::array<int,32> room) {
        if(int(word.size())>=n){solution=word.substr(0,n);return true;}
        if(++nodes>limit){exhausted=true;return false;}
        size_t saved=word.size();
        int upper=int(saved);
        struct Move {int c,upper,contribution;State after;};
        std::vector<Move> moves;
        for(int c=0;c<q;++c){
            if(!room[c])continue;
            State next;
            if(!advance(state,c,next)){room[c]=0;continue;}
            if(next==state){
                // Inserting all remaining copies here never changes future constraints.
                word.append(room[c],char('0'+c));upper+=room[c];room[c]=0;
                if(int(word.size())>=n){solution=word.substr(0,n);return true;}
                continue;
            }
            int available=1;State repeated=next;
            while(available<room[c]){
                State more;
                if(!advance(repeated,c,more))break;
                ++available;repeated=more;
            }
            room[c]=available;upper+=available;
            int score=0;for(auto s:next)score+=__builtin_popcountll(s);
            moves.push_back({c,available,score,next});
        }
        if(upper>=n){
            std::sort(moves.begin(),moves.end(),[](const Move& a,const Move& b){
                if(a.contribution!=b.contribution)return a.contribution<b.contribution;
                if(a.upper!=b.upper)return a.upper>b.upper;
                return a.c<b.c;
            });
            for(const auto& move:moves){
                int c=move.c;--room[c];word.push_back(char('0'+c));
                if(search(move.after,room))return true;
                word.pop_back();++room[c];
                if(exhausted)break;
            }
        }
        word.resize(saved);return false;
    }
    Search(int alphabet,int length,long long budget):q(alphabet),n(length),limit(budget){}
};

int main(int argc,char** argv){
    if(argc!=7)return 2;
    Search s(std::stoi(argv[1]),std::stoi(argv[2]),std::stoll(argv[3]));
    if(s.q<2||s.q>32||s.n<1||s.n>63||s.limit<1)return 2;
    for(int r=0;r<3;++r){
        std::string w=argv[r+4];
        if(w.size()>63)return 2;
        for(size_t i=0;i<w.size();++i){
            int c=w[i]-'0';if(c<0||c>=s.q)return 2;
            s.masks[c][r]|=uint64_t(1)<<i;
        }
    }
    std::array<int,32> counts{};counts.fill(4);
    bool found=s.search(State{},counts);
    std::cout<<(found?"SAT":s.exhausted?"UNKNOWN":"FIXED_TRIPLE_UNSAT")<<" "<<s.nodes<<" "<<s.solution<<"\n";
}
