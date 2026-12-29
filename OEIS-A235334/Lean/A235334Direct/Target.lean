import A235334Direct

-- The type is copied verbatim from the statement of the original problem.
-- Only the type is used. No declaration from the site is imported.
example : ∀ n : ℕ, 3 < n →
    (∀ a b : ℕ, 0 < a → 0 < b → a * b = n → IsSquare (a + b)) →
    (∃ p : ℕ, p.Prime ∧ (p + 2).Prime ∧ n = p * (p + 2)) ∧ IsSquare (n + 1) :=
  A235334.conjecture

example : ∀ n : ℕ, 0 < n →
    ((∀ a b : ℕ, 0 < a → 0 < b → a * b = n → IsSquare (a + b)) ↔
    n = 3 ∨ ∃ t : ℕ, 2 ≤ t ∧ n = (2*t^2-1)*(2*t^2+1) ∧
      (2*t^2-1).Prime ∧ (2*t^2+1).Prime) := A235334.classification

#check A235334.manuscript
#check A235334.conjecture
#check A235334.classification
#check A235334.Six.appendixA
