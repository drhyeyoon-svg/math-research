# Positive integers all of whose divisor-pair sums are squares have at most five distinct prime factors

OEIS A235334 · candidate proof for independent review · first draft 27 December 2026, revised 28 December 2026

> **Status.** This is a proof candidate. It has been re-derived and checked numerically
> (see `verify/`), but it has **not** been peer reviewed and is **not** formalized in Lean.
> No priority claim is made. English translation of `omega5-proof-ko.md`.
>
> This reading copy contains the same theorem and proof as the reference PDF
> [`omega5-proof-en.pdf`](omega5-proof-en.pdf) (version 0.1.1, 28 December 2026; source
> `omega5-proof-en.tex`). The PDF includes additional notes on earlier work and AI assistance.

**Theorem.** Let $n$ be a positive integer such that

$$
P(n):\qquad d+e \text{ is a perfect square for all positive integers } d,e \text{ with } de=n .
$$

Then the number $\omega(n)$ of distinct prime factors of $n$ satisfies

$$
\boxed{\omega(n)\le 5.}
$$

Nothing is assumed beyond $P(n)$: not oddness, not squarefreeness, not the shape $4t^4-1$.
The square root may differ from one divisor pair to the next. The proof uses no numerical
search and no elliptic curves. (The conjecture attached to A235334 asserts much more, namely
that $n$ is a product of twin primes for $n>3$.)

## 1. A determinant lemma

For increasing nonnegative reals $x_1<\cdots<x_m$ and $y_1<\cdots<y_m$ put

$$
\Delta(x)=\prod_{i<j}(x_j-x_i),\qquad
D_m(\alpha;x,y)=\det\bigl[(1+x_i y_j)^\alpha\bigr]_{i,j=1}^m .
$$

We need the four pairs $(m,\alpha)=(4,\tfrac12),\ (3,-\tfrac12),\ (2,-\tfrac32),\ (1,-\tfrac52)$.
For each of them the sign of the determinant does not depend on the sequences, and

$$
0<|D_m(\alpha;x,y)|\le C_m(\alpha)\,\Delta(x)\,\Delta(y),\qquad
C_m(\alpha)=\prod_{j=0}^{m-1}\left|\binom{\alpha}{j}\right| .
\tag{1}
$$

**Proof.** For $m=1$ we have $0<(1+x_1y_1)^{-5/2}\le 1$.

For the step from $(m-1,\alpha-1)$ to $(m,\alpha)$, pull the factor $(1+x_iy_1)^\alpha$ out of
row $i$ and put

$$
u_i=\frac{x_i}{1+x_i y_1},\qquad v_j=y_j-y_1 .
$$

Since $\dfrac{1+x_iy_j}{1+x_iy_1}=1+u_iv_j$, the remaining matrix has entries $(1+u_iv_j)^\alpha$,
and its first column consists of ones because $v_1=0$. The $u_i$ are strictly increasing.
Subtract from each row the row above it (from the bottom up) and expand along the first column.
Each difference is an integral of a derivative,

$$
(1+u_{i+1}v_j)^\alpha-(1+u_iv_j)^\alpha=\int_{u_i}^{u_{i+1}}\alpha\,v_j\,(1+zv_j)^{\alpha-1}\,dz ,
$$

so by multilinearity of the determinant

$$
D_m=\Bigl(\prod_i(1+x_i y_1)^\alpha\Bigr)\,\alpha^{m-1}\Bigl(\prod_{j=2}^m v_j\Bigr)
\int_{u_1}^{u_2}\!\!\cdots\!\int_{u_{m-1}}^{u_m}
D_{m-1}\bigl(\alpha-1;\,z,\,(v_2,\ldots,v_m)\bigr)\,dz_{m-1}\cdots dz_1 .
$$

In the interior of the domain of integration $z_1<\cdots<z_{m-1}$, and $0<v_2<\cdots<v_m$.
By the induction hypothesis the integrand has a constant sign and never vanishes there, so the
integral is nonzero. The factor in front also has a fixed sign. This proves non-vanishing and
constancy of sign at every level.

For the size bound use

$$
\int_{u_1}^{u_2}\!\!\cdots\!\int_{u_{m-1}}^{u_m}\Delta(z)\,dz_{m-1}\cdots dz_1
=\det\left[\frac{u_{i+1}^{\,j}-u_i^{\,j}}{j}\right]_{i,j=1}^{m-1}
=\frac{\Delta(u)}{(m-1)!}.
$$

The first equality integrates the Vandermonde matrix row by row. The second follows by taking
the denominators out of the columns and recognising row differences of the Vandermonde matrix
of size $m$. Moreover

$$
\Delta(u)=\frac{\Delta(x)}{\prod_i(1+x_i y_1)^{m-1}},\qquad
\Delta(v_2,\ldots,v_m)\prod_{j=2}^m v_j=\Delta(y).
$$

The leftover factor $\prod_i(1+x_iy_1)^{\alpha-m+1}$ is at most $1$ because $\alpha-m+1<0$ in all
four cases, and the constant is
$|\alpha|^{m-1}C_{m-1}(\alpha-1)/(m-1)!=C_m(\alpha)$, since
$\binom{\alpha}{j}=\frac{\alpha}{j}\binom{\alpha-1}{j-1}$. This is (1).
In particular $C_4(\tfrac12)=1\cdot\tfrac12\cdot\tfrac18\cdot\tfrac1{16}=\tfrac1{256}$. $\square$

## 2. An integer matrix built from divisor pairs

Let $1=a_1<a_2<a_3<a_4$ and $1=b_1<b_2<b_3<b_4$ be integers with $a_ib_j\mid n$ for all $i,j$.
By $P(n)$ the numbers

$$
Z_{ij}=\sqrt{a_ib_j+\frac{n}{a_ib_j}}
=\frac{\sqrt n}{\sqrt{a_i}\sqrt{b_j}}\sqrt{1+\frac{a_i^2b_j^2}{n}}
$$

are integers. Apply (1) with $x_i=a_i^2$ and $y_j=b_j^2/n$. First, $\det Z\ne 0$; being an
integer, $|\det Z|\ge 1$. Second,

$$
1\le|\det Z|\le\frac{\Delta(a^2)\,\Delta(b^2)}{256\,n^4\sqrt{\prod_i a_ib_i}} .
\tag{2}
$$

Here $n^{-4}$ arises as $n^{2}$ from the four rows times $n^{-6}$ from the six differences in
$\Delta(y)$. For all $i<j$ we have $a_j^2-a_i^2<a_j^2$, and likewise for $b$. Hence (2) gives

$$
256\,n^4<(a_2b_2)^{3/2}(a_3b_3)^{7/2}(a_4b_4)^{11/2}.
\tag{3}
$$

## 3. Two configurations exclude six prime factors

Suppose distinct primes $p_1<\cdots<p_6$ all divide $n$. In each configuration below the
primes used for the rows are disjoint from those used for the columns, so all sixteen products
are products of distinct primes dividing $n$, and therefore divide $n$. (In configuration II
only $p_1p_2>p_2$ is needed for monotonicity.)

| Configuration | Row divisors | Column divisors |
|---|---|---|
| I | $1,\ p_1,\ p_3,\ p_5$ | $1,\ p_2,\ p_4,\ p_6$ |
| II | $1,\ p_1,\ p_2,\ p_1p_2$ | $1,\ p_3,\ p_4,\ p_5$ |

Write $X$ and $Y$ for the right-hand side of (3) in the two cases:

$$
X=(p_1p_2)^{3/2}(p_3p_4)^{7/2}(p_5p_6)^{11/2},\qquad
Y=p_1^{7}p_2^{9}p_3^{3/2}p_4^{7/2}p_5^{11/2}.
$$

Raise the first inequality to the fifth power, the second to the sixth, and multiply.
With $Q=p_1p_2p_3p_4p_5p_6$, collecting exponents gives

$$
256^{11}n^{44}<X^5Y^6
=Q^{44}\left(\frac{p_1}{p_4}\right)^{11/2}\left(\frac{p_2}{p_3}\right)^{35/2}\left(\frac{p_5}{p_6}\right)^{33/2}
<Q^{44}\le n^{44},
$$

a contradiction. Hence $\omega(n)\le 5$. $\square$

## 4. Scope and remarks

- The six primes are any six distinct prime factors of $n$; it is not assumed that $n$ equals
  their product.
- A Vandermonde-type upper bound alone cannot rule out that the integer determinant is zero.
  The sign induction of Section 1 (strict non-vanishing in the interior) is what closes this gap.
- It is not claimed that some $n$ with $P(n)$ actually has five prime factors; the method only
  excludes six or more. For the twin-prime products that make up all known terms $n>3$,
  $\omega(n)=2$.
- The contradiction in Section 3 does not even need the factor $256^{11}$.
- The determinant lemma of Section 1 is not claimed as new. For exponents $r\ge0$ outside
  $\{0,1,\dots,m-2\}$ and positive increasing sequences, T. Jain, *Hadamard powers of some
  positive matrices* ([arXiv:1803.06803](https://arxiv.org/abs/1803.06803), Theorem 2.4),
  shows that every minor of $[(1+x_iy_j)^r]$ is nonzero and that all minors of the same size
  have the same sign (the sign may differ from one size to another); this contains the
  non-vanishing for $(m,\alpha)=(4,\tfrac12)$. Closed formulas for determinants of this type
  divided by $\Delta(x)\Delta(y)$ appear in A. Yu. Orlov, *New solvable matrix integrals*
  ([arXiv:nlin/0209063](https://arxiv.org/abs/nlin/0209063), eqs. (46)–(48)); setting $n=4$, $a=\tfrac52$ there gives
  $c_4=-256$, so $1/|c_4|=\tfrac1{256}$, the same constant. Section 1 derives the bound
  independently. For Vandermonde-type integral identities in
  general see P. J. Forrester and S. O. Warnaar, *The importance of the Selberg integral*,
  Bull. Amer. Math. Soc. 45 (2008) ([arXiv:0710.3981](https://arxiv.org/abs/0710.3981)).
  None of these concerns A235334. What is put forward here is the application to divisor
  pairs and the combination of two configurations that gives the absolute bound 5.

## 5. What was checked

See `verify/`:

- `check_lemma.py`: the box-integral identity for $m=3,4$ (symbolic); the four constants
  $C_m(\alpha)$ as exact rationals ($\tfrac1{256},\tfrac3{16},\tfrac32,1$);
  random high-precision tests that $D_m$ keeps one sign, never vanishes, and satisfies (1);
  the exponent bookkeeping of $X^5Y^6/Q^{44}$ (symbolic).
- `check_inequality.py`: a random test of the upper bound in (2) and of $\det Z\ne0$, with
  real $n$. It does not test the lower bound $1\le|\det Z|$. That bound follows because $P(n)$
  makes every entry of $Z$ an integer and (1) gives $\det Z\ne0$.

These checks support the argument; the proof itself is the text above.

References: [OEIS A235334](https://oeis.org/A235334) ·
[Left to Solve problem page](https://lefttosolve.com/p/oeis-a235334)
