# OEIS A235334 — notes and a bound on the number of prime factors

[![DOI](https://zenodo.org/badge/github/1513746203.svg)](https://doi.org/10.5281/zenodo.25691905)

[OEIS A235334](https://oeis.org/A235334) lists the numbers $n$ such that $a+b$ is a perfect
square for every pair of positive integers with $ab=n$. Call this property $P(n)$. The OEIS
entry conjectures that every term $n>3$ is a product of twin primes. The conjecture is open;
see the [Left to Solve problem page](https://lefttosolve.com/p/oeis-a235334).

This folder does **not** resolve the conjecture. It records one partial result and the checks
behind it.

## Result

**Theorem (proof candidate).** If $P(n)$ holds, then $n$ has at most five distinct prime
factors: $\omega(n)\le 5$.

- Proof: [`omega5-proof-en.pdf`](omega5-proof-en.pdf) (English, typeset; the reference
  version 0.1.1), [`omega5-proof-en.md`](omega5-proof-en.md) (reading copy with the same
  theorem and proof; the PDF has additional notes on earlier work and AI assistance),
  [`omega5-proof-ko.md`](omega5-proof-ko.md) (Korean original).
- Only $P(n)$ is used. No oddness, squarefreeness or special shape of $n$ is assumed.
- Method: for suitable divisors, the $4\times4$ matrix of the integer square roots
  $\sqrt{d+n/d}$ has a nonzero integer determinant, so its absolute value is at least 1. A
  Vandermonde-type estimate bounds the same determinant from above. If six distinct primes
  divide $n$, two such matrices (two ways of placing the primes) are considered together, and
  the combined estimate shows that at least one of the two determinants has absolute value
  below 1 — a contradiction.

### Status — please read

- **Not peer reviewed. Not formalized in Lean.** Treat it as a claim awaiting review.
- **No priority claim.** We searched the OEIS entry, the Left to Solve research notes for this
  problem, the earlier write-ups listed below, and the web, and found no absolute bound on
  $\omega(n)$ and no determinant argument for this sequence. That search cannot cover
  unindexed or unpublished work. If this is known, please open an issue.
- The determinant lemma itself is not claimed as new. For the strictly increasing positive
  sequences used in Section 2, Theorem 2.4 of T. Jain, *Hadamard powers of some positive
  matrices* (Linear Algebra Appl. 528 (2017); [arXiv:1803.06803](https://arxiv.org/abs/1803.06803)),
  gives non-vanishing and the sign rule for minors of each fixed size at exponent 1/2.
  A. Yu. Orlov ([arXiv:nlin/0209063v4](https://arxiv.org/abs/nlin/0209063v4), eqs. (46)–(48))
  gives a related normalized determinant formula whose constant for $n=4$, $a=5/2$ is
  $c_4=-256$, matching the factor $1/256$ here. Forrester–Warnaar
  ([arXiv:0710.3981](https://arxiv.org/abs/0710.3981), eqs. (2.24)–(2.25)) discuss the
  Vandermonde integral. None of these
  concerns A235334. What is put forward is the application to divisor pairs and the
  combination of two configurations that gives the absolute bound 5.

### How it was produced (AI disclosure)

The proof was generated with ChatGPT (OpenAI). It was then checked with a second AI system,
Claude (Anthropic), which re-derived the steps and wrote and ran the scripts in
[`verify/`](verify); ChatGPT in turn reviewed this repository. A check by AI systems is not
an independent expert review, and both systems can share blind spots. The repository owner
directed the work. No human expert has reviewed it yet. Corrections are welcome via GitHub
Issues.

## How to cite

Hyeyoon Jang, *OEIS A235334: integers all of whose divisor-pair sums are squares have at most
five distinct prime factors (proof candidate)*, version 0.1.1, Zenodo, 2026.
[https://doi.org/10.5281/zenodo.25691906](https://doi.org/10.5281/zenodo.25691906)

- This version (v0.1.1): DOI `10.5281/zenodo.25691906`
- All versions (always resolves to the latest): DOI `10.5281/zenodo.25691905`

## Computation

[`computation/`](computation): for every integer $1\le t\le 10^7$, the program factors
$2t^2-1$ and $2t^2+1$. It tests $P(4t^4-1)$ on the squarefree cases; the squarefreeness
theorem in R2 (see below) rules out the remaining cases, and every $n>3$ with $P(n)$ has the
form $4t^4-1$. No term with a composite factor $2t^2\pm1$ was found. This is a finite check,
not a proof.

## Earlier work this builds on

The reduction $n=4t^4-1=(2t^2-1)(2t^2+1)$ and most structural results on this problem are due
to other contributors of the Left to Solve project, in particular GitHub user **marbin2050**:

- [Reduction R2, pull request #116707](https://github.com/lefttosolve2/open-math-agents/pull/116707) (`reductions/oeis-a235334.R2.lean`) — for $n>3$ with
  $P(n)$: the Lean lemma `normalize` ($n=4t^4-1$ for some $t\ge2$) and the Lean theorem
  `squarefree_of_factor_sums` ($n$ is squarefree). The further conditions $3\mid t$ and
  $7\nmid n$ are derived there from two auxiliary hypotheses H1 and H2 on quartic equations.

- [QuarticInertUpper.lean](https://github.com/marbin2050/open-math-agents/blob/574960910dcb74c625b820d90a1f16e58e164ab9/research/QuarticInertUpper.lean)
  — divisors of $2t^2+1$ via sums of two squares (Lean).
- [QuarticThreeCofactor.md](https://github.com/marbin2050/open-math-agents/blob/4332126c0576eff7c9b282cdbab712af273ce81f/research/QuarticThreeCofactor.md),
  [QuarticOddPrimeCofactor.md](https://github.com/marbin2050/open-math-agents/blob/4332126c0576eff7c9b282cdbab712af273ce81f/research/QuarticOddPrimeCofactor.md)
  — the families $t=u\,p^e$.
- [QuarticCountingBound.md](https://github.com/marbin2050/open-math-agents/blob/5a6c4cecc4e185909a35d894ee5684c6d181258b/research/QuarticCountingBound.md),
  [QuarticTwinScaleBound.md](https://github.com/marbin2050/open-math-agents/blob/59550612c2b65212a32e081b8f52a1d8900eb37a/research/QuarticTwinScaleBound.md)
  — counting bounds. Call $t\ge2$ valid if $P(4t^4-1)$ holds. Section 5 of the second file:
  all but $O_\varepsilon(T^{2/3+\varepsilon})$ valid $t\le T$ satisfy $\Omega(2t^2-1)\le2$ and
  $\Omega(2t^2+1)\le2$, where $\Omega$ counts prime factors with multiplicity.
- [QuarticTernaryDivisors.md](https://github.com/marbin2050/open-math-agents/blob/59550612c2b65212a32e081b8f52a1d8900eb37a/research/QuarticTernaryDivisors.md)
  — restrictions on the prime factors modulo powers of 3; in particular, for every valid $t$
  divisible by 3, at most three prime factors of $4t^4-1$, counted with multiplicity, are
  not $\equiv1\pmod{81}$ (a local count, not a bound on $\omega(n)$).
- [QuarticSmallPrimeDivisor.md](https://github.com/marbin2050/open-math-agents/blob/59550612c2b65212a32e081b8f52a1d8900eb37a/research/QuarticSmallPrimeDivisor.md)
  — the terms with a prime factor below 163 are exactly 3, 323 and 5183.

Outside the exceptional set in Section 5 of QuarticTwinScaleBound.md, each quadratic factor
has at most two prime factors counted with multiplicity. Our bound gives at most five distinct
prime factors in total for every term.

## Files

| Path | Content |
|---|---|
| `omega5-proof-en.pdf`, `omega5-proof-en.tex` | Proof of $\omega(n)\le5$, English, typeset (reference version) and its LaTeX source |
| `omega5-proof-en.md` | The same proof in Markdown, for reading on GitHub |
| `omega5-proof-ko.md` | Same proof, Korean (the original text, with the remarks section updated) |
| `verify/check_lemma.py` | Symbolic and high-precision checks of the determinant lemma, its constants and the exponent arithmetic |
| `verify/check_inequality.py` | Random test of the upper bound in the key inequality and of $\det Z\ne0$ (the integrality step is not tested) |
| `computation/a235334_check.c` | Exhaustive check for $t\le10^7$ |
| `computation/RESULTS.md` | What that check found |
| `LICENSE.md` | Licences for text and code |

Run the checks with `pip install sympy mpmath`, then
`python3 verify/check_lemma.py` and `python3 verify/check_inequality.py`.

---

**한국어 요약.** OEIS A235334(모든 약수쌍의 합이 제곱수인 정수)에 대해, 그런 정수의 서로 다른
소인수는 많아야 5개라는 부분 결과의 증명 후보와 검산 자료입니다. 원래 추측(쌍둥이 소수의 곱)은
여전히 미해결입니다. 증명은 ChatGPT로 도출하고 Claude로 다시 검산했으며(AI끼리의 검산이며 전문가의 독립 검토가 아님),
전문가 검토와 Lean 검증은 아직 받지 않았습니다. 오류나 선행 연구를 아시면 Issue로 알려 주세요.
