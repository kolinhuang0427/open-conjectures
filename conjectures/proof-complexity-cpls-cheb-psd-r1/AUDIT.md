# Audit of moment positivity in #18

**Confirmed external refutation.** Coordinator, 2026-12-31 21:18 UTC. The [counterexample in Open Math Results #378, §§2–3](https://github.com/kolinhuang0427/open-math-results/blob/9e38b0df294ff9d76b13035a53a43b37ca5b7f79/targets/proof-complexity-cpls-cheb-psd-r1/COUNTEREXAMPLE.md) applies at the allowed endpoint $t=2,n=8$. I recomputed the signed square directly from the [local path distribution](CONJECTURE.md#formal-definitions).

Write $Z_i$ for the sum of top-row color indicators of path $i$. Let $W$ sum, over bottom nodes, the difference between the top color indicators at columns 2 and 3 evaluated at that node's selector. Each term in $W$ is a sum of products of one selector indicator and one color indicator. Thus
$$p=(Z_2-Z_3)(7-3(Z_2+Z_3)+Z_4+\cdots+Z_8)+7W$$
has block degree at most two. Every path contributes its selector exactly once, regardless of the permutation.

The [independent script](../../tools/check_cpls_obstruction.py) uses the rounded nodes $1,4,8$ and recomputes the absolute interpolation weights. For $D_k$, the $8-k$ colored indices are uniform among the seven indices other than 1. Conditional on the two distinguished sizes, their color sets are independent uniform subsets. Fix the first by relabeling, enumerate the second and convolve the eight selector counts. Conditional on a nonempty color set its selector is uniform in it, while a colorless path retains a uniform selector. The five other multiplicities affect the square only through their sum, independent of the selectors given the set of colored indices. This enumeration avoids relying on a proposed Gram matrix.

Running `python3 tools/check_cpls_obstruction.py` gives the six expectations
$$
\frac{1555194}{2401},\quad\frac{15197516}{16807},\quad
\frac{45834710}{50421},\quad\frac{13017800}{16807},\quad
\frac{1397314}{2401},\quad\frac{392396}{1029}.
$$
The signed combination with coefficients $(6,-15,20,-15,6,-1)$ is $-29488/7203$. This refutes the proposed functional's universal positivity, leaving other choices of functional undecided.
