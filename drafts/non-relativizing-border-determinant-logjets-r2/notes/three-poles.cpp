// Full total-degree jet checks for triples of arbitrary distinct integer
// poles. Work on all affine orbits of {0,1,a,b} modulo a prime.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>
using namespace std;

constexpr int p = 307, D = 10, N = 301;
using V = vector<int>;
using M = vector<V>;
using Triple = array<int, 3>;
int mod(int64_t v) {
  int z = v % p;
  return z < 0 ? z + p : z;
}
int inv[p];

pair<int, int> canonical(int a, int b) {
  array<int, 4> pts = {0, 1, a, b};
  pair<int, int> answer = {p, p};
  for (int i = 0; i < 4; i++)
    for (int j = 0; j < 4; j++)
      if (pts[i] != pts[j]) {
        int t = inv[mod(pts[j] - pts[i])];
        V u;
        for (int k = 0; k < 4; k++)
          if (k != i && k != j)
            u.push_back(mod((pts[k] - pts[i]) * t));
        answer = min(answer, make_pair(min(u[0], u[1]), max(u[0], u[1])));
      }
  return answer;
}
int count(int d) { return (d + 1) * (d + 2) * (d + 3) / 6; }
vector<Triple> terms, low;

void setup() {
  int ids[D + 1][D + 1][D + 1]{};
  for (int d = 0; d <= D; d++)
    for (int i = 0; i <= d; i++)
      for (int j = 0; j <= d - i; j++) {
        int k = d - i - j;
        ids[i][j][k] = terms.size();
        terms.push_back({i, j, k});
        low.push_back({i ? ids[i - 1][j][k] : -1, j ? ids[i][j - 1][k] : -1,
                       k ? ids[i][j][k - 1] : -1});
      }
  assert(int(terms.size()) == count(D));
}

V maxima(D + 1);
vector<pair<int, int>> attaining(D + 1);
void test(int a, int b) {
  int h1 = mod(1 + a + b), h2 = mod(a + b + a * b), h3 = mod(a * b);
  M cols, rows(N);
  int highest = 0;
  for (int m = 0; m < int(terms.size()); m++) {
    V c(N);
    c[0] = (m == 0);
    for (int k = 0; k < N - 1; k++) {
      int64_t z = int64_t(k) * h1 * c[k];
      if (k > 0)
        z -= int64_t(k - 1) * h2 * c[k - 1];
      if (k > 1)
        z += int64_t(k - 2) * h3 * c[k - 2];
      for (int l = 0; l < 3; l++)
        if (k >= l && terms[m][l])
          z += terms[m][l] * cols[low[m][l]][k - l];
      c[k + 1] = mod(z * inv[k + 1]);
    }
    cols.push_back(c);
    bool ok = false;
    for (int k = 0; k < N; k++) {
      int x = mod(c[k]);
      if (!x)
        continue;
      auto &r = rows[k];
      if (r.empty()) {
        r.resize(N);
        for (int j = k; j < N; j++)
          r[j] = mod(int64_t(c[j]) * inv[x]);
        highest = max(highest, k);
        ok = true;
        break;
      }
      for (int j = k + 1; j < N; j++)
        c[j] -= x * r[j];
    }
    if (!ok) {
      cout << "defect at " << a << " " << b << " column " << m << endl;
      abort();
    }
    auto [i, j, k] = terms[m];
    int d = i + j + k;
    if (highest > maxima[d]) {
      maxima[d] = highest;
      attaining[d] = {a, b};
    }
  }
}
int main() {
  inv[1] = 1;
  for (int i = 2; i < p; i++)
    inv[i] = mod(-int64_t(p / i) * inv[p % i]);
  for (int i = 1; i < p; i++)
    assert(mod(i * inv[i]) == 1);
  setup();
  set<pair<int, int>> reps;
  for (int a = 0; a < p; a++)
    for (int b = 0; b < p; b++)
      reps.insert(canonical(a, b));
  cout << reps.size() << " representatives" << endl;
  int done = 0;
  for (auto [a, b] : reps) {
    if(a==0 && b<=1) continue;
    test(a, b);
    if (++done % 1000 == 0)
      cout << done << endl;
  }
  for (int d = 1; d <= D; d++)
    cout << d << " " << count(d) << " " << maxima[d] << " "
         << attaining[d].first << " " << attaining[d].second << endl;
}
