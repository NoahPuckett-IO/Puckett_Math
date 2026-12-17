# Working notes on a one-sided Shakan inequality for 4A − A

*Noah Puckett · December 2026 · on Remark 5.2 of Hegarty and Ognissanti (arXiv:2611.41617)*

**In one sentence.** If an absolute constant exists, the best one is 8, attained only by dilates of {0,1,4,5}; the existence question is still open.

## Problem
For a finite A ⊆ ℤ≥0 with 0 ∈ A, let P(A) = #{w ∈ 4A − A : w > 0} and d(A) = 4|A| − P(A).
- Paper, Theorem 5.1: d(A) ≤ 60(s+1)^{4/5} − 56, where s = max A.
- Paper, Remark 5.2: "d(A) = O(1) … remains open". If d(A) = O(1), the paper's analysis would yield their
  Conjecture 1.3: maximum 4-sum-free subsets of [−n, n] are within O(1) elements of the extremal set.
- Two-sided background: Shakan (2016) proves |4A − A| ≥ 5|A| − O(1). The paper's literature search found no
  one-sided version, and neither did ours (2026-12-01).

## Conjecture (sharp form; brute force is consistent)
Let Π(A, h) = #{w ∈ 4A − A : w > −h} and D_h(A) = 4|A| + |A ∩ [0, h)| − Π(A, h). Then D_h(A) ≤ 8 for every
integer h ≥ 0.
- h = 0 is the open lemma. As h → ∞ the statement becomes |4A − A| ≥ 5|A| − 8, which is Shakan's inequality.
- The h-family is what the residue recursion naturally produces (below).
- Data:
  - brute.py: max d(A) = 8 over all A ⊆ [0, 25], attained only by t·{0, 1, 4, 5}.
  - bruteh.py: max D_h = 8 for all h ≤ 12 over A ⊆ [0, 16].
  - bysize.py (A ⊆ [0, 18]): the max of D_h does not depend on h. By |A| it is 4, 6, 7, 8, 7, 6, 5, then 4–6
    for |A| ≥ 7, with near-periodic sets mod 4 giving 6. So the constant is a boundary effect.
- Scale invariance: D_h(gA') = D_{⌈h/g⌉}(A'), so WLOG gcd(A) = 1.
- bad.py: induction by removing one element fails. Near-periodic sets such as {0, 1, 4, 5, 8, 9, 12, 13} have
  no element whose removal costs 4.

## Proved facts
1. Residue identity. Let R be the set of residues mod 4 occupied by A, k = |R|, A_r = 4B_r + r,
   μ_r = min B_r, M_r = max B_r, m_r = min A_r. Then
       Π(A, h) = Σ_{r∈R} |(A − B_r) ∩ (θ_r, ∞)|,   θ_r = (r − h)/4.
   This holds because the elements of class −r mod 4 are 4c − r with c ∈ A − B_r.
2. Own part. (A_r − B_r) ∩ (θ_r, ∞) is in bijection with {w ∈ 4B̂_r − B̂_r : w > −h'_r}, where
   B̂_r = B_r − μ_r and h'_r = ⌈3μ_r + (3r + h)/4⌉. So it has Π(B̂_r, h'_r) elements. Moreover
   B̂_r ∩ [0, h'_r) contains (B_r ∩ [0, (h − r)/4)) − μ_r, so the h-terms are inherited correctly.
3. Chain bound. Along any monotone path in the grid (a_i − b_j) the values increase strictly, so cells with
   value ≤ θ form an initial segment. Hence
       |(A − B) ∩ (θ, ∞)| ≥ |A| + |B| − 1 − min_{a ∈ A, b ∈ B, a − b > θ} (|A ∩ [0, a)| + |B ∩ (b, ∞)|).
   Summing over classes:
       Π(A, h) ≥ (k+1)|A| − k − Σ_r loss_r.
   For k = 4 this gives D_h ≤ 8 whenever Σ_r loss_r ≤ |A| + 4 − |A ∩ [0, h)|. Taking b = μ_r,
   Σ_r |B_r ∩ [0, (h − r)/4)| = |A ∩ [0, h)| exactly. Arithmetic progressions are borderline (bound 8, truth 4).

## Where it gets hard (the plan)
- Classes with a dense own structure need the recursive bound (fact 2), which costs 8 per class. Classes far
  from the bottom need the chain bound (fact 3).
- For k = 2 with equal classes, e.g. A = 4B ∪ (4B + 1): the class-0 part is X ∪ (X + 1) with X = 4B − B.
  The cross gain equals the number of runs of X ∩ (θ, ∞). Sparse B has large D(B) but many runs.
- So the induction needs a "runs" refinement: the deficit of B is paid back by the runs of 4B − B. This is the
  next lemma to find: something like D_h(B) ≤ 8 − (runs-related gain), or a direct bound on |X ∪ (X+1)|.
- Tools: Lev–Smeliansky, |A + B| ≥ min(|A| + 2|B| − 2, max A + |B|) for normal-form A, B with
  max A > max B and gcd(A) = 1. Also Freiman's 3k − 4 theorem.

## Partial results (2026-12-01 late)
- Dense case, h = 0, k = 4, gcd(A) = 1. Use Lev–Smeliansky with max A = s > diam B_r:
  |A − B_r| ≥ min(|A| + 2|B_r| − 2, s + |B_r|). The nonpositive elements of A − B_r lie in [−M_r, 0], so
  over all classes they number at most Σ(M_r + 1) ≤ s + 4.
  If |A| + |B_r| ≥ s + 2 for every r, then P ≥ 4s + |A| − (s + 4) = 3s + |A| − 4 ≥ 4|A| − 8, since s ≥ |A| − 1.
  So very dense sets are done.
- Gap case (paper's (5.4), valid when all four classes occur): if A has an empty window (θ, θ + s/4] with
  θ < 3s/4, then d(A) ≤ d(A ∩ [0, θ]) + 4 − |A| ≤ d(A ∩ [0, θ]) once |A| ≥ 4. So the induction closes.
- Left: the intermediate regime (no s/4 gap, not dense) and the classes k ≤ 3. This is real casework, not a
  quick lemma.

## Session 3: following Balog–Shakan (refs/bs.txt, arXiv 1311.0422)
Their two-sided proof for p = 1, q = 4 has three moves: (a) peel a small residue class; (b) a class that is not
fully distributed (FD) yields min|Q_m| new elements (Lemma 3.1); (c) FD sets satisfy |X + qX| ≥ (q+1)|X| − q
outright. One-sided analogues:
- Shift normalisation (proved): if min A = μ, then Π(A, h) = Π(A − μ, h + 3μ), and
  |(A − μ) ∩ [0, h + 3μ)| ≥ |A ∩ [0, h)|. So the claim for sets containing 0 implies it for all A ⊆ ℤ≥0.
- Own-part bound (proved, under the induction hypothesis with constant C):
      own_r ≥ 4|A_r| + |A_r ∩ [0, 4m_r + h)| − C,   where m_r = min A_r.
  This is fact 2 with the threshold made explicit.
- Peeling (proved): Π(A, h) ≥ N_r(A) + Π(A ∖ A_r, h), because the residue classes are disjoint. So if
  N_r ≥ T_r := 4|A_r| + |A_r ∩ [0, h)| for some r, then D(A) ≤ D(A ∖ A_r).
  - peel.py: there are many non-peelable sets (APs, periodic sets, 4-element sets). Peeling alone is not
    enough.
- FD chain bound (proved): if X meets all four classes, then
      D_h(X) ≤ 4 + E′,   E′ = Σ_j |X ∩ (0, (m_j − h)/4]|,
  using the path that runs down the column a = 0 and then along the row b = μ_j.
  - fd.py: max D over FD sets in [0, 20] is 6, at {0, 3, 17, 18}, where E′ = 2, so the bound is tight.
- Split lemma (proved): for an integer θ ≤ 3s/4 − 1, if X is FD and
  |X| − 4 ≥ Σ_j |X ∩ (θ, θ + M_j]|, then D_h(X) ≤ D_h(X ∩ [0, θ]) (for h ≤ θ + 1).
- Open: the FD sets with a late-starting class (E′ large) and no sparse window. Then the non-FD cases via a
  one-sided Lemma 3.1. There, positivity bites: rows 4B_m + m − x with large x have few positive elements, so
  the "every row hits the own set" iteration needs B_m to have more than C elements above s/16.

## Session 4: the segment approach (2026-12-02)
Exact segment identity. For a prefix L = A ∩ [0, a] (0 ∈ L ⊊ A), let V = A ∖ L. Then
    D_h(A) = D_h(L) + δ,   δ = 4|V| + |V ∩ [0, h)| − #{w ∈ 4A − A : w > −h, w ∉ 4L − L}.

Segment Lemma (conjecture). If |A| ≥ 5, then for every h some proper prefix L has D_h(L) ≥ D_h(A).
- This implies D_h ≤ max over |A| ≤ 4 of D_h = 8, the sharp constant.
- anycut.py: holds for every A ⊆ [0, 16] and h ≤ 8. The only irreducible sets have |A| ≤ 4.
- anycut_rand.py: about 37,000 random (A, h) pairs, 0 failures. Removing the max works in 87% of cases, the
  (s−h)/4 cut in 11%, and some other cut in 0.4%.
- digits.py: digit sets with missing digits have very negative D. There is no growth along fractal families.

Proved bounds at a gap (a, a′) of A, with g = a′ − a, n_g = |A ∩ [0, 4g)|, and k_g = the number of residues
mod 4 met by A ∩ [0, 4g):
- (T1) δ ≤ (4 − k_g)(|V| − 1) + 4 − n_g. No induction is needed.
  - Proof: for each class j let Y_j = B_j ∩ [0, g−1]. Then V − Y_j ⊆ [a+1, ∞), Cauchy–Davenport applies, and
    Σ_j |Y_j| = n_g. Also 4L − L ⊆ (−∞, 4a], and the elements −v (v ∈ V, v < h) are new.
  - Consequences: removing the max works if |A ∩ [0, 4(s − s′))| ≥ 4. Any gap with A ∩ [0, 4g) meeting all
    four residues works.
- (T2) Assume D ≤ C for smaller sets, at every h. Write t = a − 3g. If t ≤ 0, then
  δ ≤ C − |L| − |V ∩ [a′, 4g)|. If t > 0, then δ ≤ C − |L| + t.
  - Proof: 4V − V = 4V̂ − V̂ + 3a′ with V̂ = V − a′. Its elements above 4a are counted by Π(V̂, 4g − a′).
    The |L| elements 4s − L are new and disjoint from 4V − V.
  - Large gap (g > s/4, C = 8): δ ≤ 8 − |A|.
- Gap: rule.py shows that T1 and T2 together miss sets of every size, e.g. {0, 14, 16, 17, 18} and the near-APs
  {0, 2, 3, 4, 6, 7, …, 18}. In both, T2 loses because it uses the worst case D(V̂) = 8 while the true D(V̂)
  is about 4–6.
- Class recursion D(A) ≤ max_j D(B̂_j) is FALSE (classrec.py: excess up to 3, even for periodic sets).
- Next: sharpen T2 by tracking D(V̂) exactly. Since D(A) = D(L) + δ and δ depends on D(V̂), aim for
  D(A) ≤ max(D(L), D(V̂)) + (explicit nonpositive terms). Alternatively take C large: the base case is then
  free (D ≤ 5|A|), and only an asymptotic segment lemma is needed.

## Session 5: the cut-rule programme, with an honest status (2026-12-02)
Induction hypothesis f(X), on sets containing 0:
- APs: f = 4 for length 1 or ≥ 4, and f = 6 for length 2 or 3 (PROVED, all h; for X = [0, m] with m ≥ 3,
  4X − X = [−m, 4m]).
- Non-APs: f = min(8, |X| + 4).

Proved rules. Each gives D(A) ≤ 8 for |A| ≥ 5 when its condition holds (code in rules.py):
- FD direct: if A meets all four residues mod 4, then D ≤ 4 + Σ_j |A ∩ (0, m_j/4]|.
- T1 (any cut): D(A) ≤ D(L) + (4 − k_g)(|V| − 1) + 4 − n_g.
- G (eligible cut, a ≤ 3g): D(A) ≤ D(L) + D(V̂) − n_g.
  - At an eligible cut L ⊆ [0, 4g), so n_g = |L| + |V ∩ [a′, 4g)|.
  - At the top cut (V = {s}), when the top gap is eligible, the rule always applies.
- G′ (a > 3g): D(A) ≤ D(L) + D(V̂) + (a − 3g) − |L|.
- Chain-top: the exact Cauchy–Davenport chain loss for each class at a cut.

Coverage status:
- An earlier run reported full coverage, but it used a WRONG f (it treated APs of length 2 or 3 as f = 4;
  their true D is 6).
- With the corrected f, the full rule set leaves 159 sets in [0, 18] uncovered, e.g. {0, 2, 6, 10, 14, 16}:
  the shape {0} ∪ (c + d·[0, m]) ∪ {top}.
- The {T1, G} subset leaves 706 uncovered, and random tests also find failures.
- So the PROOF IS NOT COMPLETE. Missing pieces:
  1. Stronger cut inequalities for "offset-AP" structures, where the top part V̂ is an AP shifted by a small
     offset relative to L.
  2. A mathematical coverage lemma: some rule applies to every non-AP A with |A| ≥ 5. So far this is only
     checked numerically, and it is currently false for this rule set.
  3. Base case: D ≤ f for |A| ≤ 4 (infinite families). Options are a hand case analysis or a
     hyperplane-arrangement enumeration of the coincidence patterns of the 16 forms 4a_i − a_j.
- Useful facts:
  - When both end cuts fail, a G-eligible cut always worked (which2.py), but that was under the wrong f.
    Redo it.
  - Top fails ⟹ the top gap is not eligible and |A ∩ [0, 4t)| ≤ 3.
  - Bottom (i = 1) fails ⟹ V̂ is not an AP and a₃ ≥ 4a₁.
- Diagnosis (uncov.py-style check on {0,2,6,10,14,16}, {0,2,6,10,14,16,17,18}, {0,2,6,9,13,16,18}):
  - The true D is 2, −1 and −4, and most cuts have δ between −2 and −10.
  - Certification fails only because f charges each part 8 (or |X| + 4) while their true D is 2–6.
- The obstruction is the INVARIANT, not the cut inequalities. A finished proof needs a sharper uniform bound
  D(X) ≤ F(X) that is small for "generic" sets, so the cut inequalities close. Candidates:
  - F = 8 − (number of "irregular" gaps);
  - F in terms of runs or 4-adic structure;
  - prove D ≤ 4 + (boundary terms) directly by a weighted injection.

## Session 6 (2026-12-02 morning)
- Overnight exhaustive data (deficit_enum.py, every A with max ≤ 37, plus 1969/2048 jobs of S = 38): no
  counterexample, and max D = 8 occurs only for |A| = 4.
  - max D by |A|: 6, 7, 8, 7, 7 for |A| = 2..6; at most 6 for |A| ≥ 7; 4 for |A| ≥ 30. These large-|A| values
    are biased toward dense sets because of the S ≤ 37 window.
  - Mac annealing (sets up to 4000): no set with |A| ≥ 5 and D ≥ 8.
- Size-dependent hypothesis F (4, 6, 7, 8, 7, 7, then 6 for |A| ≥ 7): the cut rules still leave 561 sets
  uncovered in [0, 16]. Tuning rules against data is NOT converging. Stopped.
- Runs invariant (runs.py, all B ⊆ [0, 18], h ∈ {0, 1, 2, 4, 8, ∞}):
      D_h(B) − runs_h(4B − B) ≤ 4, 5, 4, 4 for |B| = 1, 2, 3, 4, and ≤ 3 for |B| ≥ 5 (equality at APs).
  - Here runs_h counts the maximal runs of consecutive integers in (4B − B) ∩ (−h, ∞).
  - Equivalent form: |(4B − (B ∪ (B−1))) ∩ (−h, ∞)| ≥ 4|B| + |B ∩ [0, h)| − 3. This is EXACTLY the main
    conjecture restricted to A = 4B ∪ (4B+1) (both residue classes equal). So it is a reformulation of the
    hardest case, not a free lemma.
  - Generalisation to try: for A = ∪_r (4B_r + r), class r gives ∪_{r′} (4B_{r′} − B_r + r′). When the B_r are
    equal this is W + (R − r) with W = 4B − B, so the whole problem becomes "|W + T| ≥ |W| + (|T| − 1)·runs".
    Gap lengths matter for |T| ≥ 3.
- Honest status: still unproved. The missing idea is a multi-scale argument that controls how the
  translates 4B_{r′} − B_r + r′ interleave.

## Session 7 (2026-12-07)
- Where H–O use Theorem 5.1 (paper §6, Lemma 6.2 and Lemmas 6.7–6.14):
  - It is applied to A* = (X ∩ M) − u, an ARBITRARY subset of [0, n/8].
  - It is needed with positive thresholds too (their Corollary 5.3: P(A; K) ≥ 4|A| − K − ψ).
  - So no restricted (dense or structured) version suffices for Conjecture 1.3; the general lemma is needed.
- Uniform reduction (proved): if A = 4B + R (the same B in every residue class r ∈ R), every class has c-set
  W + R with W = 4B − B. So P(A) = Σ_{r∈R} |(W + R) ∩ (θ_r, ∞)| ≥ k·P(B).
  - This reduces exactly to B, with gain |W + R| − |W| ≥ runs(W) (for R ⊇ {0, 1}).
  - Constants still multiply by k unless the runs gain pays (k − 1)·C. This matches the runs invariant
    D ≤ runs + 3.
- Comparison principle (cp.py, A ⊆ [0, 15]): for every t,
      #{w ∈ 4A − A : w > t} ≥ #{w ∈ (4A − {0, 1, 2, 3}) ∪ (−A) : w > t} − C.
  - For t ≤ 0 the worst case is C = 6, which is the same content as D_h ≤ 8.
  - For t > 0 it reaches 9 on top-heavy sets ({0, 13, 14, 15}).
  - This is the discrete shadow of the trivial continuous fact 4A − A ⊇ 4A ∪ (−A). The whole difficulty is
    finding a substitute for {1, 2, 3} inside A, with injectivity across rows.
- Removing one element, peeling a class, class recursion and data-tuned cut rules all FAIL as general
  inductions (sessions 4–6).
- Status: unproved. Best open lead: an invariant combining D with the run structure of 4A − A that survives
  the non-uniform recursion ∪_{r′} (4B_{r′} − B_r + r′).
