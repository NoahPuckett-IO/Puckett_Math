# OEIS A398180: all five of Granvik's conjectures are true

*Noah Puckett · 14 December 2026 · conjectures by M. Granvik (August 2026)*

**In one sentence.** The diagonal, the second column, the subdiagonal and the row sums of Granvik's triangle match the sequences he predicted.

- **Problem.** M. Granvik (Aug 2026) conjectured five identifications for the triangle T(n,k) = (n−1)Σ_i T(n−i,k−1):
  - the diagonal is n!;
  - the second column is n²;
  - the subdiagonal is A125062;
  - the row sums are A193657;
  - the alternating row sums are A000255.
- **Result.** [THEOREM_A398180.md](THEOREM_A398180.md) proves all five.
  - The row sums satisfy r_n = 1 + (n−1)s_{n−1}, which telescopes into A002627.
  - The alternating partial sums are signed derangement numbers.
  - The subdiagonal matches the e.g.f. of A125062.
- **Check.** checks4.py checks all five through n = 14.
