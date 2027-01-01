// Exact comparison of all shifted weighted absolute Walsh sums on five bits.
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;

int probe(array<int,5> w) {
    // Each (1+z_i) is w[i]/32. Require the missing set to cost at least w[0]*w[4]/32^2.
    const int64_t limit = w[1]*w[2]*w[3]*1024LL;  // 2^L times 32^5
    if (limit > (1LL<<26)) return 1;
    vector<uint32_t> generators;
    for (int a=0; a<32; ++a) {
        int64_t cost=1;
        for (int i=0; i<5; ++i) cost *= (a>>i & 1) ? w[i] : 32;
        if (cost > limit) continue;
        uint32_t term=0;
        for (int x=0; x<32; ++x) if ((x&a)==a) term |= 1U<<x;
        generators.push_back(term);
    }
    int64_t ties=0, ordinary=0, gap=numeric_limits<int64_t>::max();
    const uint64_t count=1ULL<<generators.size();
    uint32_t truth=0, witness=0;
    int shift=-1;
    for (uint64_t i=0; i<count; ++i) {
        if (i) truth ^= generators[countr_zero(i)];
        int64_t a[32];
        for (int j=0; j<32; ++j) a[j]=(truth>>j)&1;
        for (int h=1; h<32; h*=2) {
            for(int j=0; j<32; j+=2*h) for(int k=j; k<j+h; ++k){
                auto x=a[k], y=a[k+h];
                a[k]=x+y;
                a[k+h]=x-y;
            }
        }
        const int64_t bound = a[0]*limit;
        for(auto &v:a) v=abs(v);
        for (int bit=0; bit<5; ++bit) {
            int h=1<<bit, z=w[bit]-32;
            for(int j=0; j<32; j+=2*h) for(int k=j; k<j+h; ++k){
                auto x=a[k], y=a[k+h];
                a[k]=32*x+z*y;
                a[k+h]=z*x+32*y;
            }
        }
        for (int j=0; j<32; ++j) {
            if (a[j]>bound) {
                cerr<<"FAIL "<<truth<<" "<<j<<endl;
                return 1;
            }
            if (a[j]==bound) {
                ++ties;
                ordinary+=!j;
            } else if (bound-a[j]<gap) {
                gap=bound-a[j]; witness=truth; shift=j;
            }
        }
    }
    for (auto v:w) cout<<v<<" ";
    cout<<"tables "<<count<<" shifts "<<32*count<<" ties "<<ties<<" at zero "<<ordinary
        <<" minimum positive gap "<<gap<<" table "<<witness<<" shift "<<shift<<endl;
    return 0;
}

int main() {
    if (probe({34,39,39,43,43}) || probe({34,40,40,40,46})) return 1;
    cout<<"PASS\n";
}
