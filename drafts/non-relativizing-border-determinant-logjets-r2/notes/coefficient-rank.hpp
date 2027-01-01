#pragma once
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using namespace std;

using V = vector<int>;
using M = vector<V>;
using W = vector<int64_t>;
const int p = 65537;
int mod(int64_t v) {
  int x = v % p;
  return x < 0 ? x + p : x;
}
int inv[p];

// Delay reduction in the trailing entries until the next pivot. The total
// number of columns in these tests is capped below 8192, hence the
// accumulated magnitude is below 8192*p*p + p.
struct Rows {
  int d, rank = 0;
  M a;
  Rows(int n) : d(n), a(n) { assert(n < 8192); }
  void push(W v) {
    assert(v.size() == size_t(d));
    for (int j = 0; j < d; j++) {
      int64_t z = mod(v[j]);
      if (!z)
        continue;
      auto &b = a[j];
      if (b.empty()) {
        b.resize(d);
        for (int k = j; k < d; k++)
          b[k] = mod(v[k] * inv[z]);
        assert(b[j] == 1);
        rank++;
        return;
      }
      for (int k = j + 1; k < d; k++)
        v[k] -= z * b[k];
    }
  }
  // Return kernel by coordinate. The rows have length nullity.
  M dual() {
    const int h = d - rank;
    M out(d, V(h));
    int free = 0;
    for (int i = 0; i < d; i++)
      if (a[i].empty())
        out[i][free++] = 1;
    for (int i = d - 1; i >= 0; i--)
      if (!a[i].empty()) {
        W v(h);
        for (int j = i + 1; j < d; j++)
          for (int l = 0; l < h; l++)
            v[l] -= int64_t(a[i][j]) * out[j][l];
        for (int l = 0; l < h; l++)
          out[i][l] = mod(v[l]);
      }
    return out;
  }
};
