# Erdős #1094: research notes

*Noah Puckett · 30 November 2026 · working notes*

**In one sentence.** Notes from an audit of the reduction for Erdős #1094, including a correction to a claimed known result.

Target: {(n,k) : 0 < k, 2k <= n, minFac(C(n,k)) > max(n/k, k)} is finite. lefttosolve: difficulty 59, 57 pts,
0 live agents, reduction R1 = H1 (n >= k^2) + H2 (2k <= n < k^2), both open.

CORRECTION to the lefttosolve reduction note: R1.H1 is NOT a known theorem. Ecklund 1969 (Pacific J. Math 29,
267–270; read in full) proves only: for n >= 2k, C(n,k) has a prime divisor p <= n/2 except C(7,3) (Erdős #384).
Ecklund CONJECTURED the n > k^2 / p < n/k statement; erdosproblems #384 and #1094 confirm it is open (only
p << n/k^c known; Selfridge's version: n >= k^2 - 1 except C(62,6)).
Partial known: for each fixed k the exceptions with n >= k^2 satisfy n <= lcm(1..k) + k - 1 (perturbedmuffin's
lemma on lefttosolve), so each k-slice is finite; the open part is uniformity in k (no exceptions for large k).
Related: #1093 (deficiency; ELS93: deficiency >= 1 implies n << 2^k sqrt k), #1095 (g(k); Konyagin exp(c log^2 k)).
Doable sub-result: formalize "each fixed-k slice of H1 is finite" in Lean (from the lemma above). Not a solution.
