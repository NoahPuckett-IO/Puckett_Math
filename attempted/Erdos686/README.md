# Erdős #686 for N = 4: dropped

*Noah Puckett · December 2026 · attempted*

**In one sentence.** No argument uniform in k was found, so the problem was set aside.

Question: can N = 4 (or p², p ≥ 5) be written as (m+1)…(m+k) / ((n+1)…(n+k)) with k ≥ 2, m ≥ n + k? On the forum
(as of 5 Oct 2026) N = 4 is ruled out for k = 2, 3, 4, 6, 8, 12; nothing is uniform in k.

What was found (full log in notes/problem-hunt-log.md, section "Erdős #686"):
- **Prime matching.** Every p > max(k, P⁺(N)) with p^v ∥ F_k(m) has p^v ∥ some m+i and some n+j, so p^v divides
  D + δ with D = m − n and |δ| < k.
- **"Theorem A" (uniform in k).** rough(P) ≥ (m+1)^k / (k!(m+k)^{π(k)}) and
  rough(P) ≤ (D+k−1)^{2k−1} ∏_{k<p<2k} p / (2k−1)!. This rules out m ≲ 0.016k³ for k ≳ 200 (work/zoneA.py).
- **Negative fact.** Smoothness constraints alone cannot finish: CRT gives infinitely many blocks of k consecutive
  integers with every element e satisfying e/P⁺(e) ≥ 0.72k. Any all-k proof must use the exact equation.
- **Diophantine regime.** The equation gives a rational approximation to 4^{1/k} with
  Y²|4^{1/k} − X/Y| → (k² − 1) ln 4 / (3k). Runge works only for even k; Baker/Thue is effective per k but not uniform.

Why dropped: an all-k proof needs a new uniform Diophantine idea, and the forum is crowded.
