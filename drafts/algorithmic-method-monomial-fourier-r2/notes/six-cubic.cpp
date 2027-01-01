// Exact ordinary Walsh inequality for every Boolean cubic on six bits.
// Build with g++ -O3 -std=c++20 -march=native -fopenmp
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using U = uint64_t;
using Coef = array<int,6>;
using Vec = array<int,64>;

int at_root(Coef p) {
    // t=2^(1/3)-1, 259921049/10^9 < t < 259921050/10^9.
    for (int j=5;j>=3;--j) {
        p[j-1]-=3*p[j];
        p[j-2]-=3*p[j];
        p[j-3]+=p[j];
    }
    if (!p[0] && !p[1] && !p[2]) return 0;
    using Z = __int128;
    const Z d=1000000000, l=259921049, r=l+1;
    Z lo = p[0]*d*d + p[1]*d*(p[1]>=0 ? l:r) + p[2]*(p[2]>=0 ? l*l:r*r);
    Z hi = p[0]*d*d + p[1]*d*(p[1]>=0 ? r:l) + p[2]*(p[2]>=0 ? r*r:l*l);
    if (lo>0) return 1;
    if (hi<0) return -1;
    abort();
}

bool detailed(const Vec &w,int s, U &equal) {
    // Gap divided by z, in unnormalised units.
    int b=64-w[s];
    Coef p={3*b,3*b,b,0,0,0};
    for (unsigned j=1;j<64;++j) p[popcount(j)-1]-=w[s^j];
    int e=at_root(p);
    equal+=(e==0);
    // Terms of degrees >=3 have nonpositive coefficients. If the linear
    // part is nonnegative on [0,t], so is the gap whenever the endpoint is.
    if (e<0 || p[0]<0) return false;
    return at_root({p[0],p[1],0,0,0,0})>=0;
}

template <int step> inline void walsh(Vec &w) {
    if constexpr (step<64) {
        for (int j=0;j<64;j+=step*2) for (int i=j;i<j+step;++i) {
            int a=w[i],b=w[i+step];
            w[i]=a+b;
            w[i+step]=a-b;
        }
        walsh<2*step>(w);
    }
}

using CVec=array<unsigned,64>;
template <int step> inline void convolve(CVec &w) {
    if constexpr (step<64) {
        for (int j=0;j<64;j+=step*2) for (int i=j;i<j+step;++i) {
            unsigned a=w[i],b=w[i+step];
            w[i]=15*a+4*b;
            w[i+step]=4*a+15*b;
        }
        convolve<2*step>(w);
    }
}

inline void test(U table,U &slow,U &equal) {
    Vec w;
    CVec a;
    for (int i=0;i<64;i++) w[i]=1-2*int((table>>i)&1);
    walsh<1>(w);
    for (int i=0;i<64;i++) a[i]=w[i]=abs(w[i]);
    convolve<1>(a);
    // Convexity test at zero and 4/15 for all shifts.
    int ok=1;
    for (int s=0;s<64;s++) {
        int first=w[s^1]+w[s^2]+w[s^4]+w[s^8]+w[s^16]+w[s^32];
        ok &= (first<=3*(64-w[s])) & (a[s]<=729000000u);
    }
    if (ok) return;
    for (int s=0;s<64;s++) {
        if (a[s]<=729000000u &&
            w[s^1]+w[s^2]+w[s^4]+w[s^8]+w[s^16]+w[s^32]<=3*(64-w[s])) continue;
        ++slow;
        if (!detailed(w,s,equal)) {
            fprintf(stderr,"Unresolved mask %016llx shift %d\n",(unsigned long long)table,s);
            abort();
        }
    }
}

int main() {
    using Z=__int128;
    auto cube=[](Z a){return a*a*a;};
    if (!(cube(1259921049)<2*cube(1000000000) && cube(1259921050)>2*cube(1000000000))) abort();
    vector<U> pairs, triples;
    array<int,64> idx{};
    for (unsigned i=0;i<64;i++) {
        U m=0;
        for (unsigned x=0;x<64;x++) if ((x&i)==i) m|=U(1)<<x;
        if (popcount(i)==2) pairs.push_back(m);
        if (popcount(i)==3) {
            idx[i]=triples.size();
            triples.push_back(m);
        }
    }
    if (pairs.size()!=15 || triples.size()!=20) abort();
    int gen[5][20]={};
    for (unsigned i=0;i<64;i++) if (popcount(i)==3)
        for (int s=0;s<5;s++) {
            unsigned k=i;
            if (((i>>s)^(i>>(s+1)))&1) k^=3u<<s;
            gen[s][idx[i]]=1<<idx[k];
        }
    // Orbits of homogeneous cubic coefficients under adjacent transpositions.
    vector<bool> seen(1<<20);
    vector<U> reps;
    U covered=0;
    for (int i=0;i<(1<<20);i++) if (!seen[i]) {
        U t=0;
        for (int k=0;k<20;k++) if ((i>>k)&1) t^=triples[k];
        reps.push_back(t);
        vector<int> q={i};
        seen[i]=true;
        for (size_t j=0;j<q.size();j++) for (auto &g:gen) {
            int b=0;
            for (unsigned bits=q[j];bits;bits&=bits-1) b|=g[countr_zero(bits)];
            if (!seen[b]) {
                seen[b]=true;
                q.push_back(b);
            }
        }
        covered+=q.size();
    }
    if (covered!=(1<<20)) abort();
    printf("Orbits %zu, cubic masks %llu\n",reps.size(),(unsigned long long)covered);
    fflush(stdout);
    U slow=0,equal=0;
    #pragma omp parallel for reduction(+:slow,equal) schedule(dynamic,4)
    for (int i=0;i<int(reps.size());i++) {
        U t=reps[i];
        for (unsigned j=0;j<(1<<15);j++) {
            if (j) t^=pairs[countr_zero(j)];
            test(t,slow,equal);
        }
    }
    printf("Tested %llu, detailed %llu, detailed equalities %llu\n",
           (unsigned long long)(U(reps.size())<<21),
           (unsigned long long)slow,(unsigned long long)equal);
    puts("PASS (six-bit cubic bound)");
}
