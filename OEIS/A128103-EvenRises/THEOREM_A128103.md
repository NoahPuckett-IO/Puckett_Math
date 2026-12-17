# OEIS A128103: Bala's double-sum formula

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** Filtering the Eulerian generating function by the parity of rises gives Bala's double sum.

**Status:** proved by hand, 14 December 2026. checks5.py is only a sanity check (brute force over S_n, n ≤ 8).

## Statement

a(n) = #{π ∈ S_n : π has an even number of rises}. Here a rise is an index i with π(i) < π(i+1).

**Conjecture (P. Bala, Jan 22 2020).** For n ≥ 0,

  a(n) = Σ_{k=0}^{n} Σ_{j=0}^{k} (−1)^{n+j} · C(n, k−j) · jⁿ.

## Proof

The case n = 0 is 1 = 1, using 0⁰ = 1. Fix n ≥ 1 and let A_n(u) = Σ_{π∈S_n} u^{des(π)} be the Eulerian polynomial. Its classical generating function is

  Σ_{j≥0} jⁿ u^j = u·A_n(u)/(1−u)^{n+1}.

**Inner sum.** Let c_k = Σ_{j=0}^{k} (−1)^j C(n, k−j) jⁿ. Then c_k is the t^k coefficient of a product:

  Σ_{k≥0} c_k t^k = (1+t)ⁿ · Σ_{j≥0} jⁿ(−t)^j = (1+t)ⁿ · (−t)A_n(−t)/(1+t)^{n+1} = −t·A_n(−t)/(1+t).

**Outer sum.** Partial sums correspond to multiplying by 1/(1−t), so

  Σ_{k=0}^{n} c_k = [tⁿ] −t·A_n(−t)/((1−t)(1+t)) = −[tⁿ] t·A_n(−t)·Σ_{i≥0} t^{2i} = −Σ_{d ≡ n−1 (mod 2)} (−1)^d·A(n, d).

Here A(n, d) is the number of permutations with d descents. Every surviving d has (−1)^d = (−1)^{n−1}. Hence

  Σ_{k=0}^{n} c_k = (−1)ⁿ · #{π ∈ S_n : des(π) ≡ n−1 (mod 2)}.

**Conclusion.** A permutation in S_n has n−1−des(π) rises, so des(π) ≡ n−1 (mod 2) means it has an even number of rises. Multiplying by (−1)ⁿ gives the conjectured formula: a(n) = (−1)ⁿ·Σ_k c_k. ∎
