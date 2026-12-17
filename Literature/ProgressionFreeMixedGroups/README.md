# Smallest maximal progression-free sets in (ℤ/2)ʳ × ℤ/h

*Noah Puckett · 14 December 2026 · drafts, not yet reviewed*

**In one sentence.** Hand proofs that every fiber is nonempty, with the exact answer when m ≥ h and a forced structure when some fiber is a singleton.

## The question

Work in the group G = E × H, where E = (ℤ/2)ʳ has m = 2ʳ elements and H is abelian of odd order h. A set S ⊆ G is **progression-free** if it contains no three *distinct* terms x, x+d, x+2d. It is **maximal** if adding any new element creates such a progression.

Let s(E, H) be the size of the **smallest** maximal progression-free set. These are also called "saturated" or "complete" progression-free sets.

## Why the problem becomes concrete

Split S into fibers: for each e ∈ E, let F_e be the set of labels y ∈ H with (e, y) ∈ S. A progression in G has its two endpoints in the same fiber, while its middle term can sit in any fiber. So S is progression-free exactly when no midpoint of two labels in one fiber is a label anywhere. Maximality says that every missing label is blocked, either as a middle term or as an endpoint.

## Results proved by hand ([PROOFS.md](PROOFS.md))

1. **Every fiber is nonempty**, so s ≥ m. Equality holds exactly when m ≥ h. In that range the minimum sets are the surjective labelings E → H, so there are Σⱼ (−1)ʲ C(h, j)(h − j)ᵐ of them.
2. **Singleton lemma.** When m < h and some fiber is a single label, the structure is forced: the labels used form a set U closed under halving, and the missing labels are exactly the midpoints.
3. **Exact values for prime powers.** Let h = pᵃ with 2 a primitive root mod pᵃ, and let (p−1)pᵃ⁻¹/2 ≤ m < h. Then:
   - s = 2m for a = 1;
   - s = m + 4 for h = 9;
   - s = m + (p−1)pᵃ⁻¹/2 in every other case.

   The hypothesis holds for every power of 3. The lower bounds and the matching constructions are both given.

## A second method for primes ([COVERS.md](COVERS.md))

Let h = p be a prime with (p−1)/2 ≤ m < p. Then s = m + min(m, δ(p)), where δ(p) is the cheapest way to cover the nonzero residues by certain cliques. It is finite exactly when 2 is **not** a primitive root mod p.

The table there works out p = 7, 17, 23, 31, 41, 43, 47, 79 and 97. certificates.py and constructions.py check those nine cases (Python 3.10+, no extra packages).

## Prior-art search (14 Dec 2026)

No exact results for (ℤ/2)ʳ × H turned up. The closest work, Csajbók–Nagy (arXiv 2401.06283; arXiv 2606.30186), covers odd-order groups and upper bounds for ℤ_m. The problem has no single poser, so nobody was emailed.

## Still to do

- Check each lower bound before its construction.
- Confirm that the literature uses the same "three distinct terms" convention.
- Search for prior work before calling any of this new.
