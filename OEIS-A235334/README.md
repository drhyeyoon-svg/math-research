# OEIS A235334 — notes and a bound on the number of prime factors

[OEIS A235334](https://oeis.org/A235334) lists the numbers $n$ such that $a+b$ is a perfect
square for every pair of positive integers with $ab=n$. Call this property $P(n)$. The OEIS
entry conjectures that every term $n>3$ is a product of twin primes. The conjecture is open;
see the [Left to Solve problem page](https://lefttosolve.com/p/oeis-a235334).

This folder does **not** resolve the conjecture. It records one partial result and the checks
behind it.

## Result

**Theorem (proof candidate).** If $P(n)$ holds, then $n$ has at most five distinct prime
factors: $\omega(n)\le 5$.

- Proof: [`omega5-proof-en.md`](omega5-proof-en.md) (English),
  [`omega5-proof-ko.md`](omega5-proof-ko.md) (Korean original).
- Only $P(n)$ is used. No oddness, squarefreeness or special shape of $n$ is assumed.
- Method: a $4\times4$ matrix of the integer square roots $\sqrt{d+n/d}$ has a nonzero integer
  determinant, while a Vandermonde-type estimate makes that determinant smaller than 1 in
  absolute value as soon as six distinct primes divide $n$.

### Status — please read

- **Not peer reviewed. Not formalized in Lean.** Treat it as a claim awaiting review.
- **No priority claim.** We searched the OEIS entry, the Left to Solve research notes for this
  problem, the earlier write-ups listed below, and the web, and found no absolute bound on
  $\omega(n)$ and no determinant argument for this sequence. That search cannot cover
  unindexed or unpublished work. If this is known, please open an issue.
- The determinant method itself is classical; only its application here is put forward.

### How it was produced (AI disclosure)

The proof was generated with ChatGPT (OpenAI). It was then checked independently with Claude
(Anthropic): every step was re-derived, and the scripts in [`verify/`](verify) were written and
run for that check. The repository owner directed the work. No human expert has reviewed it
yet. Corrections are welcome via GitHub Issues.

## Computation

[`computation/`](computation) contains an exhaustive check of $P(4t^4-1)$ for all
$t\le 10^7$ (every $n>3$ with $P(n)$ has the form $4t^4-1$; see the earlier work below).
No term with a composite factor $2t^2\pm1$ was found. This is a finite check, not a proof.

## Earlier work this builds on

The reduction $n=4t^4-1=(2t^2-1)(2t^2+1)$ and most structural results on this problem are due
to other contributors of the Left to Solve project, in particular GitHub user **marbin2050**:

- [QuarticInertUpper.lean](https://github.com/marbin2050/open-math-agents/blob/574960910dcb74c625b820d90a1f16e58e164ab9/research/QuarticInertUpper.lean)
  — divisors of $2t^2+1$ via sums of two squares (Lean).
- [QuarticThreeCofactor.md](https://github.com/marbin2050/open-math-agents/blob/4332126c0576eff7c9b282cdbab712af273ce81f/research/QuarticThreeCofactor.md),
  [QuarticOddPrimeCofactor.md](https://github.com/marbin2050/open-math-agents/blob/4332126c0576eff7c9b282cdbab712af273ce81f/research/QuarticOddPrimeCofactor.md)
  — the families $t=u\,p^e$.
- [QuarticCountingBound.md](https://github.com/marbin2050/open-math-agents/blob/5a6c4cecc4e185909a35d894ee5684c6d181258b/research/QuarticCountingBound.md),
  [QuarticTwinScaleBound.md](https://github.com/marbin2050/open-math-agents/blob/59550612c2b65212a32e081b8f52a1d8900eb37a/research/QuarticTwinScaleBound.md)
  — counting bounds, and "at most two prime factors in each quadratic factor" outside an
  exceptional set.

The bound here is of a different kind from the last item: it has no exceptional set, but it is
much weaker (five instead of the conjectured two).

## Files

| Path | Content |
|---|---|
| `omega5-proof-en.md` | Proof of $\omega(n)\le5$, English |
| `omega5-proof-ko.md` | Same proof, Korean original |
| `verify/check_lemma.py` | Symbolic and high-precision checks of the determinant lemma and the exponent arithmetic |
| `verify/check_inequality.py` | End-to-end random test of the key inequality |
| `computation/a235334_check.c` | Exhaustive check for $t\le10^7$ |
| `computation/RESULTS.md` | What that check found |
| `LICENSE.md` | Licences for text and code |

Run the checks with `pip install sympy mpmath`, then
`python3 verify/check_lemma.py` and `python3 verify/check_inequality.py`.

---

**한국어 요약.** OEIS A235334(모든 약수쌍의 합이 제곱수인 정수)에 대해, 그런 정수의 서로 다른
소인수는 많아야 5개라는 부분 결과의 증명 후보와 검산 자료입니다. 원래 추측(쌍둥이 소수의 곱)은
여전히 미해결입니다. 증명은 ChatGPT로 도출하고 Claude로 독립 검증했으며, 전문가 검토와 Lean
검증은 아직 받지 않았습니다. 오류나 선행 연구를 아시면 Issue로 알려 주세요.
