#define LIFT_FACES_NO_MAIN
#include "../issue16-four-middle/lift_faces.cpp"
#include <numeric>
#include <cassert>
using High=array<int,5>;
using Bounds=array<int,5>;
using U=uint64_t;
int gain(int f){return min(f,1)+min(f,3)+min(f,5)+min(f,7);}
int bits(int n){return __builtin_popcount(unsigned(n));}
struct Census {
    Search s{5,15,0};
    Quartet v[256],perm[24];
    int image[256][24],mass[256],single[256];
    U stats[5][8]{},ranges[5][21]{};
    int part,parts;
    High h{};
    Census(int id,int num,const string& file):part(id),parts(num){
        s.read(file);
        Quartet p{0,1,2,3};
        int j=0;
        do{perm[j++]=p;}while(next_permutation(p.begin(),p.end()));
        for(int k=0;k<256;k++){
            for(int i=0;i<4;i++)v[k][i]=1+(k>>(6-2*i)&3);
            mass[k]=accumulate(v[k].begin(),v[k].end(),0);
            single[k]=0;
            for(int i=0;i<4;i++)if(v[k][i]==1)single[k]|=1<<i;
            for(int t=0;t<24;t++){
                int a=0;
                for(int i:perm[t])a=a*4+v[k][i]-1;
                image[k][t]=a;
            }
        }
    }
    // A smaller sorted image of a prefix also lowers any multiset extension.
    int canonical(int n)const{
        int stab=1;
        for(int t=1;t<24;t++){
            High a{};
            for(int i=0;i<n;i++){
                int x=image[h[i]][t];
                if(x<h[0])return 0;
                int j=i;
                while(j && a[j-1]>x){a[j]=a[j-1];--j;}
                a[j]=x;
            }
            int i=0;while(i<n && a[i]==h[i])++i;
            if(i==n)stab|=1<<t;
            else if(a[i]<h[i])return 0;
        }
        return stab;
    }
    bool projection()const{
        for(int m=1;m<32;m++){
            int n=bits(m);
            if(n==1)continue;
            Quartet a{};
            for(int j=0;j<5;j++)if(m>>j&1)
                for(int i=0;i<4;i++)a[i]+=v[h[j]][i];
            sort(a.begin(),a.end());
            if(a[0]>four_bound(n)||a[1]>tri_bound(n))return false;
        }
        return true;
    }
    Bounds face(int d){
        High g{};
        vector<int> triple;
        Quartet layer{};
        int ranks=0;
        for(int j=0;j<5;j++){
            int c=0;
            for(int i=0;i<4;i++)if(i!=d)c=5*c+v[h[j]][i];
            triple.push_back(c);
            ranks+=s.ranks[c];
            g[j]=mass[h[j]]-v[h[j]][d]-8;
            for(int k=0;k<4;k++)layer[k]+=max(0,g[j]-k);
        }
        Bounds b{};
        b.fill(-100);
        if(ranks>64||s.contains_core(triple))return b;
        for(int k=0;k<4;k++)if(layer[k]>(4-k)*(4-k))return b;
        sort(g.begin(),g.end(),greater<int>());
        int c3=count_if(g.begin(),g.end(),[](int x){return x>=3;});
        int c4=count(g.begin(),g.end(),4);
        if(c3>3||c4>1)return b;
        for(int f=0;f<=4;f++){
            int z=gain(f),t=0;
            for(int k=0;k<5;k++){t+=g[k];z=min(z,gain(f+k+1)-t);}
            for(int j=0;j<4;j++)z=min(z,j*f+(4-j)*(4-j)-layer[j]);
            b[f]=min({z,(64-ranks)/4,2*f+min(f,3-c3)+min(f,1-c4)});
        }
        return b;
    }
    void evaluate(int stab,int total){
        ++stats[0][0];
        if(total<57)return;
        ++stats[0][1];
        int k=5,witness=0;
        for(int r=1;r<16;r++){
            int deg=0;
            for(int c:h)deg+=bool(single[c]&r);
            if(deg<bits(r)&&bits(r)<k){k=bits(r);witness=r;}
        }
        if(k==5)return;
        auto &a=stats[k];++a[0];
        Quartet H{},rankLB{},mx{};
        int minimum=20;
        for(int c:h)for(int i=0;i<4;i++)H[i]+=v[c][i];
        for(int i=0;i<4;i++)for(int j=0;j<i;j++){
            int m=0;
            for(int c:h)m+=min(v[c][i],v[c][j]);
            if((witness>>i&1)&&(witness>>j&1))assert(m>=11-k);
            minimum=min(minimum,m);
            for(int d=0;d<4;d++)if(d!=i&&d!=j)rankLB[d]+=m;
        }
        // Each positive triple costs at least sum(pair minima) - 2.
        int upper=total;
        for(int d=0;d<4;d++){
            mx[d]=9-(40-H[d]+3)/4;
            if(mx[d]<0)return;
            upper+=min(gain(mx[d]),(74-rankLB[d])/4);
        }
        if(upper<88)return;
        ++a[1];
        if(!projection())return;
        ++a[2];
        for(int j=0;j<5;j++)for(int i=0;i<j;i++)if(!s.compatible(v[h[i]],v[h[j]]))return;
        ++a[3];
        array<Bounds,4> cap;
        upper=total;
        for(int d=0;d<4;d++){
            cap[d]=face(d);
            if(cap[d][0]<0)return;
            upper+=*max_element(cap[d].begin(),cap[d].begin()+mx[d]+1);
        }
        if(upper<88)return;
        ++a[4];
        bool found=false;
        for(int i=0;i<=mx[0];i++)for(int j=0;j<=mx[1];j++)
        for(int l=0;l<=mx[2];l++)for(int m=0;m<=min(mx[3],9-i-j-l);m++){
            Quartet fs{i,j,l,m};
            int room=total-88;
            for(int d=0;d<4;d++)room+=cap[d][fs[d]];
            if(room<0)continue;
            bool least=true;
            for(int t=1;t<24;t++)if(stab>>t&1){
                Quartet other{};
                for(int d=0;d<4;d++)other[d]=fs[perm[t][d]];
                if(other<fs){least=false;break;}
            }
            if(!least)continue;
            found=true;++a[6];
            for(int c:h){for(int x:v[c])cout<<x;cout<<' ';}
            for(int x:fs)cout<<x<<' ';
            cout<<room<<'\n';
        }
        if(found){++a[5];++ranges[k][minimum];}
    }
    void visit(int n,int lo,int total){
        for(int c=lo;c<256;c++){
            h[n]=c;
            if(n==2 && (h[0]*65537+h[1]*257+c)%parts!=part)continue;
            int stab=canonical(n+1);
            if(!stab)continue;
            if(n==4)evaluate(stab,total+mass[c]);
            else visit(n+1,c,total+mass[c]);
        }
    }
    void run(){
        visit(0,0,0);
        for(int k=0;k<=4;k++){
            cerr<<k;
            for(U x:stats[k])cerr<<' '<<x;
            for(U x:ranges[k])cerr<<' '<<x;
            cerr<<'\n';
        }
    }
};
int main(int argc,char**argv){
    if(argc!=4)return 2;
    int i=stoi(argv[1]),n=stoi(argv[2]);
    if(i<0||i>=n)return 2;
    Census(i,n,argv[3]).run();
}
