# Leximin double occurrence words with pattern recurrence index 2 number (7/3)n³ − 6n² − (7/3)n + 10

*Noah Puckett · 7 December 2026 · a proof of Conjecture 6.1 of arXiv:2612.00880*

**In one sentence.** A canonical decomposition into at most four maximal chains makes the count a cubic in n, which four exact values then pin down.

**Claim.** For every n ≥ 3, the number of leximin double occurrence words (DOWs) of size n with pattern recurrence
index PI = 2 is
  a(n) = (7/3)n³ − 6n² − (7/3)n + 10.

Leximin DOWs of size n are the relabeling classes of DOWs, that is, perfect matchings of the positions 1..2n
(paper, eq. (1)). We work with matchings throughout.

## 1. Bundles and the characterization of PI ≤ 2
A **bundle** of size m is a set of m chords whose left endpoints are m consecutive positions and whose right
endpoints are m consecutive positions. Its chords pair the i-th left position either with the i-th right
position (*parallel*, a repeat pattern αα) or with the (m+1−i)-th (*nested*, a return pattern αα^R).
A single chord is a bundle of either shape.

- A reduction deletes the two blocks of a repeat or return pattern. Those blocks form a bundle whose blocks are
  contiguous in the current word.
- PI(w) = 1 iff w itself is one bundle of size n: w = αα or αα^R.
- Hence **PI(w) ≤ 2 iff w = Y with a bundle X inserted**: Y is a bundle of size m ≥ 1, and X is a bundle of size
  k = n − m whose two blocks are placed, contiguously, into two gaps g₁ ≤ g₂ of Y's word.
- PI(w) = 2 iff this holds and w is not a single bundle.

## 2. Canonical decomposition into maximal chains
Call chords c = (i, j) and c′ = (i+1, j′) **bonded** if j′ = j ± 1.
- Each chord has at most two bonded neighbours (through its left endpoint ± 1), so the bond graph is a disjoint
  union of paths.
- Along a path the type is constant. If (i−1, j−1), (i, j) is parallel and (i, j), (i+1, j−1) is nested, then
  j−1 would be used twice.
- Hence every matching w splits **uniquely** into maximal bonded chains B₁, …, B_s (*super-chords*). Each is a
  bundle, and w is determined by:
  - its **skeleton** T, the matching on 2s points obtained by contracting each chain's two blocks to points;
  - the **sizes** |B_r| ≥ 1;
  - the **shapes** (parallel or nested) of the chains of size ≥ 2.

  The skeleton, sizes and shapes must satisfy the **maximality** condition: no two chains are bonded at a
  junction.

**Lemma A (junctions).** Whether two chains adjacent in the skeleton are bonded at their junction depends only on
their shapes and on whether each has size 1.
- *Proof.* The junction chords are the last chord of one chain and the first chord of the next. A chord's partner
  is the first or the last position of the other block, according to shape. A single chord counts as both
  shapes. Bondedness asks whether these two partner positions are adjacent. Since the blocks are contiguous,
  the answer is decided by shape and by size = 1 alone. □

**Lemma B (at most four chains).** If PI(w) ≤ 2, then w has s ≤ 4 chains.
- *Proof.* Write w = Y with X inserted.
- X's chords are pairwise bonded in sequence, so X lies inside one chain.
- Before insertion, Y is a single bonded path. Each inserted block of X breaks at most one bond of Y: block X₁
  separates two consecutive left (or right) endpoints of Y, and so does X₂. So Y's chords lie in at most 3
  chains of w.
- Hence s ≤ 1 + 3. □

**Lemma C (validity depends on size classes).** For a skeleton T and shapes, whether the expanded word has
PI = 2 depends only on T, the shapes, and the class of each size in {1, 2, ≥3}.
- *Proof.*
  - "Not a single bundle" ⇔ s ≥ 2.
  - "PI ≤ 2" ⇔ some sub-chain X of some chain B (by Lemma B's argument X lies in one chain, as a contiguous
    sub-chain) has w − X a single bundle.
  - Deleting X shrinks B to B_rem of size |B| − |X| and changes no other adjacency. Whether the remaining chains
    then merge into one bundle is decided at junctions (Lemma A). That depends only on the shapes, and on whether
    B_rem has size 0, 1 or ≥ 2, and (when B_rem ≠ 0) on whether X is a prefix, a suffix or an interior piece of B.
  - The available values of |B_rem| ∈ {0, 1, ≥2} with these placements are determined by |B| ∈ {1, 2, ≥3}.
  - Maximality depends only on shapes and on size = 1 (Lemma A). □

## 3. Polynomiality
By Lemmas B and C,
  a(n) = Σ over valid triples (T, shapes, class vector) of #{size vectors summing to n in that class vector},
over finitely many triples with s ∈ {2, 3, 4}.
- Let a class vector have f parts fixed at 1 or 2 (summing to F) and b parts ≥ 3. Its number of size vectors is
  - C(n − F − 2b − 1, b − 1) for b ≥ 1, which is a polynomial in n of degree b − 1 ≤ 3 and is exact for all
    n ≥ F + 2b + 1 ≤ 2s + 1 ≤ 9;
  - [n = F] for b = 0, which is zero for n ≥ 9.
- Hence **a(n) agrees with a polynomial of degree ≤ 3 for all n ≥ 9.**

## 4. Determining the cubic
- A cubic is fixed by four values.
- The exact counts from the characterization in §1 (exhaustive generation of all insertions, dow.py) are
  a(9..12) = 1204, 1720, 2364, 3150.
- These equal (7/3)n³ − 6n² − (7/3)n + 10 at n = 9, 10, 11, 12. So the formula holds for all n ≥ 9.
- For 3 ≤ n ≤ 8, the paper's exhaustive Table 1 gives 12, 54, 140, 284, 500, 802, which equal the formula, and
  dow.py reproduces them independently.
- dow.py also agrees with the formula for every n ≤ 16. □

## Remarks
- The proof explains the cubic. Words with PI = 2 have at most four maximal chains, and four chains contribute
  C(n−·, 3) choices of sizes.
- The only computation used is the exact count at four sizes (9–12), from a generator proved exact in §1. A fully
  hand-made version would enumerate the skeletons of Lemma B and their valid shape and class vectors.
