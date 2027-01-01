// Author test of ordinary jets through degree 24 for every rational ratio
// of two distinct nonzero poles. See two-poles.md for the lifting argument.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;

constexpr int prime = 347;
constexpr int D = 24;
constexpr int target(int d) { return d * d / 2 + 2 * d; }
constexpr int N = target(D) + 1;
static_assert(N <= prime);
using V = vector<int>;
using Matrix = vector<V>;

int mod(int64_t x) {
  int z = x % prime;
  return z < 0 ? z + prime : z;
}
int inverse[prime];
int number(int d, int b) { return d * (d + 1) / 2 + b; }

int main() {
  inverse[1] = 1;
  for (int i = 2; i < prime; i++)
    inverse[i] = mod(-int64_t(prime / i) * inverse[prime % i]);
  for (int i = 1; i < prime; i++)
    assert(mod(i * inverse[i]) == 1);
  V maxima(D + 1), fail(D + 1);
  for (int z = 0; z < prime; z++) {
    Matrix columns, rows(N);
    int highest = 0;
    for (int d = 0; d <= D; d++) {
      for (int b = 0; b <= d; b++) {
        const int a = d - b;
        assert(number(d, b) == int(columns.size()));
        V c(N);
        c[0] = (d == 0);
        for (int k = 0; k < N - 1; k++) {
          int64_t f = int64_t(k) * (1 + z) * c[k];
          if (k > 0)
            f -= int64_t(k - 1) * z * c[k - 1];
          if (a) {
            const V &x = columns[number(d - 1, b)];
            f += int64_t(a) * (x[k] - (k ? z * x[k - 1] : 0));
          }
          if (b && k > 0)
            f += int64_t(b) * columns[number(d - 1, b - 1)][k - 1];
          c[k + 1] = mod(f * inverse[k + 1]);
        }
        columns.push_back(c);
        // Each active entry is at most prime-1 before delayed elimination.
        // The accumulated magnitude is at most N*prime^2+prime < 2^31.
        bool ok = false;
        for (int k = 0; k < N; k++) {
          int x = mod(c[k]);
          if (!x)
            continue;
          V &r = rows[k];
          if (r.empty()) {
            r.resize(N);
            for (int l = k; l < N; l++)
              r[l] = mod(int64_t(c[l]) * inverse[x]);
            assert(r[k] == 1);
            ok = true;
            highest = max(highest, k);
            break;
          }
          for (int l = k + 1; l < N; l++)
            c[l] -= x * r[l];
        }
        if (!ok) {
          highest = N;
          break;
        }
      }
      maxima[d] = max(maxima[d], highest);
      if (highest > target(d)) {
        cout << "defect " << z << " " << d << " " << highest << endl;
        fail[d]++;
      }
      if (highest == N)
        break;
    }
  }
  for (int d = 1; d <= D; d++)
    cout << "d=" << d << " max=" << maxima[d] << " target=" << target(d)
         << " excess=" << fail[d] << endl;
  for (int d = 1; d <= D; d++)
    assert(maxima[d] == target(d));
}
