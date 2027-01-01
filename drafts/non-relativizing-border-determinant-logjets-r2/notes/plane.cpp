// Necessary equations for nonexact boundary with one capped rank-one matrix.
#include "coefficient-rank.hpp"
#include <array>
#include <functional>
#include <tuple>

using Edge = pair<int, int>;
vector<Edge> edges;
int index_of[5][5];
using Expansion = map<int, int>;
vector<V> monomials(int d) {
  vector<V> result;
  V s;
  function<void(int)> rec = [&](int j) {
    if ((int)s.size() == d) {
      result.push_back(s);
      return;
    }
    for (int k = j; k < 10; k++) {
      s.push_back(k);
      rec(k);
      s.pop_back();
    }
  };
  rec(0);
  return result;
}
struct Standard {
  map<V, Expansion> cache;
  int dim = 0;
  Standard(int d) {
    for (auto term : monomials(d))
      straighten(move(term));
  }
  Expansion straighten(V key) {
    sort(key.begin(), key.end());
    if (cache.count(key))
      return cache[key];
    for (int z = 0; z + 1 < (int)key.size(); z++) {
      auto [a, d] = edges[key[z]];
      auto [b, c] = edges[key[z + 1]];
      if (d > c) {
        assert(a < b && b < c && c < d);
        V t = key;
        t[z] = index_of[a][c];
        t[z + 1] = index_of[b][d];
        auto expansion = straighten(t);
        t[z] = index_of[a][b];
        t[z + 1] = index_of[c][d];
        for (auto [i, x] : straighten(t))
          expansion[i] -= x;
        return cache[key] = expansion;
      }
    }
    return cache[key] = {{dim++, 1}};
  }
};

// Symmetric cubic tensor in five coordinates 0,...,4 and the distinguished
// variable numbered 5. Each entry is a linear form in r=8 jet coordinates.
const int r = 8;
using Form = array<int, r>;
struct Cubic {
  Form tensor[6][6][6]{};
  void read(int k) {
    for (int j = 0; j < k; j++) {
      V v(3);
      for (auto &a : v)
        cin >> a;
      sort(v.begin(), v.end());
      Form row;
      for (auto &b : row)
        cin >> b;
      assert(cin);
      int scale = v[0] == v[2] ? 6 : (v[0] == v[1] || v[1] == v[2] ? 2 : 1);
      for (auto &b : row)
        b = mod(int64_t(b) * scale);
      do {
        tensor[v[0]][v[1]][v[2]] = row;
      } while (next_permutation(v.begin(), v.end()));
    }
  }
};

void add(W &row, const Form &f, int sign, int coord) {
  for (int a = 0; a < r; a++)
    row[coord * r + a] += sign * f[a];
}

M third_piece(Cubic &c, Standard &b) {
  Rows span(b.dim * r);
  assert(b.dim == 175);
  for (auto mono : monomials(2))
    for (int i = 0; i < 5; i++)
      for (int j = 0; j < 5; j++) {
        W row(span.d);
        for (int a = 0; a < 5; a++)
          if (a != j) {
            V term = mono;
            term.push_back(index_of[a][j]);
            for (auto [id, scale] : b.straighten(term))
              add(row, c.tensor[5][i][a], a < j ? scale : -scale, id);
          }
        for (auto &x : row)
          x = mod(x);
        span.push(move(row));
      }
  for (auto mono : monomials(1))
    for (int i = 0; i < 5; i++)
      for (int j = 0; j < 5; j++)
        for (int k = j; k < 5; k++) {
          W row(span.d);
          for (int a = 0; a < 5; a++)
            if (a != j)
              for (int h = 0; h < 5; h++)
                if (h != k) {
                  V term = mono;
                  term.push_back(index_of[a][j]);
                  term.push_back(index_of[h][k]);
                  for (auto [id, scale] : b.straighten(term))
                    add(row, c.tensor[i][a][h],
                        (a < j) == (h < k) ? scale : -scale, id);
                }
          for (auto &x : row)
            x = mod(x);
          span.push(move(row));
        }
  return span.dual();
}

int fourth_piece(Standard &b, const M &U) {
  int h = U[0].size();
  if (!h)
    return 0;
  Rows rel(10 * h);
  // Equating different choices of the first factor already suffices if
  // the only compatible collection of ten functionals is zero.
  for (auto term : monomials(4)) {
    int a = term[0];
    V s(term.begin() + 1, term.end());
    auto e = b.straighten(s);
    for (int k = 1; k < 4; k++)
      if (term[k] != term[k - 1]) {
        V t = term;
        t.erase(t.begin() + k);
        int j = term[k];
        auto f = b.straighten(t);
        for (int l = 0; l < r; l++) {
          W row(rel.d);
          for (auto [d, z] : e)
            for (int i = 0; i < h; i++)
              row[a * h + i] += int64_t(z) * U[d * r + l][i];
          for (auto [d, z] : f)
            for (int i = 0; i < h; i++)
              row[j * h + i] -= int64_t(z) * U[d * r + l][i];
          for (auto &x : row)
            x = mod(x);
          rel.push(move(row));
          if (rel.rank == rel.d)
            return 0;
        }
      }
  }
  return rel.d - rel.rank;
}

int main() {
  inv[1] = 1;
  for (int i = 2; i < p; i++)
    inv[i] = mod(-int64_t(p / i) * inv[p % i]);
  for (int i = 1; i < p; i++)
    assert(mod(int64_t(i) * inv[i]) == 1);
  for (int i = 0; i < 5; i++)
    for (int j = i + 1; j < 5; j++) {
      index_of[i][j] = index_of[j][i] = edges.size();
      edges.push_back({i, j});
    }
  Standard b(3);
  string label;
  int k;
  while (cin >> label >> k) {
    Cubic c;
    c.read(k);
    M U = third_piece(c, b);
    cout << label << " " << U[0].size() << " " << fourth_piece(b, U) << endl;
  }
}
