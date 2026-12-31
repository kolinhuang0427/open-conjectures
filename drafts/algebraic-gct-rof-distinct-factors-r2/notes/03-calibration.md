# Interpolation boundary and small-field checks

Run from repository root with
```sh
.venv/bin/python drafts/algebraic-gct-rof-distinct-factors-r2/notes/scout.py
```
This is the scout's finite probe, separate from the eventual independent check.

## Correction to the small-field discussion in #23

[The original entry, line 68](../../../conjectures/algebraic-gct-sum-prod-rof-hor-r2/CONJECTURE.md#L68) says the $(3,1)\to P_4$ witness is blocked over $\mathbb F_3$. Over this field take $Q_t(u,v)=1+u+v+tuv$. Then
$$-\sum_{t\in\mathbb F_3}Q_t(x_1,x_2)Q_t(x_3,x_4)=x_1x_2x_3x_4.$$
Indeed $\sum 1=\sum t=0$ and $\sum t^2=-1$. For $t=0,2$ the polynomial $Q_t$ has constant and both linear coefficients 1, and commutator $t-1\ne0$ at zero. For $t=0$ it is affine and for $t=2$ it equals $((1+2u)(1+2v)+1)/2$, so both are read-once. For $t=1$ use two separate factors $1+u$ and $1+v$ in each block. Thus each summand is a valid product and each variable belongs to exactly one factor. The script's first line gives the 16 multilinear coefficients in paired order, fifteen zeroes followed by one. The witness is below #23's proposed forbidden threshold 9. It corrects the calibration only.

Also, the PDF obtained from [TR10-011/download](https://eccc.weizmann.ac.il/report/2010/011/download) on 2026-12-31 has §7.1, Theorems 7.1 and 7.2 for the $n/3$ statements. Its item 8.3 is a definition. The separate citation in #23 to Theorem 8.3 giving $m^2$ may refer to a different version. I have not identified that version.

## Infinite equality grid

Let $q$ be a prime power and $s\ge1$. Work over $K=\mathbb F_q(z)$ with $z$ an indeterminate. Set $Z=1+\sum_{j=1}^s(z x_{2j-1}+x_{2j})$ and $Y_j=x_{2j-1}x_{2j}$. For $a\in\mathbb F_q^s$ write $Q_a=Z+\sum a_jY_j$. Every $Q_a$ is a normalized valid factor. Indeed $zu+v+a uv$ is read-once since it equals $((z+a v)(1+a u)-z)/a$ when $a\ne0$, and is affine at zero parameter. The commutator value on each pair is $a_j-z\ne0$, and between pairs it is the negative product of two nonzero linear coefficients. Hence $Q_a$ is irreducible. The parameters give distinct factors.

Write
$$G_t=\prod_{a:\,\sum a_j=t} Q_a,\qquad
U=\left\{\sum a_jY_j:\sum a_j=0\right\},\qquad
L_U(W)=\prod_{u\in U}(W+u).$$
The $Y_j$ are linearly independent over $\mathbb F_q$, so $\dim U=s-1$. The polynomial $L_U$ defines an $\mathbb F_q$-linear map. Start with $L_{\{0\}}(W)=W$ and, adding a basis element $v\notin U$, use
$$L_{U+\mathbb F_qv}(W)=L_U(W)^q-L_U(v)^{q-1}L_U(W).$$
This follows by splitting over the $q$ cosets and using $\prod_{c\in\mathbb F_q}(X+cY)=X^q-XY^{q-1}$. Thus $G_t=A+tB$ with $A=L_U(Z)$ and $B=L_U(Y_1)$. In the product for $B$ every standard vector parameter $e_j$ occurs because its coordinate sum equals 1. It contributes $Y_j$. No parameter is zero, so $B\ne0$ and $Y_1\cdots Y_s\mid B$.

On $q-1$ disjoint copies,
$$-\sum_{t\in\mathbb F_q}\prod_{b=1}^{q-1}G_t^{(b)}=\prod_{b=1}^{q-1} B^{(b)},$$
because the negative sum extracts the coefficient of $t^{q-1}$ on polynomials of degree at most $q-1$. The zero-th moment vanishes in characteristic dividing $q$, and the other moments follow from cyclicity of $\mathbb F_q^\times$. This gives $m=q$, $k=q^{s-1}$, $r=2s(q-1)$, exactly $m^r=(mk)^{2(m-1)}$. The case $s=1$ generalizes to all $m$ by ordinary interpolation as in [the unpowered boundary](02-odd-variables.md).

This kills my first proposal $r\le2(m-1)+2\lfloor\log_2 m\rfloor\lfloor\log_2 k\rfloor$. Already $(q,s)=(3,2)$ gives $r=8$ versus $6$. No challenge to #23 follows from this grid since $q^{s-1}\ge1+(s-1)(q-1)$.

The script expanded the products over independent $Z,Y_1,\ldots,Y_s$ in 19 cases, $q=2,3,4,5,7,11$ and $1\le s\le 5,4,3,3,2,2$, respectively. It checked every coefficient identity, nonvanishing and divisibility of $B$, the extraction moments and the integer thresholds. The proof above explains why the substitution for $Z,Y_j$ keeps $B$ nonzero.

## A ternary two-factor attack

I tried to violate the $m=3,k=2$ threshold $r\le6$ in a restricted model over $\mathbb F_3$. Take every summand to be the product of two normalized full-support valid factors, each having every linear coefficient equal to 1. With $r>0$ and three summands their nonzero scalar multipliers sum to zero and hence coincide. Scale all to 1.

The recursive search uses $1+U+V+cUV$ for disjoint nonempty sets of variables on the two sides, with $U,V$ having zero constant. Every normalized ROP with linear coefficients 1 has this form. Its root is additive or a scaled product plus a constant. Subtract the two child constants, rescaling to give the actual contributions on the separate sets of variables. Nonzero linear coefficients at a product force both child constants nonzero. This gives the displayed form, whose cross-pair coefficients are all $c$. Conversely for $c\ne0$, write $1+((1+cU)(1+cV)-1)/c$. Within a valid factor, $c\in\{0,2\}$ everywhere. At a multiplication of normalized disjoint factors $c=1$.

Each pair of variables in a product sees two labels $u,v\in\{0,2\}$. Its $xy$ coefficient is $2+u+v$ and its $x^2y^2$ coefficient is $uv$. For a zero sum of three products, the three pairs of labels on an edge must agree as multisets. This follows by looking at $uv$ first to count pairs $\{2,2\}$ and then at $u+v$ to distinguish the remaining possibilities. At four variables the search found 52 valid full-support factors, 645 classes of products by edge multisets and 5,130 unordered triples of **distinct** products inside the classes. None summed to zero. A repeated product in a zero sum of three forces all equal.

Hence $r\ge5$ would force all three products to coincide on every set of at most four variables, since some dividing variable was zeroed. Any difference of two of the products must then be identically zero by the [two-term bound](01-entropy.md) applied on a minimal support where they differ. Thus this restricted ternary family cannot violate the conjecture in any number of variables, conditional on the enumeration and the two-term proof. The script also checked products with one read, allowing disjoint factors at the top. There were 109 profiles in four variables and 1,053 in five. The search on unordered first pairs with a forced third found 54 nonzero proper-restriction cancellations in four variables and none in five. It excludes neither nonuniform linear coefficients nor general fields.
