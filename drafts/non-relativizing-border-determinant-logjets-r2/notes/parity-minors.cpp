// Author's incidence test for cubic parity kernels. See notes/symmetry.md.
// Build under the candidate folder. Inputs from notes/parity.py.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
constexpr int p = 65537;
using vec = vector<int>;
using mat = vector<vec>;
int inv[p];
inline int red(long long a) {
    int c = a % p;
    return c < 0 ? c + p : c;
}
inline int mul(int a, int b) { return red(1LL * a * b); }
struct Echelon {
    mat rows;
    int rank = 0;
    Echelon(int n) : rows(n) {}
    bool full() const { return rank == (int)rows.size(); }
    void add(vec v) {
        int n = v.size();
        assert(n == (int)rows.size());
        for (int i = 0; i < n; i++) {
            if (!v[i])
                continue;
            auto &q = rows[i];
            if (q.empty()) {
                int t = inv[v[i]];
                for (int j = i; j < n; j++)
                    v[j] = mul(t, v[j]);
                q = move(v);
                rank++;
                return;
            }
            int t = v[i];
            for (int j = i; j < n; j++)
                v[j] = red(v[j] - 1LL * t * q[j]);
        }
    }
};
void simplex(mat &out, vec &v, int i, int d) {
    if (i == (int)v.size()) {
        out.push_back(v);
        return;
    }
    for (int a = 0; a <= d; a++) {
        v[i] = a;
        simplex(out, v, i + 1, d - a);
    }
}
mat points(int k, int d) {
    vec v(k);
    v[0] = 1;
    mat out;
    simplex(out, v, 1, d);
    return out;
}
using Q = array<int, 4>; // polynomials modulo z^4
Q operator+(Q a, Q b) {
    for (int i = 0; i < 4; i++)
        a[i] = red(a[i] + b[i]);
    return a;
}
Q operator-(Q a, Q b) {
    for (int i = 0; i < 4; i++)
        a[i] = red(a[i] - b[i]);
    return a;
}
Q operator*(Q a, Q b) {
    Q c{};
    for (int i = 0; i < 4; i++) {
        long long x = 0;
        for (int j = 0; j <= i; j++)
            x += 1LL * a[j] * b[i - j];
        c[i] = red(x);
    }
    return c;
}
Q operator*(int a, Q b) {
    for (int &i : b)
        i = mul(a, i);
    return b;
}
int det4(int A[4][4]) {
    int d = 1;
    for (int i = 0; i < 4; i++) {
        int k = i;
        while (k < 4 && !A[k][i])
            k++;
        if (k == 4)
            return 0;
        if (k > i) {
            swap(A[k], A[i]);
            d = red(-d);
        }
        d = mul(d, A[i][i]);
        for (int j = i + 1; j < 4; j++) {
            int t = mul(A[j][i], inv[A[i][i]]);
            for (int l = i + 1; l < 4; l++)
                A[j][l] = red(A[j][l] - 1LL * t * A[i][l]);
        }
    }
    return d;
}
void test(const mat &basis) {
    int k = basis.size();
    int extra = k <= 3 ? 0 : (k == 4 ? 1 : 2);
    mat pts = points(k, 8 + extra), multipliers = points(k, extra);
    int N = pts.size();
    mat coeff(N, vec(28));
    for (int i = 0; i < N; i++)
        for (int a = 0; a < k; a++)
            for (int b = 0; b < 28; b++)
                coeff[i][b] = red(coeff[i][b] + 1LL * basis[a][b] * pts[i][a]);
    Echelon rows(N);
    mt19937 rng(71337);
    int lines = 0;
    while (lines < 36 && !rows.full()) {
        ++lines;
        array<Q, 3> u;
        for (auto &q : u)
            q = {int(rng() % p), int(rng() % p), 0, 0};
        array<Q, 10> uu;
        int t = 0;
        for (int a = 0; a < 3; a++)
            for (int b = a; b < 3; b++)
                for (int c = b; c < 3; c++)
                    uu[t++] = u[a] * u[b] * u[c];
        mat values(5, vec(N));
        for (int i = 0; i < N; i++) {
            Q g{};
            for (int j = 0; j < 10; j++)
                g = g + coeff[i][j] * uu[j];
            array<Q, 6> M{};
            for (int j = 0; j < 3; j++)
                for (int l = 0; l < 6; l++)
                    M[l] = M[l] + coeff[i][10 + 6 * j + l] * u[j];
            auto [a, b, c, d, e, f] = M;
            Q D = a * (d * f - e * e) - b * (b * f - c * e) + c * (b * e - c * d);
            for (int drop = 0; drop <= 4; drop++) {
                int A[4][4] = {};
                int w = 0;
                for (int j = 0; j < 5; j++)
                    if (j != drop) {
                        if (j < 4) {
                            A[w][0] = g[j];
                            A[w][2] = D[j];
                        }
                        if (j > 0) {
                            A[w][1] = g[j - 1];
                            A[w][3] = D[j - 1];
                        }
                        w++;
                    }
                values[drop][i] = det4(A);
            }
        }
        for (auto &r : values)
            for (const auto &m : multipliers) {
                if (rows.full())
                    break;
                vec v = r;
                for (int i = 0; i < N; i++)
                    for (int j = 1; j < k; j++)
                        for (int l = 0; l < m[j]; l++)
                            v[i] = mul(v[i], pts[i][j]);
                rows.add(move(v));
            }
    }
    cout << " k=" << k << " lines=" << lines << " rank=" << rows.rank << "/" << N << endl;
}
int main() {
    inv[1] = 1;
    for (int i = 2; i < p; i++)
        inv[i] = red(-1LL * (p / i) * inv[p % i]);
    for (int i = 1; i < p; i++)
        assert(mul(i, inv[i]) == 1);
    string tag;
    int k;
    while (cin >> tag >> k) {
        assert(k >= 1 && k <= 5);
        mat basis(k, vec(28));
        for (auto &row : basis)
            for (int &v : row)
                cin >> v;
        assert(cin);
        cout << tag;
        test(basis);
    }
}
