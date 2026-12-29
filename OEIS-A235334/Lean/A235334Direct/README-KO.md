# OEIS A235334 원고 v0.2.0의 직접 증명

이 묶음은 비공개 검증용이다. 주 증명은 `A235334Direct.lean` 한 파일이다. 별도의 H1·H2 정리, R2 환원 정리, 외부 H3 정리나 사이트 파일을 불러오지 않는다. 앞서 직접 작성한 소인수 개수별 보조정리와 행렬식 증명을 재사용하고, 원고의 두 갈래를 모두 연결했다.

## 증명한 명제

양의 정수 n에 대해 P(n)을 “모든 양의 정수 a, b에 대해 ab = n이면 a+b가 완전제곱수이다”로 둔다.

- `A235334.manuscript`는 n > 3과 P(n)에서 어떤 자연수 t ≥ 2가 존재하여 n = (2t²−1)(2t²+1)이고 두 인수가 모두 소수임을 보인다.
- `A235334.conjecture`는 같은 가정에서 n = p(p+2), p와 p+2가 모두 소수이고 n+1이 완전제곱수임을 보인다.
- `A235334.classification`은 양의 정수 전체에 대해 P(n)과 “n = 3 또는 위의 t에 의한 소수쌍 조건”이 동치임을 보인다. 쌍의 무한성은 다루지 않는다.

## 원고를 따라 읽기

[영문 원고 v0.2.0](https://github.com/drhyeyoon-svg/math-research/blob/v0.2.0/OEIS-A235334/A235334-elementary-review-en.tex)과 [Zenodo 기록](https://doi.org/10.5281/zenodo.25694259)을 기준으로 한다. 아래 표에서는 이름 맨 앞의 `A235334.`를 생략했다.

| 원고 | Lean에서 찾을 이름 | 역할 |
|---|---|---|
| 1절 | `normalForm`, `shapeSquarefree` | 두 인수쌍을 사용해 정규형을 얻고, 소수의 제곱이 나누는 경우를 직접 배제한다. |
| 1절 | `localThree`, `localAwayThree` | 3이 n을 나누면 다른 소인수는 19 이상이고 3으로 나눈 나머지는 1이다. 3이 n을 나누지 않을 때에만 3이 t를 나눈다는 사실을 쓴다. |
| 2절 | `Four.vAgainstBlock`, `Four.vExcludeTriple`, `Five.vOneAgainstFour` | 한쪽이 소수일 때 3+1과 4+1 분할을 배제한다. |
| 3–5절 | `Four.fourNorm`, `Five.mergeFive`, `Five.noShared` | 네 묶음 항등식, 부호와 나눗셈, 같은 소수를 공유하는 두 퇴화의 모순을 보인다. |
| 6–8절 | `Five.vForceThree`, `Five.vNoFive`, `Five.forceDeg`, `Five.largeLast`, `Five.noFivePrimeFactors` | 소인수 5개를 배제한다. |
| 9–11절 | `noThreePrimeFactors`, `Four.vNoFour`, `Four.signCycle`, `Four.fourIntegral`, `Four.noFourPrimeFactors` | 소인수 3개와 4개를 배제한다. |
| 부록 A | `Six.determinantBound`, `Six.atMostFive` | 4×4 행렬식의 부호와 상한 1/128을 증명하고 소인수 개수의 상한 5를 얻는다. |
| 부록 A의 표기 확인 | `Six.det4_eq_det`, `Six.appendixA` | 행렬식 전개식과 Mathlib의 Matrix.det이 일치함을 보이고 (A1)을 표준 행렬 표기로도 증명한다. |
| 결론 | `excludeFourFive`, `twoFactorsPrime`, `manuscript`, `conjecture`, `classification` | 남은 두 인수의 소수성, 원래 추측, 역방향과 작은 수를 처리한다. |

원고의 논증을 Lean의 의존 순서에 맞추어 재배열했다. 일부 중간 수치 부등식은 분모를 없애거나 해당 배치에 한정해 보였다. 예를 들어 6절에서 최소 소수가 3이면 세 소수 쪽의 서로 다른 두 소수를 각각 3과 짝지어 퇴화를 강제한다. 원고가 고른 두 번째 최소 소수가 항상 이 두 짝에 포함될 필요는 없다. 6.1절에서는 더 직접적인 상계로 K ≥ 2를 한꺼번에 배제한다. 부록 A는 적분을 사용하지 않는다.

## 재검증

Lean 4.33.1과 Mathlib 커밋 `0df444a360eaa60ab8c11dca51a86af692955474`를 사용한다. 30개 Mathlib 모듈과 그 전이적 의존성을 불러온다. 원고 파일이나 사이트의 증명 파일은 실행에 필요하지 않다.

Lean, Git, Python 3.9 이상이 설치된 환경에서 이 폴더를 열고 실행한다.

```powershell
lake update
lake exe cache get
python check.py
```

컴파일과 검사를 새로 실행하면 `local-check` 폴더에 기록이 생긴다. 이미 저장한 증거와 무결성만 확인하려면 `python check.py --records`를 실행한다. 이 옵션은 Lean을 실행하지 않는다.

- 주 파일은 암묵적 변수 생성을 끄고 모든 경고를 오류로 처리하여 컴파일했다. `leanchecker`로 해당 모듈을 커널에서 재검사했다.
- `Target.lean`은 [사이트 원문제](https://github.com/lefttosolve2/open-math-agents/blob/76b58ca7ded7f611cdff1213ba2e64c1594538fe/statements/oeis-a235334.lean)의 명제와 필요충분조건을 각각 타입으로 지정하고 해당 정리를 대입한다. 원문제 파일의 미완성 증명은 가져오지 않는다.
- `AuditModules.lean`은 이름이 있는 정리 277개 모두에 대해 공리 의존성을 출력한다. 허용 목록은 propext, Classical.choice, Quot.sound 세 개다.
- `Dependency.lean`은 주 정리의 컴파일된 증명 항에서 같은 파일 안의 의존 관계를 추적해 두 분기와 행렬식 부등식 등이 실제로 사용되는지 확인한다.
- `evidence`에는 위 실행 결과와 명제 원문, 입력 파일 식별자, 도구 버전 기록이 들어 있다. 이 결과의 범위는 로컬 Lean 형식 검증이다. 사이트 판정과 동료 심사는 별개다.
