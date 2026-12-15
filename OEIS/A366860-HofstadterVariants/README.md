# OEIS A366860, A366870, A366871 (Hofstadter-type a(n) = n − a(⌊a(n−1)/k⌋)): **solved: the asymptotic conjectures proved (14 Dec 2026)**

- **Problem.** I. Gutkovskiy (Oct 2023) conjectured that a(n) ~ c_k·n for these sequences, where c_k = (√(k²+4k) − k)/2:
  - k = 3 (A366860): c = (√21 − 3)/2;
  - k = 4 (A366870): c = 2(√2 − 1);
  - k = 5 (A366871): c = (3√5 − 5)/2.
  The k = 2 case, A286389, was already settled by Dekking combined with Shallit's mechanized proof.
- **Result.** [`THEOREM_A366860.md`](THEOREM_A366860.md) proves a(n)/n → c_k for every k ≥ 2 by hand.
  - The sequence is slow and a(n) ≥ (1 − 1/k)n.
  - With f(x) = 1 − x²/k, the liminf l and limsup L satisfy l ≥ f(L) and L ≤ f(l).
  - f∘f has no 2-cycle in [0, 1] because x + y = k ≥ 2. This forces l = L = c_k.
- **Check.** `hof3.py` gives a(N)/N agreeing with c_k to 5 digits at N = 10⁵ (k = 3), with bounded discrepancy.
