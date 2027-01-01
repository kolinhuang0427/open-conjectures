# Several light pairs with a common coordinate

Owner's probe, 2027-01-01 00:35 UTC. The [single-exception argument](one-exception.md) does not handle the following five-bit profiles. Write $1+z_i=w_i/32$, indexing positions $0,\dots,4$. Set $2^\Delta=w_0w_4/32^2$ and $2^L=w_1w_2w_3/32^3$. All singleton weights are below $\Delta$. The pairs below $\Delta$ are exactly $\{0,j\}$ for $j=1,2$ in the first profile and $j=1,2,3$ in the second. In both cases $t_0+t_4=\Delta$, so the additional slicing condition fails.

I tested the shifted indicator inequality with this fixed budget $L$. The [integer probe](mixed-star.cpp) generates every polynomial with all monomials of weight at most $L$, including both constant choices. Gray code flips one monomial truth table at each step. An integer Walsh transform gives the character sums. On taking absolute values, the tensor product of matrices with diagonals $32$ and off-diagonals $w_i-32$ computes every shifted sum multiplied by $32^6$. All intermediate magnitudes fit in signed 64 bits by the bound $32\cdot46^5$.

| $w$ | $2^L$ | Truth tables | Shifted tests | Equalities | At shift zero |
| --- | --- | ---: | ---: | ---: | ---: |
| 34, 39, 39, 43, 43 | $65403/32768$ | 16,777,216 | 536,870,912 | 160 | 17 |
| 34, 40, 40, 40, 46 | $125/64$ | 8,388,608 | 268,435,456 | 96 | 9 |

The zero polynomial gives 32 equalities in each case. Each coordinate subcube fixing three variables of product exactly $2^L$ gives equality under all eight shifts on the fixed set, by its flat Fourier support. There are two such triples in the first profile and one in the second, each with eight assignments. This accounts for every equality reported. Direct summation on the closest strict witnesses reproduced gaps $2537/262144$ and $45/8192$ at zero shift, respectively. Their supports as binary integers with coordinate zero least significant are $\{24,26,28,30\}$ and $\{18,22,26,30\}$. These fix three coordinates whose product is below the allowed budget.

Run from the repository root with

```sh
TMPDIR=$PWD/scratch g++ -O3 -std=c++20 drafts/algorithmic-method-monomial-fourier-r2/notes/mixed-star.cpp -o scratch/mixed-star
scratch/mixed-star
```

The owner run printed `PASS`. This certifies only these two profiles and the displayed budgets. The calculation does not optimize $L$ separately for each truth table and does not provide an independent check.
