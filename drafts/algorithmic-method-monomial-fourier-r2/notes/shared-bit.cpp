// Exhaust cubic phases on five bits for the stronger shared-bit inequality.
// The last bit is the shared coordinate. Complementation preserves the test.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using namespace std;
using Poly = array<int,6>;

int sign_at_radius(Poly a) {
    // x = 2^(1/3) - 1. Reduce x^3 to 1-3x-3x^2.
    for (int i=5; i>=3; --i) {
        a[i-3] += a[i];
        a[i-2] -= 3*a[i];
        a[i-1] -= 3*a[i];
    }
    if (!a[0] && !a[1] && !a[2]) return 0;
    const int64_t d=1000000000, l=259921049, h=l+1;
    using Z = __int128;
    auto eval = [&](int u, int64_t x) {return Z(u)*x;};
    Z lo = eval(a[0],d)*d + eval(a[1],a[1]>=0?l:h)*d + eval(a[2],a[2]>=0?l:h)*(a[2]>=0?l:h);
    Z hi = eval(a[0],d)*d + eval(a[1],a[1]>=0?h:l)*d + eval(a[2],a[2]>=0?h:l)*(a[2]>=0?h:l);
    if (lo>0) return 1;
    if (hi<0) return -1;
    cerr << "unresolved interval\n";
    exit(2);
}

int main() {
    using Z = __int128;
    constexpr Z d=1000000000, l=d+259921049, h=l+1;
    if (!(l*l*l<2*d*d*d && 2*d*d*d<h*h*h)) return 2;
    array<array<int,16>,65536> *patterns = new array<array<int,16>,65536>;
    for (int u=0; u<65536; ++u) {
        auto &v=(*patterns)[u];
        for (int i=0; i<16; ++i) v[i]=1-2*((u>>i)&1);
        for (int j=1; j<16; j*=2)
            for (int i=0; i<16; ++i) if (!(i&j)) {
                int a=v[i], b=v[i+j];
                v[i]=a+b;
                v[i+j]=a-b;
            }
        for (auto &a:v) a=abs(a);
    }
    vector<uint32_t> terms;
    for (int j=1; j<32; ++j) if (popcount(unsigned(j))<=3) {
        uint32_t u=0;
        for (int x=0; x<32; ++x) if ((x&j)==j) u |= 1u<<x;
        terms.push_back(u);
    }
    uint32_t truth=0;
    int ties=0, violations=0;
    const int count = 1<<terms.size();
    for (int it=0; it<count; ++it) {
        if (it) truth ^= terms[countr_zero(unsigned(it))];
        auto &a=(*patterns)[truth&65535];
        auto &b=(*patterns)[truth>>16];
        Poly p{-32,0,0,0,0,0};
        for (int i=0; i<16; ++i) {
            const int w=popcount(unsigned(i));
            p[w]+=a[i]+b[i];
            p[w+1]+=abs(a[i]-b[i]);
        }
        int sign=sign_at_radius(p);
        if (sign==0) ++ties;
        if (sign>0 && ++violations<4) {
            cout << "witness decimal truth mask " << truth << ", coefficients";
            for (auto c:p) cout << " " << c;
            cout << "\n";
        }
    }
    delete patterns;
    cout << count << " cases, " << ties << " equalities, " << violations << " violations\n";
    if (violations) return 1;
    cout << "PASS (five-bit cubic test)\n";
}
