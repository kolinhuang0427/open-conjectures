// Exact elimination for the larger homogeneous systems from probe.py.
// Both routines operate on a basis of the jet kernel modulo 65537.
// See certificates.md for why a full rank also excludes complex solutions.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
using namespace std;

using F = int;
constexpr int p = 65537;
F mod(int64_t a) {
    int r = a % p;
    return r < 0 ? r + p : r;
}
F mul(F a, F b) { return mod(int64_t(a) * b); }
int inv[65537];

using V = vector<int>;
using Matrix = vector<V>;
// Each row evaluates a necessary polynomial equation at every sample point.
struct Echelon {
    Matrix rows;
    int rank = 0;
    Echelon(int n) : rows(n) {}
    void append(V v) {
        int s = int(v.size());
        for (int i = 0; i < s; i++) {
            if (!v[i])
                continue;
            V &b = rows[i];
            if (b.empty()) {
                int t = inv[v[i]];
                for (int k = i; k < s; k++)
                    v[k] = mul(t, v[k]);
                b = move(v);
                rank++;
                return;
            }
            int a = v[i];
            for (int k = i; k < s; k++)
                v[k] = mod(v[k] - int64_t(a) * b[k]);
        }
    }
    bool full() { return rank == (int)rows.size(); }
};
// Affine simplex of degree at most d, prefixed by 1.
void simplex(Matrix &out, V &v, int i, int d) {
    if (i == (int)v.size()) {
        out.push_back(v);
        return;
    }
    for (int k = 0; k <= d; k++) {
        v[i] = k;
        simplex(out, v, i + 1, d - k);
    }
}
Matrix points(int r, int d) {
    V v(r);
    v[0] = 1;
    Matrix pts;
    simplex(pts, v, 1, d);
    return pts;
}
using A = array<array<int, 8>, 8>;
int det(A M) {
    int a = 1;
    for (int i = 0; i < 5; i++) {
        int j = i;
        while (j < 5 && !M[j][i])
            j++;
        if (j >= 5)
            return 0;
        if (j > i) {
            swap(M[i], M[j]);
            a = mod(-a);
        }
        a = mul(a, M[i][i]);
        for (int k = i + 1; k < 5; k++) {
            int b = mul(M[k][i], inv[M[i][i]]);
            for (int l = i + 1; l < 5; l++)
                M[k][l] = mod(M[k][l] - int64_t(b) * M[i][l]);
        }
    }
    return a;
}
struct Data {
    int m, n, r, K;
    V caps;
    Matrix mono, coeff;
    bool read() {
        if (!(cin >> m >> n >> r >> K))
            return false;
        caps.resize(n + 1);
        for (int i = 1; i <= n; i++)
            cin >> caps[i];
        mono.assign(K, V(m));
        coeff.assign(K, V(r));
        for (int i = 0; i < K; i++) {
            for (int &x : mono[i])
                cin >> x;
            for (int &x : coeff[i])
                cin >> x;
        }
        assert(cin);
        return true;
    }
    V eval(const V &pt) {
        V out;
        for (const auto &row : coeff) {
            int64_t z = 0;
            for (int i = 0; i < r; i++)
                z += int64_t(pt[i]) * row[i];
            out.push_back(mod(z));
        }
        return out;
    }
    // Twice the symmetric coefficient matrix of f, or of d f / d x_drop.
    A quad(const V &coeffs, int drop = -1) {
        A M{};
        for (int j = 0; j < K; j++) {
            int a = -1, b = -1;
            bool used = false;
            for (int k : mono[j]) {
                if (k == drop)
                    used = true;
                else if (a == -1)
                    a = k;
                else
                    b = k;
            }
            if (drop != -1 && !used)
                continue;
            assert(a >= 0 && b >= 0);
            M[a][b] = mod(M[a][b] + coeffs[j]);
            M[b][a] = mod(M[b][a] + coeffs[j]);
        }
        return M;
    }
};
void test2(Data &d) {
    assert(d.n == 7 && d.m == 2 && d.r == 7);
    Matrix pts = points(d.r, 5);
    Echelon space(pts.size());
    vector<A> matrices;
    for (auto &pt : pts)
        matrices.push_back(d.quad(d.eval(pt)));
    Matrix comb;
    for (unsigned mask = 0; mask < 256; mask++)
        if (popcount(mask) == 5) {
            V idx;
            for (int i = 0; i < 8; i++)
                if (mask >> i & 1)
                    idx.push_back(i);
            comb.push_back(idx);
        }
    for (auto &row : comb)
        for (auto &col : comb) {
            if (col < row || space.full())
                continue;
            V v;
            for (auto &M : matrices) {
                A a{};
                for (int i = 0; i < 5; i++)
                    for (int j = 0; j < 5; j++)
                        a[i][j] = M[row[i]][col[j]];
                v.push_back(det(a));
            }
            space.append(move(v));
        }
    cout << "size2 " << space.rank << '/' << pts.size() << endl;
    assert(space.full());
}
// Hyperdeterminant of the three read-once directions must be a square.
// T is arithmetic modulo t^5.
struct T {
    int x[5] = {};
    T(int c = 0) { x[0] = c; }
    T operator+(const T &b) const {
        T c;
        for (int i = 0; i < 5; i++)
            c.x[i] = mod(x[i] + b.x[i]);
        return c;
    }
    T operator-(const T &b) const {
        T c;
        for (int i = 0; i < 5; i++)
            c.x[i] = mod(x[i] - b.x[i]);
        return c;
    }
    T operator*(const T &b) const {
        T c;
        for (int i = 0; i < 5; i++) {
            int64_t z = 0;
            for (int j = 0; j <= i; j++)
                z += int64_t(x[j]) * b.x[i - j];
            c.x[i] = mod(z);
        }
        return c;
    }
};
F squarecondition(const array<T, 8> &coef) {
    auto [R, q1, q2, l3, q3, l2, l1, c] = coef;
    T u = l1 * q1, v = l2 * q2, w = l3 * q3, x = u + v + w - c * R;
    T D = x * x + T(4) * (R * l1 * l2 * l3 - u * v - u * w - v * w + c * q1 * q2 * q3);
    // Necessary fourth-coefficient identity for a square of degree at most six.
    auto [a, b, e, g, h] = D.x;
    F aa = mul(a, a), bb = mul(b, b);
    return mod(64 * mul(aa, mul(a, h)) - 32 * mul(aa, mul(b, g)) - 16 * mul(aa, mul(e, e)) +
               24 * mul(bb, mul(a, e)) - 5 * mul(bb, bb));
}
void test3(Data &d) {
    assert(d.n == 5 && d.m == 3 && (d.r == 2 || d.r == 4));
    int degree = d.r == 2 ? 9 : 16;
    Matrix pts = points(d.r, degree), mults = points(d.r, degree - 5);
    int N = pts.size();
    Echelon space(N);
    V low;
    for (int i = 1; i <= 5; i++)
        if (d.caps[i] == 1)
            low.push_back(i);
    Matrix coeffs;
    for (auto &v : pts)
        coeffs.push_back(d.eval(v));
    for (int i : low) {
        V minors;
        V rest;
        for (int j = 0; j <= 5; j++)
            if (j != i)
                rest.push_back(j);
        for (auto &v : coeffs) {
            A H = d.quad(v, i), a{};
            for (int j = 0; j < 5; j++)
                for (int k = 0; k < 5; k++)
                    a[j][k] = H[rest[j]][rest[k]];
            minors.push_back(det(a));
        }
        for (auto &powers : mults) {
            V row = minors;
            for (int j = 0; j < N; j++)
                for (int k = 1; k < d.r; k++)
                    for (int s = 0; s < powers[k]; s++)
                        row[j] = mul(row[j], pts[j][k]);
            space.append(move(row));
        }
    }
    assert(low.size() == 3 || low.size() == 4);
    cout << "size3 minors=" << space.rank;
    if (low.size() == 3) {
        // Chosen deterministically. A rank certificate, not a probability estimate.
        assert(space.rank == 844);
        mt19937 rng(4179);
        V flag(6);
        for (int i = 0; i < 3; i++)
            flag[low[i]] = 1 << i;
        int lines = 0;
        while (!space.full() && lines < 170) {
            ++lines;
            array<T, 6> x;
            for (int i = 0; i < 6; i++) {
                x[i] = T(rng() % p);
                x[i].x[1] = rng() % p;
            }
            // Each coefficient of t^j is linear in the input polynomial.
            vector<array<T, 8>> forms(d.r);
            for (int k = 0; k < d.K; k++) {
                int mask = 0;
                T v(1);
                for (int i : d.mono[k]) {
                    if (flag[i])
                        mask |= flag[i];
                    else
                        v = v * x[i];
                }
                for (int b = 0; b < d.r; b++)
                    forms[b][mask] = forms[b][mask] + v * T(d.coeff[k][b]);
            }
            V row;
            for (auto &pt : pts) {
                array<T, 8> acc{};
                for (int i = 0; i < 8; i++)
                    for (int k = 0; k < 5; k++) {
                        int64_t t = 0;
                        for (int j = 0; j < d.r; j++)
                            t += int64_t(pt[j]) * forms[j][i].x[k];
                        acc[i].x[k] = mod(t);
                    }
                row.push_back(squarecondition(acc));
            }
            space.append(move(row));
        }
        cout << " lines=" << lines;
    }
    cout << " total=" << space.rank << "/" << N << endl;
    assert(space.full());
}
int main() {
    inv[1] = 1;
    for (int i = 2; i < p; i++)
        inv[i] = mod(-int64_t(p / i) * inv[p % i]);
    for (int i = 1; i < p; i++)
        assert(mul(i, inv[i]) == 1);
    Data d;
    while (d.read()) {
        cout << d.m << " ";
        for (int i = 1; i <= d.n; i++)
            cout << d.caps[i];
        cout << ' ';
        if (d.m == 2)
            test2(d);
        else
            test3(d);
    }
}
