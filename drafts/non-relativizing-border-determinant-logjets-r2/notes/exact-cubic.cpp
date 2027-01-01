// Author search for a near-counterexample with two rank-one directions.
#include "coefficient-rank.hpp"
#include <array>
#include <functional>
#include <tuple>
#include <unordered_map>
using Key = uint32_t; // five bits per exponent
const int max_degree = 17;
int D;
int r; // coordinates on the retained jet kernel
struct Monomials {
  vector<Key> keys;
  unordered_map<Key, int> ids;
  void init(int deg) {
    keys.clear();
    ids.clear();
    // Descending degree in all variables except the first.
    for (int e = 0; e <= deg; e++) {
      auto rec = [&](auto &&self, int i, int left, Key key) -> void {
        if (i == 1) {
          key += (left << 5);
          ids[key] = keys.size();
          keys.push_back(key);
          return;
        }
        for (int h = left; h >= 0; h--)
          self(self, i - 1, left - h, key + (h << (5 * i)));
      };
      rec(rec, r - 1, deg - e, e);
    }
  }
  int index(Key key) const { return ids.at(key); }
  int size() const { return keys.size(); }
} basis[max_degree + 1];
Key unit(int i) { return Key(1) << (5 * i); }

struct Form {
  int d;
  V values;
  Form() : d(-1) {}
  explicit Form(int deg) : d(deg), values(basis[d].size()) {}
  void add(const Form &f, int sign = 1) {
    if (d < 0)
      *this = Form(f.d);
    assert(d == f.d);
    for (int i = 0; i < int(values.size()); i++)
      values[i] = mod(values[i] + sign * f.values[i]);
  }
  Form operator*(const Form &b) const {
    Form out(d + b.d);
    W tmp(out.values.size());
    for (int i = 0; i < int(values.size()); i++)
      if (values[i])
        for (int j = 0; j < int(b.values.size()); j++)
          if (b.values[j])
            tmp[basis[out.d].index(basis[d].keys[i] + basis[b.d].keys[j])] +=
                int64_t(values[i]) * b.values[j];
    for (int i = 0; i < int(tmp.size()); i++)
      out.values[i] = mod(tmp[i]);
    return out;
  }
};
using Square = vector<vector<Form>>;
Form minor(const Square &A, V rows, V cols) {
  if (rows.size() == 1)
    return A[rows[0]][cols[0]];
  int i = rows.back();
  rows.pop_back();
  Form out;
  for (int j = 0; j < int(cols.size()); j++) {
    V sub = cols;
    sub.erase(sub.begin() + j);
    out.add(A[i][cols[j]] * minor(A, rows, sub),
            ((j + rows.size()) % 2) ? -1 : 1);
  }
  return out;
}
V omit(int omit_index) {
  V out;
  for (int j = 0; j < 5; j++)
    if (j != omit_index)
      out.push_back(j);
  return out;
}

struct Cubic {
  Form tensor[6][6][6];
  void read(int m) {
    for (auto &a : tensor)
      for (auto &b : a)
        for (auto &c : b)
          c = Form(1);
    for (int j = 0; j < m; j++) {
      V v(3);
      for (auto &a : v)
        cin >> a;
      assert(is_sorted(v.begin(), v.end()));
      int scale = v[0] == v[2] ? 6 : (v[0] == v[1] || v[1] == v[2] ? 2 : 1);
      Form q(1);
      for (int k = 0; k < r; k++) {
        int z;
        cin >> z;
        q.values[basis[1].index(unit(k))] = mod(scale * z);
      }
      do {
        tensor[v[0]][v[1]][v[2]] = q;
      } while (next_permutation(v.begin(), v.end()));
    }
    assert(cin);
  }

  // det H of degree five and coordinates of adj(H) w of degree nine.
  vector<Form> equations(int x, bool extra = false) const {
    V z;
    for (int j = 0; j < 6; j++)
      if (j != x)
        z.push_back(j);
    Square H(5, vector<Form>(5)), J = H;
    for (int i = 0; i < 5; i++)
      for (int j = 0; j < 5; j++)
        H[i][j] = tensor[x][z[i]][z[j]];
    vector<Form> out;
    out.push_back(minor(H, omit(-1), omit(-1)));
    for (int i = 0; i < 5; i++)
      for (int j = i; j < 5; j++) {
        J[i][j].add(minor(H, omit(j), omit(i)), (i + j) % 2 ? -1 : 1);
        J[j][i] = J[i][j];
      }
    vector<Form> w(5);
    for (int i = 0; i < 5; i++)
      for (int j = 0; j < 5; j++)
        for (int k = 0; k < 5; k++)
          w[i].add(tensor[z[i]][z[j]][z[k]] * J[j][k]);
    for (int i = 0; i < 5; i++) {
      Form f;
      for (int j = 0; j < 5; j++)
        f.add(J[i][j] * w[j]);
      out.push_back(move(f));
    }
    if (extra) {
      // All degree-thirteen cofactors of the augmented symmetric matrix.
      Square B = H;
      for (int i = 0; i < 5; i++)
        B[i].push_back(w[i]);
      B.push_back(w);
      B.back().push_back(Form(9));
      for (int j = 0; j < 5; j++)
        for (int k = j; k < 5; k++) {
          auto rows = omit(j), cols = omit(k);
          rows.push_back(5);
          cols.push_back(5);
          out.push_back(minor(B, rows, cols));
        }
    }
    return out;
  }
};
void macaulay(const vector<Form> &forms, Rows &matrix) {
  auto &target = basis[D];
  vector<tuple<int, int, Key>> tasks;
  for (int i = 0; i < int(forms.size()); i++) {
    auto &f = forms[i];
    for (auto key : basis[D - f.d].keys)
      if (f.d != 13 || key % 32 == 0)
        tasks.emplace_back(key % 32, i, key);
  }
  sort(tasks.begin(), tasks.end(), greater<>());
  for (auto [e, i, key] : tasks) {
    const Form &f = forms[i];
    W v(target.size());
    for (int j = 0; j < int(f.values.size()); j++)
      v[target.index(key + basis[f.d].keys[j])] = f.values[j];
    matrix.push(move(v));
    if (matrix.d == matrix.rank)
      break;
  }
}

// Matrix rows are ordered to scan the free indices from left to right.
V free_indices(const Rows &E) {
  V ids;
  for (int i = 0; i < E.d; i++)
    if (E.a[i].empty())
      ids.push_back(i);
  return ids;
}
V image(const V &u, const M &A) {
  W tmp(A[0].size());
  for (int i = 0; i < int(u.size()); i++)
    if (u[i])
      for (int j = 0; j < int(tmp.size()); j++)
        tmp[j] += int64_t(u[i]) * A[i][j];
  V out(tmp.size());
  for (int i = 0; i < int(tmp.size()); i++)
    out[i] = mod(tmp[i]);
  return out;
}
M multiply(const M &A, const M &B) {
  M C;
  for (auto &row : A)
    C.push_back(image(row, B));
  return C;
}
void compare(const V &a, const V &b, Rows &E) {
  W w(a.size());
  for (int j = 0; j < int(a.size()); j++)
    w[j] = a[j] - b[j];
  E.push(move(w));
}
void test_higher(Rows &E) {
  auto &mon = basis[D];
  V ids = free_indices(E);
  M U = E.dual();
  int h = ids.size();
  cout << " dual=" << h << flush;
  vector<M> X(r);
  for (int id : ids) {
    auto key = mon.keys[id];
    assert(key % 32);
    for (int i = 1; i < r; i++)
      X[i].push_back(U[mon.index(key - 1 + unit(i))]);
  }
  // Evaluate relations for monomials divisible by the first coordinate.
  Rows R(h);
  int count = 0;
  for (int id = 0; id < mon.size(); id++) {
    auto key = mon.keys[id];
    if (!(key % 32) || E.a[id].empty())
      continue;
    for (int i = 1; i < r; i++)
      compare(image(U[id], X[i]), U[mon.index(key - 1 + unit(i))], R);
    if (++count == 400)
      break;
  }
  int rounds = 0;
  do {
    cout << " ->" << h - R.rank << flush;
    if (!R.rank || h == R.rank)
      break;
    M K = R.dual();
    V select = free_indices(R);
    h = select.size();
    R = Rows(h);
    for (int i = 1; i < r; i++) {
      M B = multiply(X[i], K), Y;
      for (int j : select)
        Y.push_back(B[j]);
      for (int j = 0; j < int(B.size()); j++)
        compare(B[j], image(K[j], Y), R);
      X[i] = move(Y);
    }
  } while (++rounds < 20);
  assert(h == 16 && !R.rank);
  cout << endl;
}

int main() {
  inv[1] = 1;
  for (int i = 2; i < p; i++)
    inv[i] = mod(-int64_t(p / i) * inv[p % i]);
  for (int i = 1; i < p; i++)
    assert(mod(int64_t(i) * inv[i]) == 1);
  int m;
  string label;
  int previous = -1;
  while (cin >> label >> r >> m) {
    assert(r == 4 || r == 5);
    D = r == 4 ? 17 : 15;
    if (previous != r) {
      for (int i = 0; i <= D; i++)
        basis[i].init(i);
      previous = r;
    }
    Cubic c;
    c.read(m);
    vector<Form> eqs;
    V low;
    for (int i = 0; i < 5; i++)
      if (label[i] == '1') {
        low.push_back(i + 1);
        for (auto &f : c.equations(i + 1, r == 5))
          eqs.push_back(move(f));
      }
    assert(low.size() == 2);
    Rows matrix(basis[D].size());
    macaulay(eqs, matrix);
    cout << label << " vars=" << r << " rank=" << matrix.rank << "/" << matrix.d
         << endl;
    if (r == 5)
      test_higher(matrix);
    else
      assert(matrix.rank == matrix.d);
  }
}
