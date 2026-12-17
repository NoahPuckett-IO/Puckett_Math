# OEIS A336748: half of Komin's conjecture, a(n) ≤ (10^{n−1} − 3n − 3328)/3

*Noah Puckett · 14 December 2026 · partial result, proved by hand*

**In one sentence.** A column-slack count shows that N_n needs at least n repdigits; the matching lower bound is open.

**Status:** partial. The inequality a(n) ≤ N_n is proved by hand for all n ≥ 5 (14 December 2026). The matching lower bound a(n) ≥ N_n, i.e. that every N < N_n is a sum of at most n−1 repdigits, is **open**. repdig.py computes the minimal repdigit count r(N) for N < 4·10⁶ as a sanity check; it confirms a(1..8).

## Statement

A repdigit is d·(10^k − 1)/9 with 1 ≤ d ≤ 9 and k ≥ 1. Let r(N) be the least number of repdigits, repetition allowed, summing to N. Then a(n) is the least N with r(N) ≥ n.

**Conjecture (G. Komin, Dec 14 2026).** a(n) = N_n := (10^{n−1} − 3n − 3328)/3 for n ≥ 5.

## Theorem

r(N_n) ≥ n for every n ≥ 5. Hence a(n) ≤ N_n.

## Column framework

Suppose N = Σ_i d_i·(10^{k_i} − 1)/9. Let c_k = Σ_{i : k_i = k} d_i, for k ≥ 1, and C = Σ_k c_k. Multiplying by 9 gives

  M := 9N + C = Σ_{k≥1} c_k 10^k.

A column with sum c_k needs at least ⌈c_k/9⌉ repdigits of length k. So the number of repdigits used is at least Σ_k ⌈c_k/9⌉ ≥ C/9.

Let m_k be the decimal digits of M. Since c_0 = 0, we have m_0 = 0. Carrying from the bottom, with t_{−1} = 0 and t_k = ⌊(c_k + t_{k−1})/10⌋ ≥ 0, gives

  c_k = m_k + 10t_k − t_{k−1},  t_0 = 0,  hence  C = s(M) + 9·Σ_k t_k ≥ s(M),

where s is the decimal digit sum. Define the **slack** of a column by σ(c) = 9⌈c/9⌉ − c. Then the number of repdigits used is at least (C + Σ_k σ(c_k))/9.

## Proof (n ≥ 6; n = 5 is a(5) = 2219 = N_5, in the data)

Let N = N_n and suppose N is a sum of at most n−1 repdigits. Then C ≤ 9(n−1). We have 9N = 3·10^{n−1} − 9n − 9984. Put D = 9n + 9984 − C, so that M = 3·10^{n−1} − D.

**Step 1: D = 10000.**
- From C ≤ 9(n−1) we get D ≥ 9993.
- Since c_0 = 0, M ≡ 0 (mod 10), hence D ≡ 0 (mod 10), so D ≥ 10000.
- Write 10^{n−1} − D = (10^{n−1} − 1) − (D − 1). This subtraction from a string of 9s has no borrows, so s(M) = 2 + 9(n−1) − s(D−1).
- The condition C ≥ s(M) becomes g(D−1) := (D−1) − s(D−1) ≤ 9990.
- The function g is nondecreasing, g(9999) = 9963 and g(10009) = 9999. So the only admissible D ≡ 0 (mod 10) with D ≥ 10000 is D = 10000.

Then C = 9n − 16. The number M = 3·10^{n−1} − 10⁴ has digits m_{n−1} = 2, m_4 = … = m_{n−2} = 9 and m_0 = m_1 = m_2 = m_3 = 0. Also s(M) = 9n − 43, so Σ_k t_k = 3.

**Step 2: the slack exceeds 7.** At most n−1 repdigits means (9n − 16 + Σσ)/9 ≤ n−1, i.e. Σσ ≤ 7. We show Σσ ≥ 13. Let τ = t_{n−2}, the number of units unborrowed from the top digit 2. Then c_{n−1} = 2 − τ, so τ ∈ {0, 1, 2}.
- **τ = 1.** c_{n−1} = 1, so σ ≥ 8.
- **τ = 0.** c_{n−1} = 2 contributes σ = 7. Some t_k ≥ 1 remains, since Σt = 3. Let j be the least index with t_j ≥ 1. Then c_j = m_j + 10t_j with m_j ∈ {0, 9}, so c_j ∈ {10, 20, 30, 19, 29, 39}, each with σ ≥ 6. Total ≥ 13.
- **τ = 2.** c_{n−1} = 0. Then c_{n−2} = 9 + 20 − t_{n−3}, and one unit of Σt = 3 remains.
  - If t_{n−3} = 1, then c_{n−2} = 28, with σ = 8.
  - Otherwise c_{n−2} = 29 (σ = 7), and the least j with t_j ≥ 1 has j ≤ n−4. Its column c_j = m_j + 10t_j has σ ≥ 6, as before. Total ≥ 13.

So Σσ ≥ 13 > 7, a contradiction. Hence r(N_n) ≥ n. ∎

## What is missing

The other half is that every N < N_n has r(N) ≤ n−1. Computationally, the representation with the least feasible C (or one of the two least) attains ≤ n−1 throughout [a(n−1), a(n)) for n = 6, 7, 8 (repdig3.py). A proof would need to control the unborrow pattern for every N. Greedy subtraction of one repdigit at a time fails, because the gaps between rep(n) and 2·rep(n) exceed N_n.
