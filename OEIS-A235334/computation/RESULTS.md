# Exhaustive check for t ≤ 10^7

`a235334_check.c` factors $A=2t^2-1$ and $B=2t^2+1$ for every $1\le t\le T$ by sieving
(roots of $2t^2\equiv\pm1$ modulo each prime up to $\sqrt{2T^2+1}$), and then tests, for
squarefree $n=AB=4t^4-1$, whether $d+n/d$ is a perfect square for every divisor $d$ of $n$.

Build and run (about 25 seconds and 1.5 GB of memory for $T=10^7$):

```
gcc -O3 -march=native -o a235334_check a235334_check.c -lm
./a235334_check 10000000
```

## Output for T = 10^7 (27 December 2026)

| Quantity | Value |
|---|---:|
| $t\le10^7$ with $P(4t^4-1)$ | 54,756 (this includes $t=1$, $n=3$) |
| … of which $2t^2-1$ or $2t^2+1$ is composite | **0** |
| composite cases in which $p+n/p$ is a square for every *prime* $p\mid n$ | 0 |
| $t$ with a composite factor and at least one non-trivial divisor pair whose sum is a square | 362 |
| … with at least two such pairs | 3 |

"Non-trivial" excludes the pairs $(1,n)$ and $(A,B)$, whose sums are always squares.

For $t\le400$ the list of $t$ with $P(4t^4-1)$ was compared with a direct divisor enumeration
and agrees: 1, 3, 6, 21, 24, 36, 42, 45, 87, 102, 132, 153, 186, 204, 228, 237, 273, 297, 300,
321, 375.

## What this does and does not show

- Every term of A235334 with $3<n\le 4\cdot10^{28}-1$ is a product of two twin primes.
  (This uses the known reduction that any $n>3$ with $P(n)$ equals $4t^4-1$ for some $t\ge2$,
  and that such $n$ is squarefree.)
- It is a finite verification. It proves nothing beyond the stated range.
- A single extra divisor pair with a square sum does occur (362 values of $t$), so no argument
  that uses only one non-trivial pair can settle the conjecture.

Lines beginning with `P(n)` list the first 40 values of $t$ that pass; lines beginning with
`PAIR` list the near misses.
