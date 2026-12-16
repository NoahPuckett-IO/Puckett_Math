# Signed sums and disjoint sumsets

Research record for 15 December 2026. Four proposed arguments, zero confirmed closures. Local review only. The draft numbers below follow [Bajnok, Additive Combinatorics, version 2](https://arxiv.org/pdf/1705.07444v2). A conjecture and its accompanying request for a proof are one target. Compare the published book and subsequent work by statement, since numbering can change.

## Three residues distinguish all signed sums of a fixed length

C.53 and C.54, pages 162–163. The proposed contribution is a uniform cubic upper bound with leading coefficient one for the exact signed shell. It does not determine the optimal threshold.

A second check avoids the interval argument. If two coefficient vectors collide over the integers, their difference (x,y,z) has norm at most 2h in the sum of absolute values and even coordinate sum. Reverse its sign if necessary to write the sum as 2k with k nonnegative. The positive coordinates sum to at most h+k. For k positive a collision gives

$$
 2kc=(h+1)x+hy\le(h+1)(h+k)\le k(h+1)^2<2kc.
$$

The penultimate comparison uses h(k−1) ≥ 0. For k zero the difference is an integer multiple of (h,−h−1,1), whose norm is 2h+2. Only zero survives. The diameter 2hc explains both the strict modular cutoff and the collision at its predecessor. Check h=1 separately by reducing the six signed singletons modulo seven.

Compare with Day's 2011 work and later constructions under signed Sidon sets, signed bases, and maximum signed sumsets. I could not verify the underlying report in full.

## The largest set disjoint from its sums and its negatives

G.55 and G.56, pages 347–348. G.54 already gives the cyclic examples. The claims to check are the matching upper bound and the equality classification above density one quarter. Search also under disjoint iterated sumsets, asymmetric sum-free sets and simultaneous exclusion of zero sums and Schur triples.

[Kneser's theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf) applies after removing the empty case, with the stabilizer of the difference set. Projecting the exclusions prematurely can fail. The argument counts elements before projecting. For quotient order 4u+2 the integer choice c=u+1 gives a bound of u+1/2, so rounding this to u would be unjustified. At equality above one quarter all occupied cosets are full, so the exclusions descend. For [Vosper's theorem](https://arxiv.org/pdf/1501.06419#page=10) both sets have k+1 elements and their sum has 2k+1 ≤ 4k+1 elements. The singleton case at p=3 is separate. The empty interval covers group orders one and two.

Check the extent of Zajaczkowski's 2013 results directly before circulation. I could verify the attribution through Bajnok only.

## Long signed zero sums in even cyclic groups

F.161, page 317. Check the exact length, odd parity and distinct inputs. The proposed result concerns every odd h from k−1 to 2k−1 in the cyclic group of order 2k. Compare plus-minus weighted Harborth constants and restricted signed zero sums. The sign-flipping identity appears in [Marchan and coauthors, Lemma 3.4](https://arxiv.org/pdf/1308.3315).

A repeated projection modulo k does not merge the input positions. In the quotient by the subset-sum stabilizer, an intermediate translation symmetry would persist upon every later addition. Thus the growth count includes repeated nonzero terms. For h=k−1 with an odd member and at most one special residue, inequality (1) forces z=1 and either d=2 or d=k on failure. An odd member excludes d=2. In the case with both special residues available, the balanced signed sum of the other k−2 terms lifts to zero or k. Choose the matching special residue last. For k=4 the exceptional triples have ordinary totals eight. For k=1 only length one arises. For k=2 the other length is three, above k. The construction of an odd total still has two reserved choices at length 2k−1.

Compare the surrounding attributions and Collins's 2014 report with the full range. The original report remains unverified.

## Signed and ordinary minimum sumsets agree for more than three quarters of the sizes

D.28 and D.29, page 187. The proposed strict frequency estimate is over all sizes in each finite abelian group. The comparison uses [Bajnok and Matzke, Theorems 2 and 5](https://arxiv.org/pdf/1412.1608). The exponent condition gives a sufficient construction. Its failure need not imply disagreement.

The interval grid uses right-closed cells. Both ceiling jumps and the last available point occur at cell boundaries because s divides n. The normalized bad length is multiplied by n/2, so equality at length one half would be insufficient. On an odd interval a multiple s of d has sx strictly greater than the integer sj/d. Consequently its odd numerator is at least sj/d. This comparison needs the open left endpoint.

The unbounded part relies on the large-prime argument and the cutoff B, then treats every higher valuation with a common initial segment of levels. A negative label −b uses levels through b for every valuation at least b. In its last zone the extra possible factor pT must remain in the minimum defining the deletion denominator. A positive label permits dropping it only at the actual final level. These distinctions also apply when further large prime factors divide n.

Run Python 3 with assertions enabled on check_intervals.py. The exact rational checks returned all 28 labels with 2N greater than M. They cover the displayed finite comparisons only. A fresh reviewer should independently derive the boundary gains, especially the shortened j=1 interval, and the estimates uniform in p and q.

## Release status

No independent referee has verified these arguments. Searches by problem label and formulation in papers, preprints and public repositories have not established novelty. Original reports and author records remain gaps. Recheck the primary literature, author pages and public proofs before any release. Exclude any overlapping target. No claim about private work or priority follows from these searches.

The Markdown files are the sources. The PDF previews use Newsreader and New Computer Modern Math via Typst because the repository browser renderer failed locally. The initial command-line upload failed with HTTP 401. This folder is for draft review only.

## Second adversarial pass on 15 December 2026

I reread the four statements in [the source](https://arxiv.org/pdf/1705.07444v2) and checked the following potential failures separately from drafting. This was a second pass by Codex within the same session. It cannot establish independent review.

* **Three residues.** Day's suggested triple and the threshold question are different claims. C.54 explicitly invites an improved upper bound. The argument proves the bound without deciding whether Day's triple works. At h=1 the inequality for c gives c=3. At every positive h the difference between the conjectured and proposed polynomial upper bounds is h cubed plus 5h, strictly positive.
* **Disjoint sumsets.** The three sets are the zero-fold, one-fold and two-fold sums. A single (2,1) exclusion is insufficient. The bound from the difference set counts both A and its negative using the separate zero exclusion. In the equality case the quotient prime is forced by strict decrease of (1+1/d)/4. The two consecutive blocks in the complement must abut, since their lengths sum to the whole complement. This argument depends on both blocks lying inside that complement. I checked [Kneser, Theorem 1 as stated by DeVos](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf) and [Vosper, Theorem 4.1 as stated here](https://arxiv.org/pdf/1501.06419#page=10).
* **Long signed zero sums.** [Lemma 3.4](https://arxiv.org/pdf/1308.3315#page=5) uses the opposite initial signs. Complementing a subset exchanges the conventions. In the odd-count branch with both special elements, the number of nonspecial evens is k−1−o. Together with o−1 odds this leaves k−2 positions before the last choice. When k is even and only one odd is present, the all-even choice omitting k works because k−2 is even. For h=k odd, deleting either special element would not always work. The selected one must match the parity of the total. This is possible since 0 and k differ in parity.
* **Signed minimum sizes.** In [Theorem 5](https://arxiv.org/pdf/1412.1608#page=8), substituting d=n/s and the final factor E/gcd(s,E) into the required inequality gives sm ≤ n gcd(s,E), exactly the stated test. On a boundary interval left of u, write x=u−ε. If su is odd and the numerator drops below su, it drops by at least two, so sε ≥ 1. The universal lower bound x−1/s then gives u−2ε or more. For j=1 and R=P the only possible overlap in the terminal construction requires q/P>1 to trigger the odd choice. Since q=1+2kP/3 there is no such ratio below 6/5. For the large-prime inverse argument, the odd t construction with w>2p/3 uses wt congruent to p−(p−w)t modulo 2p. The latter lies strictly between −p and zero. This places the residue in the required upper half. For the final small-ratio count, z≥2/p gives k≤17p/40≤(p−1)/2 at p≥53. Each contribution is at least z since 2−2(17/20)−1/p>1/4. The valuation cutoff B exists for every q. Passing (3) at level b uses no assumptions about higher levels. Beyond the finite list the four rows require respectively 0.015+1/32, 1/15+1/32, 0.085+1/32 and 0.015+1/32 to be strictly below their gain bounds. All four inequalities hold.

### Reproducible attempts to falsify the claims

Run python check_drafts.py with Python 3.10 or newer and assertions enabled. The following checks passed.

| Argument | Direct test |
|---|---|
| Three residues | All signed coefficient triples for lengths 1 through 12, at the proposed cutoff and its predecessor |
| Disjoint sumsets | Every candidate of the proposed size and one larger through cyclic order 18, including the complete list of equality cases above one quarter |
| Long signed zero sums | All prescribed odd lengths through even order 12, checking existence at the proposed maximum and exclusion one size higher |
| Signed minimum sizes | All 28 printed fractions reconstructed by integer interval merging and compared with the rational event sweep. Both use the manuscript's interval rules. The integer reconstruction reads the labels from the table and cannot independently certify exhaustive label selection. |

### Literature and release decision

The [author's book page](https://belabajnok.net/) gives general research context. [Zajaczkowski's CV](https://cczmath.wordpress.com/wp-content/uploads/2020/10/cv.pdf#page=2) confirms the project title and citation but does not supply the proof. I searched the exact report titles from references 57, 60 and 203, along with the alternative terms above, arXiv full text and GitHub-indexed material. The searches did not settle prior work.

* [Bajnok and coauthors on cyclic sum-free sets](https://arxiv.org/pdf/1809.01767) consider disjointness of a pair of iterated sums. An application to all three exclusions would require an additional implication.
* [Elementary abelian groups](https://arxiv.org/pdf/1412.1609) provides prior results on the signed minimum for a specific family. These cases cannot be claimed separately.
* [Restricted signed sumsets I](https://arxiv.org/pdf/2504.09316) treats positive integers. [Signed sumsets in groups and fields](https://arxiv.org/pdf/2605.03483) includes bounds under intersection and field hypotheses. I found no deduction from these statements that settles the four targets. That reading leaves open other formulations and later results.

All four stay off the publication list pending novelty verification and separate review. No OEIS target was used. The exclusions in d31b715 remain in force.

### Public proof repository check on 15 December 2026

GitHub code searches paired Bajnok with C.53, F.161, D.28 and signed sumsets, and paired Zajaczkowski with sum-free. The returned [power-sum bibliography](https://github.com/oz-coden/power-sum-equations/blob/9fbe5574471352ee0f268c5ab8eb37179f34cbbb/studies/signed-monotonicity/literature.md) and [weak covering notes](https://github.com/rat/weak-covering-conjecture/blob/b35de299c0d8ce486d46638c81aa74ee57216d67/notes/H-003-external-consult-prompt.md) contained related literature references. The search results did not resolve the novelty questions. Coverage of repositories and alternative terminology is incomplete.
