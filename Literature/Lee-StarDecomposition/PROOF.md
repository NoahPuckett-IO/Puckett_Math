# σ(G) ≥ k² is enough for a {K₁,ₖ, K₁,ₖ₊₁}-decomposition of a complete multipartite graph

*Noah Puckett · December 2026 · an answer to Question (i) of J. Lee, arXiv:2611.24973*

**In one sentence.** Every complete multipartite graph with σ(G) ≥ k² splits into stars with k and k+1 edges, and k² cannot be lowered.

**Theorem.** Let k ≥ 3, and let G be a complete multipartite graph with σ(G) = min_{uv∈E}(d(u)+d(v)) ≥ k².
Then G has a {K_{1,k}, K_{1,k+1}}-decomposition. The bound is sharp: K_{k²−k−1, k−2, 1} has σ = k²−1 and no
decomposition [Lee, Prop. 4.6].
- k = 3 is Lee's Theorem 4.5.
- Below, k ≥ 4. The argument is analytic for k ≥ 9 (§§1–6'; the inequalities of §6/§6' are finite parameter
  checks for 9 ≤ k ≤ 60, analytic beyond). For 4 ≤ k ≤ 8 it leaves 21,827 explicitly enumerated graphs, all
  decided exactly (Section 7).

## 0. Setup
- Write G = K_{n_1,…,n_r} with n_1 ≥ … ≥ n_r, N = Σ n_i, and d_i = N − n_i. Then σ = d_1 + d_2.
- Let V_1 be the largest part and R = V ∖ V_1, so |R| = d_1. Inside R, a vertex of part i has degree D_i = d_1 − n_i.
- Let F = k² − k and S = {ak + b(k+1) : a, b ≥ 0}. Since gcd(k, k+1) = 1, S ⊇ [F, ∞) (the Frobenius number is
  F − 1).
- For x < F: x ∈ S ⇔ (x mod k) ≤ ⌊x/k⌋. Equivalently, S ∩ [0,F) is the union of the blocks [jk, jk+j],
  0 ≤ j ≤ k−2.
- **Orientation criterion** [Lee, Lemma 3.1]: G is decomposable ⇔ G has an orientation with every out-degree in S.
- **Hakimi's theorem** [Hakimi 1965]: an orientation with out-degrees t(v) exists ⇔ Σ_v t(v) = |E| and
  Σ_{v∈X} t(v) ≥ e(G[X]) for every X ⊆ V.

## 1. Big largest part
**L1.** If n_1 ≥ F, then G is decomposable.
- Orient all edges inside V(G) ∖ V_1 by any vertex order u_1, u_2, …, with each u_j pointing to its earlier
  neighbours and to all of V_1. Vertices of V_1 are sinks.
- Each u_j's out-degree is ≥ n_1 ≥ F, so it lies in S. (This is Lee's extension argument with H = G[V_1].)

## 2. Expansion of complete multipartite graphs
**Lemma 2.** Let H be complete multipartite with minimum degree δ. For every Y ⊆ V(H),
e(Y, Yᶜ) ≥ (δ/2)·min(|Y|, |Yᶜ|).

*Proof.* Let A = |Y| ≤ B = |Yᶜ|, a_i = |Y ∩ P_i|, b_i = |Yᶜ ∩ P_i|, and m = max_i(a_i + b_i). Then δ = A + B − m
and e := e(Y,Yᶜ) = AB − Σ a_i b_i. We show e ≥ Aδ/2, i.e. Σ a_i b_i ≤ A(B − A + m)/2.
- (i) A ≤ δ/2 + 1: e = Σ_{v∈Y}(d(v) − |N(v)∩Y|) ≥ Aδ − A(A−1) ≥ Aδ/2.
- (ii) m ≤ 2A: a_i b_i ≤ (a_i+b_i)²/4 ≤ m(a_i+b_i)/4, so Σ a_i b_i ≤ m(A+B)/4. This is ≤ A(B−A+m)/2 because
  the difference is (B−A)(2A−m)/4 ≥ 0.
- (iii) A > δ/2 and m > 2A: then m > δ, so the largest part P_1 has m_1 = m > M/2.
  - Let a = a_1 and b = b_1. Then a ≤ A < m/2 < b.
  - With A' = A − a and B' = B − b: Σ a_i b_i ≤ ab + A'B'.
  - 2[A(B−A+m)/2 − ab − A'B'] = a(B'−A') + A'(2b − A' − B').
  - If B' ≥ A': both terms are ≥ 0, since 2b > m > δ ≥ A' + B'.
  - Otherwise: a ≤ b gives a(B'−A') + A'(2b−A'−B') ≥ b(B'−A') + A'(2b−A'−B') = (b − A')(A'+B') ≥ 0, since
    b > m/2 > A ≥ A'. ∎

## 3. Dense case
**L3.** Let H be complete multipartite with δ(H) ≥ 4k+4 and let c ≥ 0 be an integer. Then H has an orientation with
out-degree(v) + c ∈ S for every v. In particular (c = 0), d_1 ≥ 4k+4 ⇒ G is decomposable.

*Proof.*
- Let D_v = d_H(v) and C_v = D_v/2 + c ≥ 2k.
- Let ℓ_v be the largest multiple of k that is ≤ C_v, and h_v = ℓ_v + k. Then ℓ_v ≥ k, so ℓ_v, ℓ_v+1, h_v, h_v+1 ∈ S,
  and all lie within k+1 of C_v. Translating back by c gives targets within k+1 of D_v/2, inside [0, D_v].
- **Exact sum.** For H' ⊆ V(H) (the vertices using the h-option), the reachable totals form an integer interval of
  length |V(H)| ≥ 4k + 1. Moving one vertex into H' shifts it by exactly k. So every integer in
  [Σℓ_v, Σh_v] ∋ Σ C_v is reachable; pick targets t_v with Σ t_v = |E(H)|.
- Hakimi: Σ_X t_v − e(X) = e(X, Xᶜ)/2 + Σ_X(t_v − D_v/2). Also |Σ_X(t_v − D_v/2)| ≤ (k+1)·min(|X|, |Xᶜ|),
  because the deviations sum to 0. Lemma 2 gives e(X,Xᶜ)/2 ≥ (δ/4)·min(|X|,|Xᶜ|) ≥ (k+1)·min(|X|,|Xᶜ|). ∎

## 4. Case A: d_1 ≤ k − 1
- V_1-vertices have degree < k, so they must be sinks. Every R-vertex then has offset n_1.
- σ ≥ k² gives n_1 ≥ k² − 2d_1 + n_2 ≥ k² − 2k + 2 + n_2 − 1. In [k²−2k, ∞) the only non-element of S is F − 1.
- By L1 we may assume n_1 ≤ F − 1. So we need an orientation of R with no out-degree equal to q := F − 1 − n_1 ≥ 0.
- σ also gives q ≤ 2d_1 − n_2 − k − 1 ≤ δ(R) − 2, where δ(R) = d_1 − n_2. In particular R has ≥ 2 parts. Apply
  Lemma O.

**Lemma O.** A complete multipartite R with δ(R) ≥ q + 2 has an orientation with no out-degree equal to q.
- q = 0: R is connected and |E| ≥ δ|V|/2 ≥ |V|. Orient a spanning unicyclic subgraph cyclically on the cycle and
  toward the cycle elsewhere; orient the remaining edges arbitrarily. Every out-degree is ≥ 1.
- q ≥ 1 and m_1 ≥ q+1: order the largest part first. Its vertices have out-degree 0; every other vertex has ≥ m_1.
- q ≥ 1, m_1 ≤ q, δ ≥ 6: by Bradshaw–Chen–Ma–Mohar–Wu (Combinatorica 2024), forbidden lists with
  |F(v)| < ⌊d(v)/3⌋ are avoidable, and here |F(v)| = 1.
- Remaining: q ≤ 3 and |V(R)| = m_1 + δ ≤ 8. Checked exhaustively (lemmaO.py: all complete multipartite graphs on
  ≤ 12 vertices, all q ≤ δ−2). ∎

## 5. Case d_1 ∈ {k, k+1}
- Here d_1 ∈ S, so any V_1-vertex may be a full source (out-degree d_1) or a sink. With s sources, every R-vertex
  gets offset c = n_1 − s, for any 0 ≤ c ≤ n_1.
- **d_1 = k.** σ gives n_1 ≥ k² − 2k + 1. Take c = k² − 2k; the only forbidden internal out-degree is k−1. R has k
  vertices, and an orientation of R with all out-degrees ≤ k−2 exists by Hakimi's upper form, since
  e(Y) ≤ |Y|(|Y|−1)/2 ≤ (k−2)|Y|.
- **d_1 = k+1.**
  - If n_1 ≥ k² − 2k: same choice, c = k² − 2k. Out-degree ≤ k−2 for all vertices is possible on k+1 vertices
    when k ≥ 4.
  - Otherwise n_1 = k² − 2k − 1 and n_2 = 1, so R = K_{k+1}. Take c = n_1. The forbidden out-degrees are 0 and k;
    a near-regular tournament on k+1 vertices avoids both.

## 6. Case B: k+2 ≤ d_1 ≤ 4k+3
**Construction.** Choose α ∈ S ∩ [k, d_1) and an integer μ ∈ [0, n_1].
- μ vertices of V_1 get target α; the rest get 0.
- Each w ∈ R gets a target T_w ∈ S near C_w := n_1 − η + D_w/2, where η = αμ/d_1.

**Hakimi check.** For X = X_1 ∪ X_R, the inequality is piecewise linear and convex in |X_1|, so it suffices to
check |X_1| ∈ {0, n_1−μ, n_1}. Writing T_w = n_1 − η + u_w with Σ u_w = e(R), these reduce to
- Σ_{X_R} u_w ≥ e(X_R) − (μ−η)|X_R|, and
- Σ_{X_R} u_w ≥ e(X_R) − η(d_1 − |X_R|).

With targets within k+1 of the centres, Σ_{X_R} u_w ≥ e(X_R) + e(X_R, R∖X_R)/2 − (k+1)·min(|X_R|, d_1−|X_R|).
So both hold whenever η ≥ k+1 and μ − η ≥ k+1. The |X_1| = 0 case follows from C_w ≥ 2k.

**Exact sum.** The same ℓ/h construction as in L3, with |R| = d_1 ≥ k+2 > k, reaches the total
n_1 d_1 + e(R) − αμ exactly.

**Sufficient numerical conditions:** η ≥ k+1, μ − η ≥ k+1, n_1 − η ≥ 2k, μ ≤ n_1.
- For k ≥ 13 they hold with α = k and μ = ⌈(k+1)·max(d_1/k, d_1/(d_1−k))⌉, for every
  n_1 ≥ k² − 2d_1 + 1. (Concavity in j = d_1 − k reduces this to the endpoints j = 2, k, 3k−1.)
- For 4 ≤ k ≤ 60, caseB.py checks the conditions directly for every (d_1, n_1) with k+2 ≤ d_1 ≤ 4k+3. There are
  no failures for k ≥ 12.
- Analytically, for k ≥ 13 and d_1 ≥ 2k: μ = ⌈(k+1)d_1/k⌉ ≤ 4k+8 ≤ k²−8k−5 ≤ n_1, η ≤ k+2, and
  n_1 − η ≥ 2k.

## 6'. Case B, refined (v3) — supersedes the numerical conditions of §6 for small k
Same construction as §6 (μ vertices of V_1 at α ∈ S ∩ [k, d_1), the rest at 0; η = αμ/d_1; R-targets
T_w ∈ {ℓ_w, ℓ_w+1, h_w, h_w+1} around C_w = n_1 − η + D_w/2 with ℓ_w = k⌊C_w/k⌋, h_w = ℓ_w + k). μ = 0 is allowed.
- **Targets lie in S** as soon as C_w ≥ k (then ℓ_w = jk with j ≥ 1, so jk, jk+1, (j+1)k, (j+1)k+1 ∈ S). Since
  D_w ≥ d_1 − n_2, it suffices that **n_1 − η + (d_1 − n_2)/2 ≥ k**. (§6 asked for n_1 − η ≥ 2k, which is wasteful.)
  Deviations T_w − C_w lie in (−k, k+1].
- **Exact sum**: as in §3; totals Σℓ + k·s + j (0 ≤ s ≤ d_1, 0 ≤ j ≤ d_1) cover [Σℓ, Σh] since d_1 ≥ k − 1.
- **Hakimi.** For X = X_1 ∪ X_R (|X_R| = x), the worst X_1 is either the n_1 − μ zero-vertices or all of V_1
  (a V_1-vertex v contributes t_v − x). Writing T_w = n_1 − η + D_w/2 + dev_w (Σ dev = 0, |dev| ≤ k+1):
  - zeros: need (μ−η)x + e(X_R, R∖X_R)/2 + Σ_{X_R} dev ≥ 0;
  - all of V_1: need η(d_1 − x) + e(X_R, R∖X_R)/2 + Σ_{X_R} dev ≥ 0.
  - Lemma 2 applied to R (min degree δ_R = d_1 − n_2): e(X_R, R∖X_R)/2 ≥ (δ_R/4)·min(x, d_1−x), and
    Σ_{X_R} dev ≥ −(k+1)·min(x, d_1−x). With **β := max(0, k+1 − (d_1−n_2)/4)**, both hold when
    **η ≥ β and μ − η ≥ β**.
- **Conditions (v3)**, for each (k, d_1, n_1, n_2): some α ∈ S ∩ [k, d_1) and integer 0 ≤ μ ≤ n_1 with η ≥ β,
  μ − η ≥ β and n_1 − η + (d_1 − n_2)/2 ≥ k (μ = 0 allowed iff β = 0). Code: caseB3.py ok3.
- **Result** (caseB3.py): over k+2 ≤ d_1 ≤ 4k+3, every admissible (n_1, n_2) satisfies v3 for **all 9 ≤ k ≤ 12**
  (and §6 covers k ≥ 12). For k = 4..8 the failing quadruples with 1 ≤ n_2 ≤ min(n_1, d_1, n_1 + 2d_1 − k²) number 285, 320, 262, 93, 11 (an earlier count without the cap n_2 ≤ d_1 gave 296, 321, 262, 93, 11; the extra tuples are not graphs). Corrections from J. Lee, 3 Dec 2026.
- Sanity check: validate_v3.py builds these exact targets for random graphs and verifies realizability by max-flow
  (0 failures).

## 7. Small k (4 ≤ k ≤ 11)
**Final route (2026-12-01):** par_v3.py enumerates every graph (n_1, n_2, R) for the v3-failing quadruples with
k = 4..8 (both bands, d_1 ∈ [k+2, 4k+3]): 21,827 graphs. The recursive procedure (rec.py) settles all but 21, and
those 21 are decided by exact CP-SAT (finish_cpsat.py on v3_unres.json). k = 9, 10, 11 need no enumeration.
Earlier (superseded) route below.
The (d_1, n_1) pairs failing Section 6's conditions are listed by caseB.py. For each, every R allowed by σ is
enumerated: n_2 ≤ n_1 + 2d_1 − k², which forces R to have tiny parts. Each graph is decided exactly
(residual.py, then CP-SAT for any leftovers).
- k = 4: also verified globally. All 28,140 graphs remaining after L1 and the balanced orientation (d_1 ≥ 2F)
  decompose (exact CP-SAT on 4,717 plus constructive checks).

## TODO before announcing
- [x] L3 constant fixed (δ ≥ 4k+4); Case B extended to d_1 ≤ 4k+3; parameter check re-run (k ≤ 60).
- [x] Finish the residual exact checks: v3 + par_v3.py (21,827 graphs, k = 4..8), 21 leftovers all decomposable
      by CP-SAT (2026-12-01).
- [x] v3 construction validated by explicit max-flow on 2,256 random instances (validate_v3.py, 0 failures).
- [x] Independent re-verification: cpsat_all_v3.py decided all 21,827 graphs by CP-SAT without rec.py. 21,821 were
      feasible directly; 6 k=6 graphs timed out (600 s, 1 thread) and were decided feasible by retry_unknown.py
      (8 threads + within-part degree-order symmetry breaking). **Zero non-decomposable graphs.** (2026-12-01)
- [x] Extra: full k=5 census (rec.py 5 all, 1,676,469 graphs): 6 not settled by rec.py, all decomposable by CP-SAT.

**STATUS: COMPLETE.** Lee's Question (i) has a positive answer for every k ≥ 3: σ(G) ≥ k² ⇒ G admits a
{K_{1,k}, K_{1,k+1}}-decomposition, for every complete multipartite G; the bound k² is sharp.

**Citation.** P. Bradshaw, Y. Chen, H. Ma, B. Mohar, H. Wu, *List-avoiding orientations*, Combinatorica (2024),
arXiv:2209.09107. Theorem: if |F(v)| < ⌊deg(v)/3⌋ for all v, then an F-avoiding orientation exists.
