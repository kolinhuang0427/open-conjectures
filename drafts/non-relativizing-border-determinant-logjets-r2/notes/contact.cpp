// Author experiment. Expand degree-five minors exactly in jet-kernel
// coordinates. If the coefficient rows miss part of degree five, test the next
// homogeneous piece on the much smaller space of compatible linear functionals.
#include "coefficient-rank.hpp"

using Key = uint64_t;
// A nibble stores the exponent of one variable.
struct Basis {
  int r;
  vector<Key> keys{0};
  vector<M> step;
  Basis(int r) : r(r) { assert(r <= 15); }
  int size() { return int(keys.size()); }
  void next() {
    map<Key, int> ids;
    M mul(size(), V(r));
    for (int i = 0; i < size(); i++)
      for (int j = 0; j < r; j++) {
        Key key = keys[i] + (Key(1) << (4 * j));
        auto it = ids.emplace(key, int(ids.size()));
        mul[i][j] = it.first->second;
      }
    step.emplace_back(move(mul));
    keys.resize(ids.size());
    for (auto [k, v] : ids)
      keys[v] = k;
  }
};

M minors(int n, int r, vector<M> &H, Basis &b) {
  int N = 1 << n;
  assert(n <= 9 && n >= 5);
  vector<M> cur(N, M(N)), next(N, M(N));
  cur[0][0] = {1};
  for (int d = 1; d <= 5; d++) {
    b.next();
    auto &mul = b.step.back();
    Rows span(b.size());
    for (int I = 1; I < N; I++)
      if (popcount(unsigned(I)) == d) {
        int i = countr_zero(unsigned(I));
        for (int J = I; J < N; J++)
          if (popcount(unsigned(J)) == d) {
            W acc(b.size());
            int sign = 1;
            for (int t = J; t; t &= t - 1) {
              int j = countr_zero(unsigned(t));
              auto &minor = cur[I ^ (1 << i)][J ^ (1 << j)];
              assert(minor.size() == mul.size());
              for (int k = 0; k < int(mul.size()); k++) {
                int64_t c = sign * minor[k];
                if (!c)
                  continue;
                for (int l = 0; l < r; l++)
                  acc[mul[k][l]] += c * H[i][j][l];
              }
              sign = -sign;
            }
            for (auto &z : acc)
              z = mod(z);
            if (d == 5) {
              span.push(move(acc));
              if (span.rank == b.size())
                return {};
            } else {
              next[I][J] = V(acc.begin(), acc.end());
              if (I != J)
                next[J][I] = next[I][J];
            }
          }
      }
    if (d == 5)
      return span.dual();
    cur.swap(next);
  }
  abort();
}

// If U consists of a basis of the dual quotient in degree d, a functional
// on degree d+1 induces one functional on degree d for each variable.
// Repeated products with the same exponent must get the same value.
M prolong(Basis &b, const M &U) {
  int r = b.r, h = U[0].size();
  b.next();
  auto &mul = b.step.back();
  Rows rel(r * h);
  vector<pair<int, int>> pair_for(b.size(), {-1, -1});
  for (int i = 0; i < int(U.size()); i++)
    for (int j = 0; j < r; j++) {
      auto &[a, l] = pair_for[mul[i][j]];
      if (a == -1) {
        a = i;
        l = j;
        continue;
      }
      W v(r * h);
      for (int t = 0; t < h; t++) {
        v[j * h + t] += U[i][t];
        v[l * h + t] -= U[a][t];
      }
      rel.push(move(v));
      if (rel.rank == rel.d)
        return {};
    }
  M sol = rel.dual();
  int D = rel.d - rel.rank;
  M out(b.size(), V(D));
  for (int k = 0; k < b.size(); k++) {
    auto [a, l] = pair_for[k];
    assert(a != -1);
    W v(D);
    for (int t = 0; t < h; t++)
      for (int j = 0; j < D; j++)
        v[j] += int64_t(U[a][t]) * sol[l * h + t][j];
    for (int j = 0; j < D; j++)
      out[k][j] = mod(v[j]);
  }
  return out;
}

int main() {
  inv[1] = 1;
  for (int i = 2; i < p; i++)
    inv[i] = mod(-int64_t(p / i) * inv[p % i]);
  for (int i = 1; i < p; i++)
    assert(mod(int64_t(i) * inv[i]) == 1);
  string label;
  int n, r, K;
  while (cin >> label >> n >> r >> K) {
    vector<M> H(n, M(n, V(r)));
    for (int s = 0; s < K; s++) {
      int i, j;
      cin >> i >> j;
      assert(i >= 0 && i < n && j >= i && j < n);
      for (int t = 0; t < r; t++) {
        int c;
        cin >> c;
        assert(cin);
        H[i][j][t] = H[j][i][t] = mod((i == j ? 2 : 1) * c);
      }
    }
    Basis b(r);
    auto U = minors(n, r, H, b);
    cout << label << " " << r;
    for (int d = 5;; d++) {
      int h = U.empty() ? 0 : int(U[0].size());
      cout << " " << h;
      if (!h || h * r > 1500 || d == 9)
        break;
      U = prolong(b, U);
    }
    cout << endl;
  }
}
