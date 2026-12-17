# Next steps for Erdős #635 with t = 2 (OEIS A403639)

*Noah Puckett · December 2026 · plan of attack*

**In one sentence.** What is proved, what is still open, and the most promising routes toward a full hand proof of the exact formula.

**Goal.** Give a complete proof, written by hand and checkable by a human, of the exact formula below for every n. Computation is welcome for finding a construction or a rule, but the final argument must be a proof, not a search. A partial result is also useful if it is stated precisely, for example a proof for all n in some residue class.

## 1. The problem

Let a(n) be the largest size of S ⊆ {1, …, n} such that no x < y in S have y − x ≥ 2 and (y − x) | y. This is Erdős problem #635 with t = 2 (erdosproblems.com/635).

Seiichi Manyama created A403639 on 14 Dec 2026. The conjecture there, checked for n ≤ 10000, is

  **a(n) = ⌈n/2⌉ + ⌈⌊log₂ n⌋ / 2⌉.**

**Why it matters.** On the erdosproblems forum (Jan 2026), Tao remarked that an answer accurate to O(log N/N) is "well beyond" the Elliott-style analytic methods. The merged lefttosolve PR for erdos-635 proves only a(n) = (1/2 + o(1))n. An exact combinatorial proof would settle the t = 2 case completely.

## 2. What is already proved (short proofs, all checked)

Throughout, let G_n be the graph on [n] with z ~ w iff gcd(z, w) = |z − w| ≥ 2. For x < y we have (y − x) | y ⟺ (y − x) | x ⟺ gcd(x, y) = y − x. So a(n) = α(G_n).

**(P1) Odds are independent.** The difference of two odds is even and cannot divide an odd number. The number 1 is isolated: y − 1 | y forces y = 2, but then the difference is 1.

**(P2) Powers of 2.** For a < b, 2^a ~ 2^b iff b = a + 1. A power of 2 is never adjacent to an odd number, since the difference d would be odd and would have to divide 2^b, forcing d = 1. Let P = {2, 4, …, 2^L}, with L = ⌊log₂ n⌋. Then G[P] is a path on L vertices, so α(G[P]) = ⌈L/2⌉.

**(P3) Lower bound.** All odds together with 2, 8, 32, … (every other power of 2) form an independent set. Its size is ⌈n/2⌉ + ⌈L/2⌉.

**(P4) Even–odd adjacency.** Write x = 2^a m with m odd and m > 1. Then x ~ o, for odd o, iff o = x ± d for some divisor d ≥ 3 of m.

- **Lower line neighbour.** L(x) = (2^a − 1)m = x − m is always a neighbour.
- **Upper line neighbour.** U(x) = (2^a + 1)m is a neighbour if it is ≤ n.

**(P5) Even–even adjacency.** For evens x < y, x ~ y iff (y − x) | y.

**(P6) Symmetric triangles.** If d is odd, d ≥ 3, and o = dk with k odd and k ≥ 3, then T(o, d) = {d(k−1), dk, d(k+1)} is a triangle.

- The case k = 3 gives {2d, 3d, 4d}.
- More generally, for any c ≥ 2 the multiples of c induce a copy of the "t = 1" graph on [n/c], in which |z − w| divides z (difference 1 allowed). In particular consecutive multiples of c are adjacent, and so are 2jc, (2j+1)c, (2j+2)c.

**(P7) Reduction.** The upper bound a(n) ≤ ⌈n/2⌉ + ⌈L/2⌉ follows from:

> **Claim A.** Every independent set of G_n that contains no power of 2 (≥ 2) has at most ⌈n/2⌉ elements.

To see this, split S into S ∩ P, which has at most ⌈L/2⌉ elements by (P2), and S \ P, which is covered by Claim A.

**(P8) Hall form.** Claim A is equivalent to the following Hall condition. For every independent set E of non-power-of-2 evens, |N_odd(E)| ≥ |E|.

To see this, an independent S with no power of 2 is E ∪ O′, where O′ is a set of odds avoiding N(E). Then |S| ≤ |E| + #odds − |N(E)|.

**(P9) Two sufficient conditions.**

- **(B′) Private neighbour.** Every nonempty independent set F of non-power-of-2 evens contains an element with an odd neighbour that is adjacent to no other element of F. This implies Hall's condition by induction on |F|.
- **(Cover) Clique cover.** It suffices to assign each non-power-of-2 even x ≤ n to an odd φ(x) ≤ n adjacent to it so that every fibre φ⁻¹(o) ∪ {o} is a clique. Then the ⌈n/2⌉ cliques {o} ∪ φ⁻¹(o) cover the vertex set minus P, and an independent set meets each clique at most once.
  - Because odds are pairwise non-adjacent, a cover with exactly ⌈n/2⌉ cliques must have exactly one odd per clique.
  - If every clique has at most 3 elements, counting gives: #singleton cliques ≤ #3-cliques + L + 1.
  - Primes p > n/2 are isolated (a prime's only possible neighbour is 2p). So about n/(2 log n) fibres must contain two or more evens.

## 3. Computational evidence (sanity checks only)

**Main formula and Claim A.**

- CP-SAT confirms α(G_n) equals the formula for all n ≤ 80.
- With P and 1 removed, α = ⌈n/2⌉ − 1, which is consistent with Claim A. (scripts/ep635_sat.py)

**Private-neighbour lemma (B′).**

- CP-SAT finds no counterexample to B′ for n = 60, 100, 200, 300, 500. (ep635_private.py)

**Pair cover.**

- A cover in which each fibre has one or two evens (two adjacent evens with a common odd neighbour) exists for every even n from 6 to 160 and for n = 200 and 300. (ep635_cover.py)
- At n = 20 it needs the pair {18, 20} → 15, which is not a symmetric triangle.

**Symmetric-triangle-only cover.**

- Here each odd o picks at most one d and covers {o − d, o + d}, or a single neighbour.
- This is infeasible at n = 20 and feasible at n = 40, 60, 100, 200, 300, 500. (ep635_tri.py)
- Triangles needed: n = 20 → 1, 40 → 0, 60 → 3, 100 → 5, 150 → 8, 200 → 15, 300 → 20.

**Fractional Hall certificate.**

- This means weights w(x, o) ≥ 0 with Σ_o w(x, o) = 1, such that each odd o receives load at most 1 from every independent subset of its neighbourhood.
- An LP (highspy) finds such weights for n = 30, 60, 100, 150, 200, 300. (ep635_frac.py)

**Structure of tight Hall sets.**

- Tight sets are unions of pendant evens: 2p with 3p > n, and 4p with 5p > n. (ep635_tight.py)

## 4. Approaches that FAIL (do not repeat)

**L/U-only Hall.**

- If each even may use only L(x) and U(x), Hall fails.
- Minimum surplus −1 at n = 60, with E = {14, 24, 42, 50, 54, 58}.
- Also −1 at n = 100 and −2 at n = 300. (ep635_LUhall.py)

**Lower-then-upper injection.** The rule "smallest a in each L-class goes to L, the rest go to U" is not injective:

- n = 60: 24 → 27 via U and 54 → 27 via L;
- also (40, 90 → 45) and (56, 126 → 63). (ep635_rule.py)

**½–½ weights on L and U.** These overload 21, 25, 27 and 45. (ep635_pattern.py)

**Uniform discharging.** The rule w(x, o) = 1/α(G[N(o)]) gives total < 1 at x = 12, 24, 28, 40, 48, … (ep635_alpha.py)

**Selection keys for B′.** No single key always picks an element with a private neighbour.

- At n = 120 the keys x, odd part, −odd part, lower, upper, ±v₂ and −x all fail. Example counterexamples: key x fails on F = {30, 34, 48}; key "odd part" fails on F = {30, 44, 50, 80}.
- Also failing: the largest or smallest neighbour, with either tie-break, and "reach − x" (n = 100). (ep635_rulekey.py, ep635_rulekey4.py)

**Extremal odd is private.**

- The largest odd in N(F) need not be private (n = 60, odd 51, F = {34, 48}).
- Neither need the smallest (odd 21, F = {24, 42}). (ep635_extremal.py)

**Surplus ≥ 1 for non-pendant sets.** This is FALSE.

- n = 150, F = {96, 124, 136} has surplus 0.
- n = 255 or 256, F = {224, 248}. (ep635_S1.py)

**Divisor rules for the triangle cover.** "Largest proper divisor" and "smallest prime" both need about 18–20 exceptions at n = 200. (ep635_tri2.py)

**Bounded ratio sets.** Using only adjacencies of ratio (k+1)/k for k ≤ 5 does not force the bound; α stays larger. (ep635_sub.py)

## 5. Suggested lines of attack

1. **Explicit pair cover (most promising).**
   - Design φ by cases on x = 2^a m.
   - Use the L-line by default, and move collisions onto triangles T(o, d), or onto pairs {y, y′} of adjacent evens with a common odd neighbour.
   - The counting in (P9) says exactly how many 2-fibres are needed: one for each prime in (n/2, n], plus the other "dead" odds.
   - ep635_lineassign.py shows that at n = 100 an integral clique-fibred assignment needs only the L/U line neighbours, plus the single exception 90 → 75.
2. **Structured LP dual.** Find a closed-form fractional certificate. Weights depending only on (a, m, o) along the odd-part line, with corrections at the pendant evens, may work.
3. **Induction n → n + 2 by exchange.** Adding n + 1 (odd) and n + 2 can only hurt when n + 2 is in a maximum independent set together with n + 1. Use the scaling structure (P6) to swap.
4. **Scaling decomposition.** Split numbers by their largest odd divisor m (chains m, 2m, 4m, …). Consider the bipartite "chain graph", where chain m meets chain 3m via {2c, 3c, 4c}, chain m meets chain m(2^a ± 1), and so on. Then do the accounting chain by chain.

## 6. Files

All of these are in scripts/ next to this brief.

- **Python 3** with ortools (CP-SAT) and highspy + numpy for the LP scripts.
- Run as python ep635_X.py n1 n2 …. ep635_sat.py takes a range: lo hi.
- Keep runs at normal priority and at most 8 workers. The scripts set num_workers = 8.

## 7. Prior work to check before claiming novelty

- erdosproblems.com/635 and its forum thread (Tao's remark, Jan 2026).
- lefttosolve2/open-math-agents: the erdos-635 PR (merged; asymptotic only).
- OEIS A403639 (Manyama, 14 Dec 2026).
