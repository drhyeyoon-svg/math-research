import A235334Direct
open Lean

-- Traverse the types and proof terms of declarations defined in this module.
-- Restrict this diagnostic to the module that contains the result.
run_cmd do
  let env ← getEnv
  let root := `A235334.conjecture
  let some idx := env.getModuleIdxFor? root | throwError "missing target"
  let mut seen : NameSet := {}
  let mut todo := [root]
  for _ in [0:20000] do
    let key::tail := todo | break
    todo := tail
    if seen.contains key then continue
    seen := seen.insert key
    let some ci := env.find? key | throwError "declaration not found {key}"
    for dep in ci.getUsedConstantsAsSet do
      if env.getModuleIdxFor? dep == some idx && !(seen.contains dep) then
        todo := dep :: todo
  unless todo.isEmpty do throwError "dependency walk incomplete"
  let important := [`A235334.normalForm, `A235334.shapeSquarefree, `A235334.localThree,
    `A235334.localAwayThree, `A235334.noThreePrimeFactors,
    `A235334.Four.noFourPrimeFactors, `A235334.Four.vNoFour,
    `A235334.Five.noFivePrimeFactors, `A235334.Five.vNoFive,
    `A235334.Five.noShared, `A235334.Four.signCycle, `A235334.Six.determinantBound,
    `A235334.Six.atMostFive, `A235334.manuscript, `A235334.conjecture]
  for dep in important do
    unless seen.contains dep do throwError "missing proof dependency {dep}"
    logInfo m!"REACHABLE {dep}"
