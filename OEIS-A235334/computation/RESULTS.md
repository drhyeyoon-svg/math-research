# Exhaustive check for t ≤ 10^7

`a235334_check.c` factors $A=2t^2-1$ and $B=2t^2+1$ for every $1\le t\le T$ by sieving
(roots of $2t^2\equiv\pm1$ modulo each prime up to $\sqrt{2T^2+1}$), and then tests, for
squarefree $n=AB=4t^4-1$, whether $d+n/d$ is a perfect square for every divisor $d$ of $n$.

Build and run (about half a minute and roughly 1.5 GB of memory for $T=10^7$):

```
gcc -O3 -march=native -o a235334_check a235334_check.c -lm
./a235334_check 10000000
```

## Output for T = 10^7 (27 December 2026)

| Quantity | Value |
|---|---:|
| $t\le10^7$ with $P(4t^4-1)$ | 54,756 (this includes $t=1$, $n=3$) |
| … of which $2t^2-1$ or $2t^2+1$ is composite | **0** |
| cases where $A$ or $B$ is composite and $p+n/p$ is a square for every *prime* $p\mid n$ | 0 |
| squarefree $n$ for which $A$ or $B$ is composite and at least one non-trivial divisor pair has a square sum | 362 |
| … with at least two such pairs | 3 |

"Non-trivial" excludes the pairs $(1,n)$ and $(A,B)$, whose sums are always squares.
The last three rows count squarefree $n$ only: the program skips every $t$ for which
$2t^2-1$ or $2t^2+1$ has a square factor, so non-squarefree $n$ are not included in the
counts 0, 362 and 3.

For $t\le400$ the list of $t$ with $P(4t^4-1)$ was compared with a direct divisor enumeration
and agrees: 1, 3, 6, 21, 24, 36, 42, 45, 87, 102, 132, 153, 186, 204, 228, 237, 273, 297, 300,
321, 375.

## What this does and does not show

- Every term of A235334 with $3<n\le 4\cdot10^{28}-1$ is a product of two twin primes.
  (This uses the known reduction that any $n>3$ with $P(n)$ equals $4t^4-1$ for some $t\ge2$,
  and that such $n$ is squarefree; in reduction R2,
  [pull request #116707](https://github.com/lefttosolve2/open-math-agents/pull/116707), these are the lemma `normalize` and the
  theorem `squarefree_of_factor_sums`, respectively.)
- It is a finite verification. It proves nothing beyond the stated range.
- Even when $n$ is squarefree, the existence of one non-trivial divisor pair with a square
  sum does not by itself force both $A$ and $B$ to be prime (362 values of $t$).

Lines beginning with `P(n)` list the first 40 values of $t$ that pass; lines beginning with
`PAIR` list the near misses.

## Revision note (27 December 2026)

An earlier version of the program compared `d*d > n` in the near-miss loop. For large
divisors that product does not fit in 128 bits (136,644,839 such products for $T=10^7$, the
first at $t=60989$). The comparison is now `d > n/d`. The corrected program was re-run for
$T=10^7$ and its output is identical to that of the earlier version, line for line, so the
table above is unchanged. The test of $P(n)$ itself never used that comparison.
