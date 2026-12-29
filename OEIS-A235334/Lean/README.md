# Direct formalization of OEIS A235334 (v0.3.0)

The standalone proof follows the elementary manuscript [v0.2.0](https://doi.org/10.5281/zenodo.25694259). It reconstructs the known normalization and squarefreeness argument credited in that paper; it proves both local branches and excludes three, four, five and six or more distinct prime factors directly. It does not import or assume R2, H1, H2 or H3. It uses the algebraic determinant bound of Appendix A, without integration. The theorem concerns classification, not infinitude of twin primes.

## Files and reproducibility

- [A235334Direct/A235334Direct.lean](A235334Direct/A235334Direct.lean): standalone proof over Mathlib, SHA-256 `f110e6492ed57b8cd95afcc75744ed3c15c6dfcece93745a6f89a4a6495ea7b2`.
- [proofs/oeis-a235334.lean](proofs/oeis-a235334.lean): exact publicly submitted file for [PR #402570](https://github.com/lefttosolve2/open-math-agents/pull/402570), SHA-256 `59840f0be2c99c81fa2a75b7be1ad6c64aba8f322a69e717516fbb220744f8e0`. Its header imports only the upstream original problem statement (which supplies Mathlib), and its end bridges the proved result to that statement. To check it using the official checker, use the pinned Left to Solve environment rather than the standalone project.
- [A235334Direct/README-KO.md](A235334Direct/README-KO.md): original local verification instructions and detailed manuscript-to-Lean correspondence. Its historical description as a private bundle reflects its earlier date.
- A235334Direct/evidence/: original local compile, kernel replay, dependency and axiom audit logs.
- [evidence/official-check.json](evidence/official-check.json): public, separately executed checker acceptance, timestamp, and identity.
- evidence/local-lts/: original unpublished local checker evidence retained as historical evidence; the original "private" status descriptors refer to that run.

Standalone recheck (Lean 4.33.1, Mathlib commit 0df444a360eaa60ab8c11dca51a86af692955474):
```powershell
cd A235334Direct
lake update
lake exe cache get
python check.py
```

The direct project passed local compilation, kernel replay, target checks and dependency checks. The submitted revision passed the [official automated checker](https://github.com/lefttosolve2/open-math-agents/actions/runs/52482044607/job/162358807207) on 29 December 2026 at 08:32:17 UTC (17:32:17 KST); the checker reported acceptance of the kernel and only the permitted standard axioms. The public automated check is distinct from human review, novelty assessment and the repository's merge decision.

## Main statements

- `A235334.manuscript`: the exact quadratic twin-prime product conclusion for every n > 3 satisfying the factor-pair condition.
- `A235334.conjecture`: the original conjecture in the site's statement.
- `A235334.classification`: the equivalence for every positive n, including n = 3.
- `A235334.Six.appendixA`: the normalized real 4 by 4 determinant bound in standard Matrix.det notation.

No claim is made that this establishes infinitely many twin primes, that every intermediate printed line is independently formalized verbatim, or that this is the world's first proof. The proof is AI-assisted, not peer reviewed. See [LICENSE](LICENSE), [NOTICE](NOTICE), and [licensing scope](../LICENSE.md).
