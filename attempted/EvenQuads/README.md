# Maximum number of EvenQuads quads: dropped

*Noah Puckett · December 2026 · on Khovanova's conjecture, arXiv:2310.09695*

**In one sentence.** A coordinate-split induction with size-only bounds is too weak to prove that initial segments maximize the number of quads.

Conjecture (Khovanova): the maximum number of zero-XOR 4-sets among ℓ points of F₂ⁿ is attained by [0, ℓ − 1].
This is equivalent to exact maximization of additive energy at every size.

- Coordinate-split induction: Q(A) ≤ Q(A₀) + Q(A₁) + Σ_x p₀(x)p₁(x), where pairs with a fixed XOR form a matching.
- Size-only cross bounds (½ℓ₀C(ℓ₁, 2), or the minimum with floors) are too weak: the recursion exceeds the
  initial-segment count from ℓ = 5 and ℓ = 10 on (quads.py, quads2.py). Profile-aware bounds would be needed.
- The literature search found no exact result for non-powers of 2.
- Why dropped: a real research problem with no quick route.
