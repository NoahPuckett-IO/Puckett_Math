# OEIS A403080: Ryłko's count of matchings with the most diagonals is correct

*Noah Puckett · 14 December 2026 · a conjecture by D. Ryłko*

**In one sentence.** Matchings of the 2n × 2n grid with diagonals that use the most diagonal edges are counted exactly as Ryłko predicted.

- **Problem.** D. Ryłko (Dec 2026) conjectured the number of perfect matchings that use the most diagonal edges. The graph is the 2n × 2n grid with the diagonals (i,j)–(i+1,j+1) added, and the maximum is 2n(n−1) diagonal edges. The conjectured count is n!² for even n and (n−1)!(n+1)! for odd n. It had been checked for n ≤ 10.
- **Result.** [THEOREM_A403080.md](THEOREM_A403080.md) proves the conjecture for every n.
  - Each odd diagonal line carries exactly one grid edge.
  - A parity argument forces the grid edges into disjoint three-line blocks, one around every other even line.
  - A block whose even line has 2k cells contributes exactly k(k+1).
- **Check.** diagmatch.py and diagstruct.py count 2, 4, 48 and 576 for n = 1–4 and confirm the block pattern.
