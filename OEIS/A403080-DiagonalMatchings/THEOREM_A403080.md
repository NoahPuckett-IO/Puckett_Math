# OEIS A403080: the number of perfect matchings with the most diagonal edges

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** Each odd diagonal line carries exactly one grid edge, and counting the placements of these edges gives n!² or (n−1)!(n+1)!.

**Status:** proved by hand, 14 December 2026. Brute force for n ≤ 4 is only a sanity check.

## The conjecture

Let G_n be the 2n × 2n grid graph on the cells (i, j), 0 ≤ i, j < 2n, with the diagonal edges (i, j)–(i+1, j+1) added. T(n, k) counts the perfect matchings of G_n that use exactly 2k diagonal edges, for 0 ≤ k ≤ n(n−1).

**Conjecture (Dawid Ryłko, Dec 2026).** T(n, n(n−1)) = n!² for even n and (n−1)!·(n+1)! for odd n. It had been checked for n ≤ 10.

**Theorem.** The conjecture holds for every n ≥ 1.

## Setup

**Lines.** Split the cells into diagonal lines ℓ_d = {(i, j) : j − i = d}, −(2n−1) ≤ d ≤ 2n−1.

- Line ℓ_d has 2n − |d| cells.
- Number them by a position p = 0, 1, …, 2n − |d| − 1 from the top-left. Use p = i when d ≥ 0, and p = j when d < 0.
- A diagonal edge joins two consecutive cells of one line. A grid edge joins lines d and d ± 1.

**Ladder lemma.** Let s = |d|. Take a line at distance s ≥ 1 from the main diagonal (the "outer" line) and the line at distance s − 1 on the same side (the "inner" line). Then outer position p is adjacent exactly to inner positions p and p + 1.

*Check.* Let d ≥ 0, with inner line d and outer line d + 1. The inner cell (i, i+d) at position i has two grid neighbours on line d + 1: the cell (i, i+d+1) at position i, and the cell (i−1, i+d) at position i − 1. Equivalently, outer position p meets inner positions p and p + 1.

For d ≤ 0, use positions p = j. The inner cell (j+|d|, j) has two grid neighbours on line d − 1: (j+|d|+1, j) at position j, and (j+|d|, j−1) at position j − 1. This is the same rule.

In particular, both ℓ₁ and ℓ₋₁ are outer to ℓ₀.

**Counting grid edges.** A perfect matching with D diagonal edges has (4n² − 2D)/2 grid edges.

- Every grid edge has exactly one endpoint on an odd line, since it changes d by 1.
- Every odd line has odd length, so at least one of its cells is matched by a grid edge.
- There are 2n odd lines, so there are at least 2n grid edges. Hence D ≤ 2n(n−1).

Call a cell matched by a grid edge a **defect**. A matching with D = 2n(n−1) is exactly one with 2n grid edges. In such a matching each odd line has exactly one defect, and the grid edges pair each odd-line defect with an even-line defect.

**Defect positions.** Removing the defects from a line (a path) must leave segments of even length, and then the diagonal edges on that line are forced.

- **Odd line:** its single defect sits at an even position.
- **Even line:** its defects q₁ < q₂ < … < q_t alternate in parity, starting even (q₁ even, q₂ odd, …). In particular t is even.

Conversely, any choice of defects with these properties, together with a matching of defects by grid edges, extends to exactly one perfect matching.

## Step 1: the defects are forced into blocks

Work on one side of the main diagonal, at distances s = 1, …, 2n − 1.

1. **Outermost.** The line at s = 2n − 1 is a single corner cell. Its defect can only pair inward, with line 2n − 2.
2. **Line 2n − 2.** It has length 2 and must have an even, positive number of defects, so both its cells are defects. Its second defect pairs with the only other odd neighbour, line 2n − 3.
3. **Line 2n − 4.** Its possible partners are on lines 2n − 3 and 2n − 5. Line 2n − 3 is used up, so at most one partner remains. The count must be even, so it is 0.
4. **Line 2n − 5.** It must therefore pair inward, with line 2n − 6. That line then needs a second defect, which can only come from line 2n − 7.
5. **Induction.** Continuing, the even lines at distance s ≡ 2n − 2 (mod 4) carry exactly two defects. These come from the odd lines at s ± 1. The other even lines carry none.

At the main diagonal there are two cases.

- **n even.** Then 2 ≡ 2n − 2 (mod 4). Line 1 pairs outward with line 2, and ℓ₀ gets no defect.
- **n odd.** Line 2 gets no defect, so lines +1 and −1 both pair with ℓ₀, which gets exactly two.

Brute force for n ≤ 4 shows exactly this pattern.

## Step 2: counting one block

Take a block: an even line E of length m = 2k with its two odd neighbours. Consider first the case away from the main diagonal, where one neighbour is outer (length 2k − 1) and one is inner (length 2k + 1).

E must have defects q₁ < q₂ with q₁ even and q₂ odd. One of them is matched to each odd neighbour.

- **The outer neighbour gets x ∈ {q₁, q₂}.** Its defect position e must be even with x ∈ {e, e + 1}. Since x ≤ 2k − 1, this is e = x for even x and e = x − 1 for odd x. In both cases 0 ≤ e ≤ 2k − 2, so there is exactly one choice.
- **The inner neighbour gets the other one, y.** By the ladder lemma, inner position f is adjacent to E-positions f − 1 and f. So f = y for even y and f = y + 1 for odd y. In both cases f is even with 0 ≤ f ≤ 2k, so there is exactly one choice.

Hence a block is determined by the pair (q₁, q₂) and by which of the two goes outward.

- The pairs are q₁ = 2a, q₂ = 2b + 1 with 0 ≤ a ≤ b ≤ k − 1. There are k(k+1)/2 of them.
- Doubling for the choice of direction gives **k(k+1)**.

For the block at ℓ₀ when n is odd (m = 2n, k = n), both neighbours ℓ±1 are outer. Each assignment of {q₁, q₂} to {ℓ₁, ℓ₋₁} is again uniquely realisable, so this block also contributes k(k+1).

## Step 3: the product

The blocks use disjoint lines, and every other line is matched entirely by diagonals. So T(n, n(n−1)) is the product of the block counts. A block at distance s has k = n − s/2.

- **n even.** Each side has blocks with k = 1, 3, …, n − 1. Since Π_{k odd < n} k(k+1) = n!, the total is (n!)².
- **n odd.** Each side has k = 1, 3, …, n − 2, giving (n − 1)! per side. The central block gives n(n+1). The total is (n−1)!² · n(n+1) = (n−1)!·(n+1)!.

∎

## Remarks

- The section "Counting grid edges" reproves the maximum of 2n(n−1) diagonal edges stated in the entry's comment. We also get the rigid "every other even line" structure of the maximising matchings.
- Sanity check: diagmatch.py enumerates the matchings with exactly 2n grid edges for n = 1, 2, 3, 4. It finds 2, 4, 48 and 576, which agree with the formula and with the OEIS row ends. diagstruct.py confirms the defect pattern of Step 1.
