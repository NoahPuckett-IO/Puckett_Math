# Draft: σ(G) ≥ k² suffices for star decompositions

*Noah Puckett · December 2026 · earlier draft of the proof of Lee's Question (i)*

**In one sentence.** The first version of the argument, kept for the record; the finished proof is in PROOF.md.

## Notation
- G = K_{n_1,…,n_r} with n_1 ≥ … ≥ n_r and N = Σ n_i. Degrees d_i = N − n_i, so d_1 ≤ d_2 ≤ ….
- σ = d_1 + d_2 ≥ k². F = k² − k.
- S = {ak + b(k+1)}. Then [F, ∞) ⊆ S, and for x < F: x ∈ S ⇔ (x mod k) ≤ ⌊x/k⌋.
- Lemma 3.1 (paper): G is decomposable ⇔ G has an orientation with every out-degree in S.
- Problem(H, c): every vertex of H already has c out-edges; orient H so that each out-degree plus c lies in S.

## Proven reductions (uniform in k)
- **L1.** n_1 ≥ F ⇒ decomposable. Start from the edgeless G[V_1], then add the other vertices one at a time; each
  has ≥ n_1 ≥ F earlier neighbours, and that number lies in S.
- **L2.** d_1 ≥ 2F ⇒ decomposable. A balanced orientation gives out-degrees ⌊d/2⌋ or ⌈d/2⌉, both ≥ F.
- **L3.** r ≥ F + 1 ⇒ decomposable. Take a transversal clique (K_r with r ≥ 2k is decomposable, paper Thm 4.1),
  then add the remaining vertices; each has ≥ r − 1 ≥ F earlier neighbours.
- **Hakimi (1965).** An orientation with out-degrees t exists ⇔ Σ t = |E| and Σ_{v∈X} t(v) ≥ e(G[X]) for all X.
- **Lemma B (windows).** Suppose |t(v) − d(v)/2| ≤ w, Σ t = |E|, and e(Y,Yᶜ) ≥ 2w·min(|Y|,|Yᶜ|) for all Y.
  Then the orientation exists.
- **Expansion (numerically verified; PROOF NEEDED).** In a complete multipartite H with minimum degree δ,
  e(Y,Yᶜ) ≥ (δ/2)·min(|Y|,|Yᶜ|). Equality holds at K_{2,2}.
- **L4 (dense, any offset c).** If δ(H) ≥ 4k, then Problem(H, c) is solvable.
  - Windows of radius k around D/2 contain S − c values. In S-coordinates T = D/2 + c ≥ 2k, so each window
    contains a pair jk, jk+1.
  - Unit steps then make Σ t = |E| achievable. (Write out the sumset argument.)
  - Expansion gives h ≥ δ/2 ≥ 2k = 2w.
- Hence d_1 ≥ 4k ⇒ done. **Residual: d_1 < 4k**, i.e. R = V∖V_1 has fewer than 4k vertices.

## Residual analysis
σ ≥ k² ⇔ 2d_1 + n_1 − n_2 ≥ k².
- **Case d_1 ≤ k−1.** V_1 vertices have degree < k, so they must be sinks. Every R-vertex has offset n_1.
  - σ gives n_1 ≥ k² − 2d_1 + n_2 ≥ k² − 2k + 2.
  - S ∩ [k²−2k, ∞) misses only F − 1. So the condition is: orient R with **no out-degree equal to q := F − 1 − n_1**.
  - σ gives q ≤ (d_1 − n_2) − 2 + (d_1 − k + 1) ≤ δ(R) − 2.
  - NEED LEMMA O: a complete multipartite R with δ(R) ≥ q + 2 has an orientation avoiding out-degree q.
  - Tightness: K_{k²−k−1, k−2, 1} has R = K_{k−2,1}, q = 0, δ(R) = 1 = q + 1. It fails, as it should.
- **Case k ≤ d_1 < 4k.** V_1 vertices may also have out-degree k, k+1, … ≤ d_1. They send edges to chosen
  R-vertices, lowering those vertices' offsets. Then n_1 ≥ k² − 2d_1 + n_2 > k² − 8k, and the forbidden totals
  below F are F−1; F−k−1, F−k−2; … (sparse). TODO.

## Computation
- k=4: complete. All 28,140 reduced cases decompose (exact CP-SAT on 4,717 plus constructive checks).
- k=5: recursive peeling plus Hakimi census running (rec5.log).

## PROVEN 2026-12-01
**Expansion lemma.** Let H be complete multipartite with minimum degree δ, and let A = |Y| ≤ B = |Yᶜ|. Then
e(Y,Yᶜ) ≥ Aδ/2.
Notation: a_i = |Y∩P_i|, b_i = |Yᶜ∩P_i|, m = max(a_i+b_i), δ = A+B−m, and e = AB − Σ a_i b_i.
- **(i) A ≤ δ/2 + 1.** e = Σ_{v∈Y}(d(v) − |N(v)∩Y|) ≥ Aδ − A(A−1) ≥ Aδ/2.
- **(ii) m ≤ 2A.** a_i b_i ≤ (a_i+b_i)²/4 ≤ m(a_i+b_i)/4, so Σ a_i b_i ≤ m(A+B)/4 ≤ A(B−A+m)/2.
  The last step is equivalent to (B−A)(2A−m) ≥ 0.
- **(iii) A > δ/2 and m > 2A.** Then m > δ, so m > M/2. Let part 1 be the largest; a = a_1 ≤ A < m/2 < b = b_1.
  - Set A' = A−a and B' = B−b. Then Σ a_i b_i ≤ ab + A'B'.
  - 2·[A(B−A+m)/2 − ab − A'B'] = a(B'−A') + A'(2b−A'−B').
  - This is ≥ 0: if B' ≥ A', use 2b > m > δ ≥ A'+B'. Otherwise use a ≤ b and b ≥ A'.

**L4.** If δ(H) ≥ 4k, then Problem(H, c) is solvable for every c ≥ 0.
- Each vertex v picks a "low pair" {jk, jk+1} ⊂ [T_v−k, T_v] and a "high pair" ⊂ [T_v, T_v+k] in S-coordinates,
  where T_v = D_v/2 + c ≥ 2k. These exist because S has gaps ≤ k−1 above k, and j ≥ 1.
- Chains of switching vertices low→high move the base sum by h_v − l_v ≤ 2k < |V|. With ±1 unit moves, every
  integer in [Σl, Σh] ∋ |E| is reachable.
- Hakimi plus |Σ_Y δ| ≤ k·min(|Y|,|Yᶜ|) ≤ e(Y,Yᶜ)/2, by expansion with δ/2 ≥ 2k.

**Lemma O.** A complete multipartite R with δ(R) ≥ q+2 has an orientation with no out-degree equal to q.
- q = 0: R is connected and |E| ≥ |V|. Orient a spanning unicyclic subgraph (cycle cyclically, tree edges toward
  it); then every vertex has out-degree ≥ 1.
- m_1 ≥ q+1 (q ≥ 1): order V(P_1) first, then the rest. P_1 vertices get 0 and all others ≥ m_1 ≥ q+1.
- δ ≥ 6: Bradshaw–Chen–Ma–Mohar–Wu (Combinatorica 2024): |F(v)| = 1 < ⌊d(v)/3⌋.
- Otherwise q ≥ 1, m_1 ≤ q, δ ≤ 5, so M ≤ 8: exhaustive check (lemmaO.py, M ≤ 12: 1,176 cases, all OK).

**Case A (d_1 ≤ k−1)** is solved for all k, via sinks, the single forbidden value q = F−1−n_1, q ≤ δ(R)−2, and
Lemma O.

## Case B (k ≤ d_1 ≤ 4k−1): construction and Hakimi verification (2026-12-01)
Targets: μ vertices of V_1 get out-degree k, the other n_1−μ get 0. Each R-vertex w gets T_w ∈ S. We need
Σ T_w = n_1 d_1 + e(R) − kμ.

Hakimi on G: for X = X_1 ∪ X_R the condition is linear in |X_1| with a convex kink, so it suffices to check
|X_1| ∈ {0, n_1−μ, n_1}.
Write η = kμ/d_1 and T_w = n_1 − η + u_w, so Σ u = e(R). The conditions become, for all X ⊆ R:
- (C0) Σ_X (n_1−η+u_w) ≥ e(X). Holds if n_1 − η − k ≥ d_1.
- (C1) Σ_X u_w ≥ e(X) − (μ−η)|X|.
- (C2) Σ_X u_w ≥ e(X) − η(d_1−|X|).

Take u_w within k of D_w/2 (balanced on R, windows). Then Σ_X u_w ≥ e(X) + e(X,R∖X)/2 − k·min(|X|, d_1−|X|).
So (C1) and (C2) hold whenever **η ≥ k and μ−η ≥ k**, with NO expansion needed in R.
- Requirements: μ ≥ max(d_1, k·d_1/(d_1−k)), μ ≤ n_1, and η ≤ n_1−d_1−k. Here n_1 ≥ k²−2d_1+n_2 by σ.
- d_1 ≥ 2k: μ = d_1 and η = k. Needs n_1 ≥ ~6k, i.e. k ≥ 14 asymptotically.
- d_1 = k+j with 2 ≤ j < k: μ ≈ k + k²/j. For j=2 this needs k ≥ ~12.
- Exact sum: R-vertices have unit pairs (d_1 ≥ k consecutive sums), and μ → μ±1 shifts the target by k ≤ d_1, so
  the exact total is reachable. RE-CHECK the slack with μ±1.
- d_1 ∈ {k, k+1}: a single star of size d_1 covers all of R, and d_1 ∈ S. So s vertices of V_1 can be full
  sources, giving a uniform offset c = n_1 − s for any s.
  - Choose c ∈ [k²−2k, F−1]. The only forbidden internal out-degree is q = F−1−c, handled by Lemma O or by an
    orientation missing q.
  - Edge case d_1 = k+1, n_1 = k²−2k−1 (n_2 = 1, R = K_{k+1}): 3 forbidden values. Use BCMMW for k ≥ 12;
    check small k.
- **Small k** (where the analytic constants fail, ~k ≤ 13): needs a computational check of the residual
  configurations (d_1 < 4k). Enumeration is heavy for k ≥ 10, so optimised code or tighter constants are needed.
