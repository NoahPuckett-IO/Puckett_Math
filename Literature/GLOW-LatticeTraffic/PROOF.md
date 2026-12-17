# Maximal grid traffic sits at the corners for every n ≥ 496

*Noah Puckett · December 2026 · a proof of Conjecture 7.4 of Gil, Liang, Odetola and Weiner (arXiv:2609.01562)*

**In one sentence.** Wallis-type bounds settle n ≥ 1937, and exact integer arithmetic covers 496 ≤ n ≤ 1936.

**Claim (their Conjecture 7.4).** For every n ≥ 496 and every obstruction B on the antidiagonal x+y=n, the maximum
of f_B is attained at (1,1) and (n−1,n−1). Equivalently, ρ(n) < 1 for all n ≥ 496.

**What the paper already gives.**
- Their Props 7.1–7.2 and the main theorem (for n ≥ 9 the maximum is attained in the ten-point set C) reduce the
  claim to R_n(a) < 1 for all 1 ≤ a < n/2, where
  R_n(a) = G(n,a)/D(n), G(n,a) = (n−2a+1)/(n−a)·C(n,a)·C(n−2,a−1), D(n) = C(2n−2,n−1)/n.

**Simplification.** Since C(n−2,a−1) = C(n,a)·a(n−a)/(n(n−1)):

  R_n(a) = (n−2a+1) · a · C(n,a)² / ((n−1) · C(2n−2, n−1)).                                    (★)

**Tools.**
- (W) For k ≥ 1: 4^k/√(π(k+½)) < C(2k,k) < 4^k/√(πk).
  - Proof: a_k = C(2k,k)√k/4^k is increasing, since a_{k+1}/a_k = (2k+1)/(2√(k(k+1))) > 1.
  - b_k = C(2k,k)√(k+½)/4^k is decreasing, since b_{k+1}/b_k = √((2k+1)(2k+3))/(2k+2) < 1.
  - Both tend to 1/√π (Wallis).
- (E) For 0 ≤ y < 1: (1−y)/(1+y) ≤ e^{−2y}.
- (C) Let N = n+1 and c = ⌊n/2⌋. Then C(n,a) = C(n,c)·∏_{j=a+1}^{c} j/(N−j). Writing j = N/2 − x, each factor is
  (1−y)/(1+y) with y = 2x/N, so by (E) it is at most e^{−4x/N}.

**Even n = 2m.** Put a = m−t with 1 ≤ t ≤ m−1.
- The x's in (C) are ½, 3/2, …, t−½, with sum t²/2. Hence C(n,a)² ≤ C(2m,m)² e^{−4t²/N}.
- By (W): C(2m,m)²/C(4m−2,2m−1) < 4√(2m−½)/(√π m).
- Also (m−t)/(2m−1) < ½.
- So (★) gives R < (2t+1)·2√(2m−½)/(√π m)·e^{−4t²/N} < (4/√π)·(√N/(N−1))·(y+1)e^{−y²/N}, with y = 2t.

**Odd n = 2m+1.** Put a = m−u with 0 ≤ u ≤ m−1.
- The x's are 1, …, u, with sum u(u+1)/2. Hence C(n,a)² ≤ C(2m+1,m)² e^{−4u(u+1)/N}.
- Using C(2m+1,m) = C(2m+2,m+1)/2 and (W): C(2m+1,m)²/C(4m,2m) < 4√(2m+½)/(√π(m+1)).
- Also (m−u)/(2m) ≤ ½.
- With y = 2u+1 we have 4u(u+1) = y²−1, so R < (4/√π)·N^{−1/2}·e^{1/N}·(y+1)e^{−y²/N}.

**Maximizing in y.** On y ≥ 0, (y+1)e^{−y²/N} is maximal at y* with 2y*(y*+1) = N. There y*² = N/2 − y* and
y* < √(N/2), so the maximum is at most (√(N/2) + ½ + 1/(4√(2N)))·e^{−1/2}·e^{1/√(2N)}. Hence:
- even n: R < F_e(N) = (4e^{−1/2}/√π)·[N/√2 + √N/2 + 1/(4√2)]/(N−1)·e^{1/√(2N)};
- odd n: R < F_o(N) = (4e^{−1/2}/√π)·[1/√2 + 1/(2√N) + 1/(4√2·N)]·e^{1/√(2N)+1/N}.

Each is a product of positive decreasing functions of N, so each is decreasing. Both tend to
2√2·e^{−1/2}/√π = 0.96788… . Evaluation (bound.py, 40-digit mpmath): F(n+1) < 1 for every n ≥ 1937.

**Finite range.** For 496 ≤ n ≤ 1936, exact big-integer evaluation of (★) over all 1 ≤ a < n/2 gives
R_n(a) < 1 throughout (exact.py).

Together with the analytic bound, ρ(n) < 1 for all n ≥ 496. ∎

**Consistency checks.**
- (★) matches f_B(1,0) > f_B(1,1) by direct path counting for all n < 40 and all a.
- n = 495 is still anomalous (a = 240).
- The 38 exceptions in 376–495 match the paper's list.
- Brute-force maximization over all grid points (fullgrid.py) gives:
  - n = 496, B ∈ {(238,258), (240,256), (242,254), (100,396)}: argmax {(1,1), (495,495)};
  - n = 495, B = (240,255): argmax {(1,0), (495,494)}.
- Asymptotically ρ(n) ≈ 0.96788 + 0.69/√n, which explains why the anomaly dies out near n ≈ 500.
