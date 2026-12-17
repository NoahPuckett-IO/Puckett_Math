# Euler zigzag preperiods: dropped

*Noah Puckett · December 2026 · on arXiv:2608.27058*

**In one sentence.** A p-adic approach to s(p^r) ≥ r − 2 was started and set aside.

Conjecture: s(p^r) ≥ r − 2.

- Derived sec z + tan z = −i + 2/(e^{iz} − i), the Amice transform of the root-of-unity measure μ_{−i} on ℤ_p; its
  restriction to pℤ_p is self-similar.
- Exact criterion: s(p^r) = 1 + max{n ≤ r − 1 : n + v_p(E_n) ≤ r − 1} (preperiod.py, validated against direct
  boustrophedon computation in direct.py).
- **The paper already has this criterion** (its Lemma 6.2 / Table 1), so it is not new.
- The conjecture is equivalent to: no p, m with p³ | E_m, p² | E_{m+1}, p | E_{m+2}. For each p this is periodic in m,
  so it is decidable prime by prime. The heuristic count of counterexamples beyond the paper's search is about 0.001.
- Why dropped: what remains is Wieferich-type (surely true, not provable in general).
