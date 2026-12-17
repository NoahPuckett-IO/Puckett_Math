# OEIS A257007 and A257008: Oudra's divisor-sum formulas are true

*Noah Puckett · 14 December 2026 · conjectures by R. Oudra*

**In one sentence.** For every nonsquare discriminant D, the number of Zagier-reduced forms is half the sum of τ((D − B²)/4) over B² < D with B ≡ D mod 2.

- **Problem.** R. Oudra (Dec 2026) conjectured:
  - A257008(n) = Σ_{k=0..n} τ(k(n−k)+1)/2;
  - A257007(n) = Σ_{k=1..n−1} τ(k(n−k)−1)/2.
  These count the Zagier-reduced forms of discriminant n² ± 4.
- **Result.** [THEOREM_A257007_A257008.md](THEOREM_A257007_A257008.md) proves the general count: for every nonsquare D, #reduced(D) = ½ Σ_{B²<D, B≡D (2)} τ((D−B²)/4).
  - The map f ↦ f(x−y, y) is a bijection onto the forms with A > 0 > C and A+B+C > 0.
  - The involution [A,B,C] ↦ [−C,−B,−A] supplies the factor ½.
  - Specializing to D = n² ± 4 gives both of Oudra's formulas.
- **Prior work.** The general count also follows from Lemma 4 of Technau (arXiv:2304.08143, 2023), as B. Smith pointed out. Ours is a shorter proof by a single involution.
- **Check.** zagier.py checks the general count for all nonsquare D < 400, and both formulas against 60 OEIS terms each.
