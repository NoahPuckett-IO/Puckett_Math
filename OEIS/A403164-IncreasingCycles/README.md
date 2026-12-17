# OEIS A403164: the conjectured generating function is correct

*Noah Puckett · 13 December 2026 · a conjecture by A. S. Al Adawi*

**In one sentence.** The 123-avoiding permutations with all cycles increasing have the conjectured algebraic generating function.

- **Problem.** A. S. Al Adawi (Dec 2026) conjectured the generating function
  ((1+3x−2x²−7x³)/√(1−4x²) − (1+x+2x²−3x³)) / (2x(1−x)²).
- **Result.** [THEOREM_A403164.md](THEOREM_A403164.md) proves it.
  - **At most two 3-cycles.** Three would give a 123 among the points (c,a). Two must be nested as a < a' < b' < b < c < c'.
  - **Structure.** Using "every entry is an LR-min or an RL-max", the rest of the permutation splits into:
    - free order-reversing blocks (the factor 1/(1−x)²);
    - order-reversing matchings;
    - a single 123-avoiding word with monotonicity side conditions.
  - **Counting.** Ballot-number lemmas (generating function y^p C(y)^{p+1}) count that word.
  - The g.f. is I + S₁ + S₂: the involutions plus closed forms for one and for two 3-cycles. The count with two 3-cycles is Σ (n−2k+1)·C(2k−3, k−3).
- **Checks.** verify1.py and verify2.py compare the structure theorems with brute force for n ≤ 15. symcheck.py checks the final identity in sympy. fast.py is a pruned brute-force counter.
