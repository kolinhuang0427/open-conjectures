// Owner test of the one-parameter calculations in 12. Build with assertions on.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;

// A field of size q^4 as a quadratic extension of B of size q^2.
// A direct search for a polynomial model of B verifies no zero divisors.
struct Field {
    int p, q, B, N, stride, s, r;
    vector<int> addB, mulB, negB, inv, neg, sq, AS, small, base, pts;
    int plusB(int a,int b) const { return addB[a*B+b]; }
    int timesB(int a,int b) const { return mulB[a*B+b]; }
    int add(int a,int b) const {
        return plusB(a%B,b%B) + B*plusB(a/B,b/B);
    }
    int sub(int a,int b) const {return add(a,neg[b]);}
    int mul(int x,int y) const {
        int a=x%B, b=x/B, c=y%B, d=y/B, bd=timesB(b,d);
        int real=plusB(timesB(a,c),timesB(s,bd));
        int imag=plusB(timesB(a,d),timesB(b,c));
        if (r) imag=plusB(imag,bd);
        return real+B*imag;
    }
    int divi(int a,int b) const {assert(b);return mul(a,inv[b]);}
    int ipow(int a,int e) const {
        int w=1;
        for(;e>0;e>>=1,a=mul(a,a)) if(e&1) w=mul(w,a);
        return w;
    }
    vector<int> digits(int u) const {
        vector<int> v(stride);
        for (auto& a:v){a=u%p; u/=p;}
        return v;
    }
    int pack(const vector<int>& v) const {
        int a=0;
        for(int i=stride-1;i>=0;--i)a=a*p+v[i];
        return a;
    }
    explicit Field(int size) : q(size), B(q*q), N(B*B) {
        assert(q>=3 && q<=37);
        for(p=2;q%p;++p){}
        int z=B; stride=0;
        while(z%p==0){++stride; z/=p;}
        assert(z==1);
        addB.resize(N); mulB.resize(N); negB.resize(B);
        for(int a=0;a<B;++a)for(int b=0;b<B;++b){
            auto u=digits(a), v=digits(b);
            for(int j=0;j<stride;++j) u[j]=(u[j]+v[j])%p;
            int w=pack(u);
            addB[a*B+b]=w;
            if(!w) negB[a]=b;
        }
        bool found=false;
        for(int poly=1;poly<B;++poly) {
            auto m=digits(poly);
            if(!m[0])continue;
            bool ok=true;
            for(int a=1;a<B && ok;++a)for(int b=1;b<B;++b){
                auto u=digits(a),v=digits(b);
                vector<int>w(2*stride-1);
                for(int j=0;j<stride;++j)for(int k=0;k<stride;++k)
                    w[j+k]=(w[j+k]+u[j]*v[k])%p;
                for(int j=2*stride-2;j>=stride;--j)for(int k=0;k<stride;++k)
                    w[j-stride+k]=(w[j-stride+k]+w[j]*m[k])%p;
                int t=pack(w);
                if(!t){ok=false;break;}
                mulB[a*B+b]=t;
            }
            if(ok){found=true;break;}
        }
        assert(found);
        for(int a=1;a<B;++a) for(int b=1;b<B;++b) assert(timesB(a,b)!=0);
        // Choose T^2 - r T - s without a root over B.
        r=(p==2); vector<bool> attained(B);
        for(int a=0;a<B;++a) attained[plusB(timesB(a,a), r ? negB[a]:0)]=true;
        for(s=1;s<B && attained[s];++s){}
        assert(s<B);
        inv.resize(N); neg.resize(N); sq.assign(N,-1); AS.assign(N,-1); small.resize(N);
        for(int a=0;a<N;++a) {
            neg[a]=negB[a%B]+B*negB[a/B];
            assert(add(a,neg[a])==0);
            if(a) {
                inv[a]=ipow(a,N-2);
                assert(mul(a,inv[a])==1);
            }
            int w=mul(a,a);
            sq[w]=a;
            AS[add(w,a)]=a;
            if(a<B && ipow(a,q)==a){base.push_back(a);small[a]=1;}
        }
        assert((int)base.size()==q);
        set<int> used;
        for(int a=B;a<N && pts.size()<4;++a) {
            if(used.count(a))continue;
            pts.push_back(a);
            int u=a;
            for(int j=0;j<4;++j){assert(used.insert(u).second);u=ipow(u,q);}
            assert(u==a);
        }
        assert(pts.size()==4);
    }
    bool roots(int a,int b,int c,int& x,int& y) const {
        if(!a)return false;
        int u=divi(b,a), v=divi(c,a);
        if(p==2){
            if(!u)return false;
            int z=AS[divi(v,mul(u,u))];
            if(z<0)return false;
            x=mul(z,u);y=add(x,u);
        }else{
            int h=divi(u,2), z=sq[sub(mul(h,h),v)];
            if(z<=0)return false;
            x=sub(z,h);y=sub(neg[z],h);
        }
        return x!=y;
    }
};

using Roots=array<int,6>;
using Poly=array<int,5>;
using Counts=array<long long,6>;

// A map is represented by its values at four degree-four points,
// with all sixteen conjugates distinct. The first value alone identifies
// any constant or fractional linear map over the base field.
struct Probe : Field {
    vector<array<int,4>> maps;
    vector<int> index, allowed, pool;
    Counts shadows{}, exact{}, moving{};
    long long axes=0;
    int r0, r1, delta;
    explicit Probe(int q):Field(q),index(N,-1),allowed(N,-1){
        for (int x : base) {
            maps.push_back({x,x,x,x});
            for(int b:base)if(b) {
                array<int,4> values;
                for(int j=0;j<4;++j)values[j]=add(x,mul(b,pts[j]));
                maps.push_back(values);
                for(int c:base) {
                    for(int j=0;j<4;++j)values[j]=add(x,divi(b,sub(pts[j],c)));
                    maps.push_back(values);
                }
            }
        }
        assert((int)maps.size()==q*q*q);
        for(int i=0;i<(int)maps.size();++i) {
            assert(index[maps[i][0]]<0);
            index[maps[i][0]]=i;
        }
    }
    static bool distinct(const Roots& rs){
        for(int j=0;j<6;++j) for(int k=0;k<j;++k) if(rs[j]==rs[k])return false;
        return true;
    }
    Poly pair_poly(int a,int b,int u,int v) const {
        Poly w={1};
        int d=0;
        for(int j=0;j<u+v;++j) {
            int r=(j<u?a:b);
            for(int k=d+1;k>=0;--k)
                w[k]=sub(k?w[k-1]:0,mul(r,w[k]));
            ++d;
        }
        return w;
    }
    bool identity(int kind,const Roots& rs) const {
        int i=(kind<4?3:2), j=(kind<2?3:2), d=2+(kind%2);
        Poly A=pair_poly(rs[0],rs[1],i,4-i);
        Poly Bp=pair_poly(rs[2],rs[3],j,4-j);
        Poly C=pair_poly(rs[4],rs[5],d-1,1);
        int lead=sub(A[d],Bp[d]);
        if(!lead)return false;
        for(int k=0;k<=4;++k)if(sub(A[k],Bp[k])!=mul(lead,C[k]))return false;
        return true;
    }
    void candidate(int kind,const Roots& rs) {
        Roots where;
        bool moves=false;
        for(int k=0;k<6;++k){
            where[k]=allowed[rs[k]];
            if(where[k]<0)return;
            moves|=!small[rs[k]];
        }
        if(!distinct(rs))return;
        assert(identity(kind,rs));
        shadows[kind]++;
        for(int j=0;j<4;++j){
            Roots raw;
            for(int k=0;k<6;++k)raw[k]=maps[where[k]][j];
            if(!identity(kind,raw))return;
        }
        exact[kind]++;
        if(moves){
            moving[kind]++;
            cerr<<"Moving case q="<<q<<" kind="<<kind<<" first values";
            for(int m:where)cerr<<" "<<maps[m][0];
            cerr<<endl;
        }
    }
    // Two cubes: the low simple roots in case 0 are taken unordered.
    // The first triple root is 0 and the second triple root is 1.
    void cubes(int t){
        if(p==3)return;
        int three=3%p,one=1;
        int c=t,b=add(c,three),u,v;
        if(allowed[b]>=0 && roots(neg[mul(three,add(c,one))],add(mul(three,c),one),neg[c],u,v))
            candidate(0,{0,b,1,c,u,v});
        // t now denotes the double root, where values and derivatives agree.
        int tm=sub(t,1);
        int common=divi(mul(mul(t,tm),sub(ipow(t,3),ipow(tm,3))),three);
        b=sub(t,divi(common,ipow(t,3)));
        c=sub(t,divi(common,ipow(tm,3)));
        int lead=sub(add(c,three),b);
        if(!lead || allowed[b]<0 || allowed[c]<0)return;
        v=divi(c,mul(lead,mul(t,t)));
        candidate(1,{0,b,1,c,t,v});
    }
    void mixed(int t){
        if(p==2)return;
        int three=3%p, four=4%p,u,v;
        // Triple and simple roots in A fixed to 0 and 1.
        int c=t,d=sub(inv[2],t),m=mul(c,d);
        if(allowed[d]>=0 && roots(add(inv[four],mul(2,m)),neg[m],mul(m,m),u,v))
            candidate(2,{0,1,c,d,u,v});
        // Triple root of A and low double root fixed to 0 and 1.
        int b=t,y=sq[sub(1,b)];
        if(y<=0)return;
        for(int w:{y,neg[y]}){
            int s=sub(2,divi(add(1,mul(three,mul(w,w))),mul(2,w)));
            int a=add(sub(w,1),s);
            int lead=sub(mul(2,s),b);
            if(!lead || !roots(1,neg[s],a,c,d))continue;
            int f=divi(mul(a,a),lead);
            candidate(3,{0,b,c,d,1,f});
        }
    }
    void squares(int t){
        if(p==2)return;
        int c=t,d=sub(1,t),u,v;
        // High double roots of A fixed to 0 and 1.
        if(allowed[d]>=0 && roots(1,neg[1],divi(mul(c,d),2),u,v))
            candidate(4,{0,1,c,d,u,v});
        // Low double and simple roots fixed to 0 and 1.
        int h=neg[divi(mul(t,t),sub(t,1))];
        int b=sub(neg[h],t);
        if(allowed[b]>=0 && roots(1,neg[h],h,c,d))
            candidate(5,{t,b,c,d,0,1});
    }
    void axis(int a,int b){
        assert(a!=b);
        ++axes;
        r0=a;r1=b;delta=sub(b,a);
        pool.clear();
        for(int i=0;i<(int)maps.size();++i){
            int t=divi(sub(maps[i][0],a),delta);
            allowed[t]=i;
            if(t>1)pool.push_back(t);
        }
        for(int t:pool){cubes(t);mixed(t);squares(t);}
        for(int x:pool)allowed[x]=-1;
        allowed[0]=allowed[1]=-1;
    }
    void run(){
        // Axis pair both constant, first constant only, or first nonconstant.
        // Reparameterizing z and an affine change in X suffice for this reduction.
        axis(0,1);
        axis(0,pts[0]);
        for(auto m:maps)if(m[0]!=pts[0]) axis(pts[0],m[0]);
        assert(axes==q*q*q+1);
        cout<<"q="<<q<<" axes="<<axes<<" third choices="<<axes*(q*q*q-2);
        cout<<" shadow=";for(auto v:shadows)cout<<v<<",";
        cout<<" formal=";for(auto v:exact)cout<<v<<",";
        cout<<" moving=";for(auto v:moving)cout<<v<<",";
        cout<<endl;
        for(auto v:moving)assert(!v);
    }
};
int main(int argc,char **argv){
    vector<int> cases;
    for(int j=1;j<argc;++j)cases.push_back(atoi(argv[j]));
    if(cases.empty())cases={3,4,5,7,8,9,11,13};
    for(int q:cases){
        auto t=chrono::steady_clock::now();
        Probe(q).run();
        cerr<<"q="<<q<<" elapsed "<<chrono::duration<double>(chrono::steady_clock::now()-t).count()<<"s\n";
    }
}
