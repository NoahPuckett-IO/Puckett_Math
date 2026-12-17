# Working notes on 3-sum-free subsets of [−1, 1]

*Noah Puckett · December 2026 · on Conjecture 8.8 of Hegarty and Ognissanti (arXiv:2611.41617)*

**In one sentence.** The outer blocks of an extremal set must be full; the bound 7/9 itself is not yet proved.

Measurable A ⊆ [−1,1] with no solution to 3x = y + z (x,y,z ∈ A, not all equal) ⇒ μ(A) ≤ 7/9.
Equality iff A = B1 or B2 up to null sets:
- B1 = ±(2/3,1) ∪ ±(1/4,11/36)
- B2 = ±(2/3,1) ∪ ±(1/9,1/6)
- Context: the [0,1] analogue is the Chung–Goldwasser conjecture (77/177), proved by Plagne–de Roton (arXiv
  1211.3341) after Matolcsi–Ruzsa (1201.0630). Both papers are in this folder (pdr.txt, mr.txt).
- The H–O paper was done with an AI model. They say 8.8 "might require arguments at least as intricate" as their
  k=4 analysis.

## Reformulation
P = A ∩ (0,1], N = −(A ∩ [−1,0)), so P, N ⊆ (0,1]. The conditions are:
- (C1) P ∩ (P+P)/3 = ∅ and (C2) N ∩ (N+N)/3 = ∅ (each is 3-sum-free in the [0,1] sense);
- (C3) P ∩ (3P+N) = ∅ and (C4) N ∩ (3N+P) = ∅ (cross terms: 3x = y − z' with mixed signs).
- Also, for every x ∈ A, A ∩ (3x − A) = ∅. In particular P ∩ 2P = ∅.
- WLOG sup P = 1 ≥ sup N (reflect, then dilate up). WLOG every point of A is a density point of A.

## Mechanisms seen in the extremisers
- B2: lower end 1/9 comes from 3p + (2/3,1) hitting P's outer part (cross C3 with N_out). Upper end 1/6 comes from
  3P_in + N_in = (4/9, 4u) staying ≤ 2/3.
- B1: cross terms vanish (3p0 + n0 = 1). Lower end 1/4 from 3t + t ≥ 1. Upper end 11/36 = (2/3 + 1/4)/3, from
  (P_out + P_in)/3.

## Numerics (cells.py: exact CP-SAT over unions of grid cells; gives valid sets, i.e. lower bounds)
- m=36: optimum 7/9, found B1. m=72: optimum 7/9, found B2. (No symmetry imposed.)

## Lemma OF (outer full) — PROVED (2026-12-01)
If A ⊇ ±(2/3,1) a.e., then μ(A ∩ [−2/3,2/3]) ≤ 1/9, with equality only for the inner parts of B1 and B2.
Setup: X = P-inner, Y = N-inner (positive copies). x0 = inf X, y0 = inf Y; WLOG x0 ≤ y0.
1. Core: (O_P − O_N)/3 = (−1/9,1/9) (full-measure sumset, PdR Lemma 8). Edge: (O+O)/3 = (4/9,2/3). Both are
   excluded from A.
2. x ∈ (1/3,1/2) ⇒ 2x ∈ O, and x + 2x = 3x is a solution. So X, Y ⊆ [1/9, 1/3].
3. (x0 + O)/3 = ((x0+2/3)/3, (x0+1)/3) is excluded. So X ⊆ [x0, 2/9 + x0/3] and Y ⊆ [y0, 2/9 + y0/3].
   MR Lemma 2 then gives μX ≤ 1/9 − x0/12 (this settles the case Y = ∅).
4. 3x + y ∉ (2/3,1) for density points x ∈ X, y ∈ Y. (Otherwise 3x = (3x+y) + (−y) with 3x+y ∈ O_P.)
   The same holds for 3y + x (using O_N).
5. Case 3x0 + y0 ≥ 1: with x0 ≤ y0 ≤ 1/3 this gives x0 + y0 ≥ 1/2, so
   μX + μY ≤ 4/9 − (2/3)(x0+y0) ≤ 1/9. Equality iff x0 = y0 = 1/4 (B1).
6. Case 3x0 + y0 < 1: then 3x0 + y0 ≤ 2/3.
   - diam Y ≤ 4/27 < 1/3, so each 3x + Y lies wholly ≤ 2/3 or wholly ≥ 1. This splits
     X = X1 (3x + y1 ≤ 2/3) ∪ X2 (3x + y0 ≥ 1), and likewise Y = Y1 ∪ Y2.
   - μX2, μY2 ≤ (σ − 1/3)/3 with σ = x0 + y0; both are empty unless σ ≥ 1/3.
   - BM: 3μX1 + μY ≤ 2/3 − 3x0 − y0, and (if Y1 ≠ ∅) 3μY1 + μX ≤ 2/3 − 3y0 − x0.
   - Summing: T ≤ 1/3 − σ + (3/4)(μX2 + μY2), which is ≤ 1/9 (equality iff σ = 2/9, i.e. B2).
   - If Y1 = ∅: T ≤ 1/27 − 4x0/9 + 2y0/9 ≤ 5/81.

## Numerics 2 (2026-12-01)
- One-sided f(a) = max μ(P), P ⊆ [a,1] 3-sum-free, sup P = 1 (fa.py, m=72):
  - f ≤ 7/18 for a ≥ 17/72 and for a ≤ 1/8;
  - f > 7/18 on [5/36, 2/9], peaking at 5/12. That band is where cross constraints are essential.
  - Formula on [4/21, 1/3]: f(a) = 5/9 − 2a/3, from the set (a, (a+2/3)/3) ∪ (2/3,1).
- Exchange curve (exchange.py, m=72): forcing outer holes h gives inner gain ≈ 0.5–0.6h, so the total drops.
  Scaled B2 gives rate 11/18. There is slack for a lossy rate-1 accounting.
- One-sided upper lemma, unconditional (lemmaU.py): μ(P ∩ [2/9 + p0/3, 1]) ≤ 1/3 for all p0 on the grid.
  PdR prove it only when ε1 + 2ε2 ≤ 1/3.
- Split test (split.py): two-sided upper parts ≤ 2/3 holds; bottoms alone can reach 5/36 > 1/9 (when the uppers
  are not full).

## Regime R1 — PROVED: p0 ≥ 1/4 and n0 ≥ s/4 (s = sup N, sup P = 1)
One-sided claim: a ≥ 1/4 and μ(P) ≥ 7/18 imply μ(P) ≤ 5/9 − 2a/3 ≤ 7/18.
- MR Lemma 3 (μ(P) ≤ 1/2 − ε/2 − a/4) gives ε ≤ 2/9 − a/2 ≤ 7/72, so ε1 + 2ε2 ≤ 2ε < 1/3.
- PdR Lemma 4 then applies: μ(P ∩ [2/9 + a/3, 1]) ≤ 1/3.
- The bottom [a, 2/9 + a/3) has length 2/9 − 2a/3.
- Total ≤ 5/9 − 2a/3 ≤ 7/18. The same holds for N after scaling by s, so μ(A) ≤ 7/9 in R1.
- Equality forces a = 1/4, ε1 = ε2 = 0 (PdR Lemma 5) and a full bottom, i.e. B1.
- Remaining: regime R2 (p0 < 1/4 or n0 < s/4) — the B2 regime, where cross constraints are essential.

## Session 2 (2026-12-01, afternoon)
- Piece-MILP relaxation (piecemilp.py) with 3 pieces per side gives 1.0: half-density pieces fool BM/Ruzsa
  bounds. The B1, B2 and other genuine sets check feasible (no invalid constraints found). Abandoned as a
  proof route. Cell relaxation (relax.py) gives 1.0 too.
- **One-sided bound F(a) — PROVED for all a ∈ [0,1/3]:** P 3-sum-free, sup P = 1, inf P = a ⇒
  μ(P) ≤ 5/9 − 2a/3.
  - a ≤ 2/15: from MR3 alone (1/2 − a/4 ≤ 5/9 − 2a/3).
  - a ≥ 2/15: if μ > 5/9 − 2a/3, MR3 gives ε < −1/9 + 5a/6, so ε1 + 2ε2 ≤ 2ε < 1/3. PdR L4 then gives
    upper ≤ 1/3 and bottom ≤ 2/9 − 2a/3, a contradiction.
  - For a ∈ [1/3, 2/3]: μ ≤ 1/3.
- **Point constraint Π_P (from 3·p0 − q with q ∈ A1_P = P∩[2/3,1]):** N avoids (A1_P ∩ (3a,1]) − 3a,
  a subset of (max(0, 2/3−3a), 1−3a] of measure ≥ 1/3 − ε_P − max(0, 3a − 2/3).
  - a ∈ [2/9,1/4): μ(N ∩ (0, 1−3a]) ≤ ε_P.
  - a ∈ [1/9,2/9): μ(N ∩ (2/3−3a, 1−3a]) ≤ ε_P (B2 at a = 1/9 has N avoiding (1/3,2/3)).
  - Symmetric Π_N for P using b = inf N with s = sup N.
- Regime a ∈ [2/9,1/4) with N ∩ (0,1−3a] = ∅: μ ≤ F(a) + F(1−3a) = 4/9 + 4a/3 < 7/9. Done in that subcase.
- Proof skeleton by (α, β) = (a, b/s):
  - α, β ≥ 1/4: R1, done.
  - α ∈ [2/9,1/4): either β ≥ 1 − 3α (done) or N has small elements (→ another regime).
  - α, β ∈ [1/9,2/9): B2 regime, needs robust Lemma OF with exact leak accounting (the hard part).
  - α or β < 1/9: small-element regime.
- **Step 0 (one-sided F on both sides), PROVED:** μ(A) ≤ F(a) + sF(b/s) ≤ 10/9 − 2(a+b)/3. So a + b ≥ 1/2 is
  done. This covers all of R1 and more. Remaining: a + b < 1/2.
- Full-outer Π-windows: N ∩ (2/3−3a, 1−3a] = ∅ and P ∩ (2s/3−3b, s−3b] = ∅ (each up to hole leaks).
  So b ∉ (2/3−3a, 1−3a] and a ∉ (2s/3−3b, s−3b]. Regimes:
  - B1-type: b > 1−3a. With a ≤ 1/4 this gives a+b ≥ 1/2 (Step 0).
  - B2-type: 3a+b ≤ 2/3 and a+3b ≤ 2s/3.
  - Mixed.
- Zone-LP (zonelp.py, point translates + BM on anchored blocks) gives 0.889 at B2: half-density again fools
  every linear measure relaxation. Fundamental: "A disjoint from a measure-scaled image of A" is satisfiable at
  density 1/2. Conclusion: exact proof must be by hand (extremal points, PdR style).
- **Inno: dilation charging.** A ∩ 2A = ∅ and A ∩ (3/2)A = ∅ map inner points in (1/3,1/2] and (4/9,2/3] into
  the outer (2/3,1] at measure factors 2 and 3/2. Mid points therefore cost outer holes at rate ≥ 1 (exactly
  1 when the images overlap). Combined with the kills from mid points:
  - m ∈ P_mid ⇒ N avoids ((α_N − m)/3, (s − m)/3), which kills N's bottom;
  - 3x − x' kills.
  Mid points are not profitable; near-optimal sets with holes have no mids (exchange.py optima).
- Plan for the B2 regime: (1) mids ≤ charged holes via dilation charging + bottom kills; (2) no-mid robust
  Lemma OF:
    3μX1 + μY ≤ (2/3 − 3a − b)⁺ + ε_P − μ(P_mid ∩ [3a+b,2/3)),
  which with (1) gives total ≤ (1+s)/2 − (a+b) − (3/4)ε + (3/4)(x2+y2) + mids.

## Own-scale structure (numerics, 2026-12-01 pm)
- midcost.py: forcing mass into ±(1/3,2/3) costs ≈ 1:1 or more. The optima are always B-shapes with one side's
  outer block rescaled (own scale).
- So measure each side against its own sup: O_P = P∩(2/3,1], O_N = N∩(2s/3,s], s = sup N ≤ 1.
- ofs.py, g(s) = best total with own-scale outers full: g(1) = 7/9, g(11/12) = 53/72, g(7/8) = 13/18.
  The loss is ≈ (1−s)/2.

## Lemma OF(s) — PROVED (own-scale outers full, any s ≤ 1)
If P ⊇ (2/3,1] and N ⊇ (2s/3,s] with sup N = s ≤ 1, then μ(A) ≤ 7/9 (equality needs s = 1).
- WLOG s ≥ 0.788: otherwise μ ≤ (77/177)(1+s) < 7/9 by Plagne–de Roton on each side.
- X = P∩(0,2/3], Y = N∩(0,2s/3]. Need T = μX + μY ≤ 4/9 − s/3.
- A. Exclusions:
  - 2x, (O+O)/3 and (x0+O_P)/3 give X ⊆ [x0, (x0+2/3)/3] ⊆ (0,1/3]; likewise Y ⊆ [y0, (y0+2s/3)/3] ⊆ (0,s/3].
  - 3x + O_N must miss O_P, so x0 ≥ τ_P := 1/3 − 2s/9 (the other branch, x ≤ (2/3−s)/3, is negative).
  - 3y + O_P must miss O_N, so y0 ≥ τ_N := (s − 2/3)/3. (Equivalent to the core (O_P−O_N)/3.)
  - μX ≤ 2/9 − 2x0/3 and μY ≤ 2s/9 − 2y0/3.
- B. diam Y < 1/3 and diam X ≤ 4s/27 < s/3, so each 3x+Y lies ≤2/3 or ≥1, and each 3y+X lies ≤2s/3 or ≥s.
  Split X = X1 ∪ X2 and Y = Y1 ∪ Y2:
  - 3μX1 + μY ≤ 2/3 − 3x0 − y0 (if X1 ≠ ∅); 3μY1 + μX ≤ 2s/3 − 3y0 − x0 (if Y1 ≠ ∅);
  - μX2 ≤ (σ − 1/3)⁺/3 and μY2 ≤ (σ − s/3)⁺/3, where σ = x0 + y0 ≥ (1+s)/9.
- C. Cases:
  - all-high: 4σ ≥ 1+s gives T ≤ (1+s)/18, OK iff 7s ≤ 7.
  - both-low: T ≤ (1+s)/6 − σ + (3/4)(μX2 + μY2), which gives max((1+s)/18, (1−s)/6) or less.
  - X1 ≠ ∅, Y1 = ∅: T ≤ 2/9 − x0 − y0/3 + (2/3)μY + μX2, giving 94s ≤ 114 or 35s ≤ 39.
  - X1 = ∅, Y1 ≠ ∅: T ≤ s/9 − 2/27 + (2/9)x0 − (4/9)y0 ≤ s/9, OK iff s ≤ 1.
  - X or Y empty: MR Lemma 2.
- Remaining for the full theorem: holes in the own-scale outers (robust version). The plan is a low-dimensional
  structural LP (parameters x0, y0, x2, s, ε_P, ε_N and piece measures) with leak-aware inequalities.

## Lemma 0 (no low elements) — PROVED
If one side has no element ≤ (its scale)/3, e.g. inf P > 1/3, then that side has measure ≤ 1/3 (one-sided bound for
a ∈ [1/3, 2/3]), the other side has ≤ (77/177)·s (Plagne–de Roton), and the total is ≤ 1/3 + 0.4350 = 0.768 < 7/9.
So the robust programme may assume x0 ≤ t/3 on both sides.

## Hand-proof plan for the holes case (math-first, 2026-12-01 evening)
Robust MILP (robust2.py) reached 0.833–0.857 using only hand-proven inequality families, validated on 8 genuine sets.
It is used only as a checker from now on.

Step 1 — Lemma U, unconditional: μ(side ∩ [ℓ, t]) ≤ t/3.
- PdR L4 covers ε1 + 2ε2 ≤ 1/3.
- Ruzsa on T covers ε ≥ 5/27.
- Gap: ε2 ∈ (4/27, 5/27), ε1 < 1/27.

Step 2 — Bottoms: T_bot ≤ 4/9 − s/3 + d_P + d_N, with d = upper-part deficits. Tools:
- mid-kill: m ∈ U_P ∩ (ℓ_P, 2/3] makes N avoid ((2s/3+e1_N−m)/3, (s−m)/3) up to holes;
- B2-BM against U_P ∩ [3x0+y0, 1];
- shift fact: P ∩ (N + 3a) = ∅ and P ∩ (N − 3b) = ∅ (from x = a, b). B2: P avoids N ± 1/3 = (1/3, 2/3).

### Step 1 progress (by hand)
In PdR Lemma 4, the condition ε1 + 2ε2 ≤ 1/3 is used ONLY in (7)–(8), the bound on A_{2/3} = A ∩ [4/9+2ε1/3, 2/3].
- The bounds A_{4/9} ≤ ε2/3 (c1(n) trick), A_{1/3} ≤ ε2/3, and the B_{1/3}/C_{1/3} estimates (13)–(14) need no
  condition.
- If ε1 + 2ε2 > 1/3, the Ruzsa minimum in (7) is μA1 = 1/3 − ε, which gives A_{2/3} ≤ ε2 + ε1/3 − 1/9.
- Summing the bands (case ε1 ≤ 2a/3): μ(upper) ≤ 2/9 + (2/3)ε2 + ε1/6, which is ≤ 1/3 iff ε2 ≤ 1/6 − ε1/4.
- Ruzsa on T: μ(upper) ≤ 1/3 iff ε ≥ 5/27 − 2a/9 (branch A) and ε ≥ 4/27 − a/9 (branch B).
- Remaining sliver: ε1 ≈ 0, ε ∈ (1/6, 5/27); excess ≤ 1/81.
  - Plan: use 2·(P∩[ℓ,1/3]) ⊆ [4/9+2a/3, 2/3], which is excluded from P.
  - The dilation images (3/2)·A_{2/3} and 2·A_{4/9} must both sit in the holes H (|H| = ε).
  - When those images overlap, 3x' = x + 5x/4 with x' = 3x/4 forces the extra holes 5x/4.

### KEY REDUCTION (by hand) — holes absorbed by Lemma U
Notation: B_P = P∩[a, ℓ_P], U_P = P∩(ℓ_P, 1] (upper), r_P = sup B_P; same for N (scale s).
X1 = B_P ∩ [a, (1 − r_N)/3], X2 = B_P∖X1; Y1 = B_N ∩ [b, (s − r_P)/3], Y2 = B_N∖Y1.
- (I)  3X1 + B_N ⊆ [3a+b, 1] avoids P (p' = 3p + n). BM (a, b in the closures):
       3μX1 + μB_N ≤ 1 − 3a − b − μU_P + λ_P, with λ_P = μ(U_P ∩ [ℓ_P, 3a+b)).
- (II) symmetric: 3μY1 + μB_P ≤ s − 3b − a − μU_N + λ_N.
- Adding:
      μ(A) ≤ (3/4)(μU_P + μU_N) + (1+s)/4 − (a+b) + E,   E = (λ_P+λ_N)/4 + (3/4)(μX2+μY2).
- With Lemma U (μU_P ≤ 1/3, μU_N ≤ s/3): μ(A) ≤ (1+s)/2 − (a+b) + E.
  - At s = 1 this is ≤ 7/9 iff a + b ≥ 2/9 + E.
  - B2: a = b = 1/9, E = 0, equality.
- Holes in the outer blocks never appear: they are paid for inside Lemma U.

Remaining pieces:
- (a) Lemma U sliver.
- (b) Bound E (λ: upper mass below 3a+b; X2/Y2: bottom parts too high for the sumset to stay ≤ 1).
- (c) The regime a + b < 2/9 (small elements): needs Π-type kills (U_P − 3a avoids N) together with
  the upper-structure (PdR zones).

## Robust programme robust2.py — constraint families and their proofs
Basic fact used everywhere: for x, y ∈ A (density points, or limits of them) the points (x+y)/3 and 3x − y are not in A.
For sets X, Y ⊆ A, the images (X+Y)/3 and 3X−Y are disjoint from A up to null sets.
- So if an image T lies in an interval H: μ(A∩H) + μ(T) ≤ |H|.
- μ(T) is bounded below by translation/dilation (one set a point) or by BM/Ruzsa (both sets nonempty).
- Pieces per side (scale t; P: t = 1, sup P = 1; N: t = s = sup N): bottom [x0, r] ⊆ [x0, ℓ] with ℓ = (x0+2t/3)/3,
  leak (ℓ, t/3], bands Z1 = (t/3, 4t/9], Z2 = (4t/9, t/2], Z3 = (t/2, 2t/3], outer (2t/3, t] with left gap e1.
  Holes are split as ha/hb/hc over (2t/3, 3t/4], (3t/4, 8t/9], (8t/9, t].
- WLOG: s ≥ 0.788 (else each side ≤ 77/177 of its scale); x0 ≤ t/3 on both sides (Lemma 0).

Families:
- LEN/MR2: bot ≤ r − x0, bot ≤ (2r − x0)/4 (MR Lemma 2 applied to the bottom).
- LEAK: (x0 + O)/3 lies in (ℓ, (x0+t)/3), so μ(leak) ≤ ε/3.
- DIL: A ∩ 2A = ∅ (x, 2x: 3x = x + 2x) and A ∩ (3/2)A = ∅ (x, 3x/2: 3x = 3x/2 + 3x/2), applied to the bands.
- EDGE (Ruzsa): (O+O)/3 ⊆ [4t/9, 2t/3] with μ ≥ min(μO, (μO + diam O)/3), and diam O = t/3 − e1.
- MR3 and F (one-sided, scaled), PdR Lemma 4 (when e1 + 2e2 ≤ t/3), and the unconditional Ruzsa-T bound
  μ(U) ≤ max(t/2 − ℓ/3 − ε/2, t/2 − ℓ/4 − 3ε/4).
- PI-BM: O_A − 3·bot_A avoids A ∪ (−A) on the appropriate signs (Ruzsa/BM lower bound, diameters r − x0, t/3 − e1).
- B2-BM (key reduction (I)/(II)): 3·X1 + bot_B ⊆ [3x0_A + x0_B, t_A] avoids A, with every A-piece inside the hull
  counted.
- MIDKILL: a point m of a leak or band zone of A makes B avoid ((2t_B/3+e1_B−m)/3, (t_B−m)/3) up to ε_B/3.
- TRANSLATES (points x0, r of each side): 3p + W_B, O_A − 3p, (O_B − p)/3 and (p + O_A)/3 avoid A.
- SIGNED family (points ±x0): (sp+W)/3, 3sp−W, 3W−sp avoid A for every piece W of either side.
  - This includes A ∩ A/3 = ∅ when x0 → 0.
- BOOT: inner parts ≤ (2/3)κ*, with κ* the sup ratio (bootstrapped).
Validation: every in-scope genuine set from CP-SAT (B1, B2, rescaled optima, …) is feasible at its exact measure.

## Multiscale bootstrap (BOOT2) — PROVED family (2026-12-01 night)
Define κ* = sup μ(A)/max(sup A, −inf A) over bounded measurable 3-sum-free A with μ(A) > 0.
- κ* is finite (≤ 2·77/177 by PdR on each side) and dilation-invariant (3x = y + z is homogeneous).
- Window lemma: for any u, v ≥ 0, W = A ∩ [−v, u] is 3-sum-free, so μ(W) ≤ κ*·max(u, v). Each side of W
  also obeys the one-sided bounds scaled to u: MR3 (≤ u/2 − x0/4) and PdR (≤ (77/177)u).
- robust3.py adds this for all band breakpoints u ∈ {r, t/3, 4t/9, t/2, 2t/3, t} of each side (36 windows).
- Closing argument: let φ(K) = MILP max with K in place of κ*. φ is nondecreasing in K, and every A has
  μ(A) ≤ φ(κ*), so κ* ≤ φ(κ*). If φ(K_{i+1}) < K_i on a grid 7/9 = K_0 < … < K_n = 0.8701, and φ(K) < K just
  above 7/9, then κ* ≤ 7/9.
- Why it works: the stuck x0 = 0 configuration (max 5/6) packs inner mass at every scale. The window
  [−4/9, 4/9] then holds 0.389 > (5/6)(4/9) = 0.370.
- Validated: B1, B2, rescaled optima and six genuine small-element sets (1/72 grid, inf ≤ 1/12) are all feasible.
- RESULT (robust3, 20 min each): K = 5/6 → max 0.8325 (≈ K, so the bootstrap only binds, it does not
  contract); K = 7/9 → max 0.8333 at a = b = 1/18, uppers = 1/3 each, bottoms 1/12 each. φ(K) < K fails.

## Diagnosis: the ceiling of piece relaxations (2026-12-01 night)
- The K = 7/9 maximiser is not realisable. P's outer is (2/3,3/4] ∪ (8/9,1], with all holes in (3/4,8/9].
  - DIL forces z3 ⊆ (1/2, 16/27].
  - (O_a + O_c)/3 fills (14/27, 7/12], which leaves 0.028 of room < z3 = 0.046.
  - The model misses this because each piece is a mass with a hull but no location inside it.
- Refining into fixed cells does not help: with fixed hulls Ruzsa degrades to BM, and cell densities
  d_i + d_j + 3d_k ≤ 3 admit d ≡ 1/2 (the half-density barrier, relax.py → 1.0).
- The exact finite object is the 0/1 "fuzzy" problem: S ⊆ [−n,n) with no i, j, k ∈ S and 3k−1 ≤ i+j ≤ 3k+2.
  - Full-density cells of any A give such an S, so μ(A) ≤ limsup max|S|/n (Lebesgue density).
  - This is exactly cells.py: optimum 7/9 at n = 36, 72.
  - But no finite computation bounds the limsup, and M(kn)/kn ≥ M(n)/n only goes the wrong way.
- Conclusion: computation cannot finish the small a+b regime. It needs a hand argument, PdR-style recursion
  on the bottom window W = A ∩ [−r_N, r_P] plus cross kills, proving μ(W) ≤ 1/9 + (gain from upper deficits)
  when a + b < 2/9.
- True maxima there are far lower: 1/72-grid optima are 0.51–0.58 for inf ≤ 1/12 (vsets3_72.json). So the
  hand lemma has slack except near a + b = 2/9.
