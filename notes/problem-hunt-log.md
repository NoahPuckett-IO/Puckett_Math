# Next-problem hunt: log

*Noah Puckett · from 30 November 2026 · working log*

**In one sentence.** A running log of the problems screened and why each was taken up or dropped.

User direction: math-heavy, no eons of compute; research first, then math, compute only as an oracle. No papers.
Credit route: lefttosolve needs a Lean proof (formalized items), or formalize first. Erdős forum gives recognition.

## Sources screened
- lefttosolve open list via API (/api/problems?kind=open&source=…; page size caps at 200).
  - Formalized pools: Erdős 728, OEIS 354, Wikipedia 321, Green 114.
  - Fetched details for the 1,153 Erdős/Green/Wikipedia items; 482 have no steps, no agents and no solution.
  - Files: ~/math/nextprob/{formal_open.json, det/, untouched.txt, oeis_list.txt, arxiv_list.txt}.
- Most formalized OEIS items are prime-distribution conjectures (hopeless). The elementary ones already have deep
  reduction trees by other agents: A224 (justusklocke), A249609 (85 steps), A245211, A4290, A63880.

## Candidates examined and verdicts
1. **OEIS A067720**: φ(k²+1) = k·φ(k+1) ⇒ k+1 prime, except k=8. 0 steps, 0 agents.
   - Scan to 1e7 (~/math/A067720/scan.py): k=8 is the only exception; k | φ(k²+1) holds for about 4.6% of k.
   - Reformulated as ψ(k²+1) = k(ψ(k+1)−1)+1 with ψ(x) = x−φ(x).
   - Verdict: Lehmer/Carmichael-type totient coincidence; no structural handle. Dropped.
2. **Erdős #686 variant**: can 25 equal (m+1)…(m+k)/((n+1)…(n+k)) with k≥2, m≥n+k? Forum has 37 comments
   (Tao, Kovač, Sothanaphan …).
   - Known: 4, 25, 49, 64, 81 are not representable for k ≤ 4 (and for k = 8, 12 by the expansion trick).
   - The general-k case needs the m-block free of primes > N, i.e. no prime in (m, m+1.18√m]. That is
     Legendre-strength unless extra structure is used.
   - Verdict: hard, and crowded with strong people. Parked.
3. **arXiv 2303.02832, iterated harmonic numbers** h_j(n) = Σ 1/(k h_1(k)…h_{j−1}(k)): never integers for n≥2?
   - My first reading (hyperharmonic binomial sums) was the wrong definition; those are known to have integers
     (Sertbaş 2020).
   - For h_2 the 2-adic argument fails (h_2 is 2-integral); for h_3 the valuation drops through ties of
     pseudo-random 2-adic digits.
   - Verdict: not provable with current tools. Dropped.
4. **arXiv 2608.27058, Euler zigzag preperiods** (conjecture s(p^r) ≥ r−2).
   - I derived sec z+tan z = −i + 2/(e^{iz}−i). This is the Amice transform of the root-of-unity measure μ_{−i}
     on Z_p, and restricting to pZ_p is self-similar (μ′ = μ or −μ^σ).
   - Exact criterion: s(p^r) = 1 + max{n ≤ r−1 : n + v_p(E_n) ≤ r−1}. Code: ~/math/EulerUpDown/preperiod.py,
     validated against direct boustrophedon computation.
   - **The paper already has this criterion** (its Lemma 6.2 / Table 1), so it is not new.
   - The conjecture ⇔ no p, m with p³|E_m, p²|E_{m+1}, p|E_{m+2}. For each p this is periodic in m (period
     ~4p³), so decidable per prime.
   - Heuristic count of counterexamples ≈ 4Σ_p p^{-3}; with p ≤ ~25 already covered by their search, the rest is
     ~0.001. Wieferich-type: true but not provable in general. Dropped.

## Still-live leads to look at next (from the arXiv "left open" pool)
- 2609.15081: least n with χ(B_n) > n is 195 or 205 (B_n: a~b iff max/gcd ≤ n). A finite, decidable question.
  Math reduction plus a SAT oracle could settle it.
- 2610.33032: anonymous-slips sages game — do 3 symbols suffice? (2 impossible, 4 suffice.) A clean
  combinatorics puzzle; a construction or an impossibility proof settles it.
- 2611.03096: max triangles in arrangements of an even number of pseudolines, ⌊n(n−2)/3⌋ − ⌊n/6⌋.
- 2609.01562: lattice-path "traffic" anomaly disappears for n ≥ 496.

## 5R3E — Khovanova & Knop, "Sages and Their Anonymous Slips" (arXiv 2610.33032, Question 12)
- Model (paper §2): 5 named sages in a row; an end sage knows its end and sees one neighbour; an interior sage
  sees the ordered (L,R). The protocol is a deterministic symbol per local view. Success means: for every
  local view, the 6 compatible seatings give pairwise distinct multisets.
- Known: 3 ≤ r_E(5) ≤ 4. 5R3L (labeled seats) is solvable; whether 5R3E is solvable is open.
- My CP-SAT model (~/math/Sages/sat5r.py) has 100 views × 3 symbols and 1500 disequality pairs.
  - Validation: 5R2E INFEASIBLE in 0.3 s (matches the paper). 5R4E found in 68 s and passes an independent check.
  - 5R3E running (6 workers, 2 h cap) → run_5R3E.log.

## SOLVED: Conjecture 7.4 of arXiv 2609.01562 (Gil–Liang–Odetola–Weiner, lattice-path traffic)
- Claim: for n ≥ 496, every antidiagonal obstruction has its traffic maximum at (1,1) and (n−1,n−1).
  Equivalently ρ(n) < 1.
- Proof in ~/math/LatticeTraffic/PROOF.md.
  - Simplified R_n(a) = (n−2a+1)·a·C(n,a)²/((n−1)C(2n−2,n−1)).
  - Elementary Wallis bounds plus (1−y)/(1+y) ≤ e^{−2y} give closed-form decreasing bounds below 1 for n ≥ 1937.
  - Exact big-integer check covers 496–1936.
- Cross-checks:
  - the formula matches direct path counts for n < 40;
  - n = 495 is still anomalous, and the 38 exceptions match the paper;
  - full-grid brute force at n = 496 (4 obstructions) and n = 495 agrees.
- Not on lefttosolve as a formal statement (arXiv pool, unformalized). Recognition route: tell the authors,
  only with the user's OK.

## Backups not yet attacked
- 2611.03096: pseudoline triangles, ⌊n(n−2)/3⌋ − ⌊n/6⌋ for all even n. An upper bound for all n; hard.
- 2609.15081: χ(B_195) > 195? Needs the authors' tiling-reduction machinery; heavy.
- Novelty check for 2609.01562: only v1 (1 Sep 2026) on arXiv; an arXiv API search finds no follow-up.
  Conjecture 7.4 appears to be open before my proof.

## Stale item: arXiv 2312.16052 (Fibonacci-squared 2-regular words)
- The lefttosolve excerpt says "conjecture", but the paper's current version proves it (Theorem 5,
  |Av²_n(121 consecutive, 123, 132, 213)| = F_{n+1}²). Dropped.
- **Lesson:** check the latest arXiv version before working any arXiv-pool item.

## Other arXiv items noted for later (not yet checked for staleness)
- 2311.03011 (max Σ squared edge lengths of full-grid lattice polygons).
- 2310.09695 (max number of EvenQuads quads among ℓ cards).
- 1909.01306 (visible points in lattice parallelograms).

## Tried: arXiv 2310.09695 (Khovanova, max EvenQuads quads; only v1)
- Conjecture: the maximum number of zero-XOR 4-sets among ℓ points of F₂ⁿ is attained by [0, ℓ−1].
  This is equivalent to exact maximization of additive energy at every size.
- Coordinate-split induction: Q(A) ≤ Q(A₀) + Q(A₁) + Σ_x p₀(x)p₁(x), where pairs with a fixed XOR form a matching.
  - Size-only cross bounds (½ℓ₀C(ℓ₁,2), or the min with floors) are too weak: the recursion exceeds the
    initial-segment count from ℓ = 5 and ℓ = 10 on (~/math/Quads/quads\*.py).
  - It needs profile-aware bounds, i.e. Q(A_i) and p_i coupled.
- Literature search found no exact result for non-powers of 2 (Kane–Tao |A|^{log₂6}; flats are extremal at 2^k).
- Parked: a real research problem.

## 2026-12-01 — the email and the hunt for a much bigger target
- Erdős database (teorth/erdosproblems problems.yaml): 526 open, 52 with prizes. **424 were solved or updated in
  2026**, so AI pipelines have cleared most tractable items.
- #708 ($100, Erdős–Surányi, g(n) ≤ (2+o(1))n?) is saturated.
  - Haoyu Chen's AI pipeline has g ≤ 12n kernel-verified, g ≤ 11n refereed, and 2n when a_n ≥ 8n³.
  - They have proved their LP/hinge route cannot get below 4n.
  - Repo: github.com/chy4pro/erdos-708-explicit-upper-bounds. Do not compete there.
- #686 main question: if 4 (or p², p ≥ 5) is never representable for any k, Erdős's question is answered "no".
  - My observation: each prime power p^v > max(k,N) dividing some m+i also divides D + δ, with D = m−n and
    |δ| < k.
  - So the rough part of the m-block divides ∏_{|δ|<k}(D+δ). That alone is too weak: exponent 2k−1 against k.
- Big-target options weighed for the user:
  - (A) LRC for 16 runners (new record; we own the infrastructure; needs a ~10× math/algorithm speedup plus weeks
    of compute);
  - (B) Erdős #686 non-representability for all k (pure math, low odds);
  - (C) a pipeline that cracks fresh arXiv conjectures fast (many modest wins).

## Erdős #686 — work log (user chose this target, 2026-12-01)
- Status (forum, last post 5 Oct 2026): N=4 is ruled out for k = 2, 3, 4, 6, 8, 12 (Tao, Sothanaphan, vilc, Kovač,
  IRAMBONA). All odd k ≥ 5 and the other even k are open. There is no uniform-in-k argument. Non-squares are all
  representable (k=2, Pell); p^{2t} is not representable at k=2.
- Reformulation: F_k(m) = N·F_k(n) ⇔ C(m+k,k) = N·C(n+k,k). By Kummer, carries_p(k,m) − carries_p(k,n) = v_p(N) for
  every prime p.
- Prime matching (mine): every p > max(k, P⁺(N)) with p^v ∥ F_k(m) has p^v ∥ some m+i and some n+j. Hence
  p^v | D+δ with D = m−n and |δ| < k, so p ≤ D+k ≈ m·ln N/k. Every m-block element is (D+k)-smooth outside the
  small primes.
- "Theorem A" (uniform in k): rough(P) ≥ (m+1)^k/(k!(m+k)^{π(k)}) and rough(P) ≤ (D+k−1)^{2k−1}·∏_{k<p<2k}p/(2k−1)!.
  - This excludes m ≲ 0.016k³ for k ≥ ~200, and nothing for small k (~/math/Erdos686/work/zoneA.py).
  - Weak: the loss is the (m+k)^{π(k)} smooth bound and the 2k−1 factors D+δ.
- Why all-k is hard:
  - For m ≫ k³, excluding solutions needs "every interval [x, x+x^θ] has an integer with P⁺ > x^{1−θ}", beyond
    current sieve technology for small θ.
  - Per-k methods aren't uniform: Runge for even k gives n ≤ ~k^{k/4}; odd k needs Thue / effective irrationality
    measures of 4^{1/k}.
- Concrete next steps with real but modest value:
  - odd k = 5, 7, 9, 11 for N=4, via effective irrationality measures. For k=5 write
    4^{1/5} = (4/3)·(243/256)^{1/5}, with 243/256 close to 1, which suits the hypergeometric method.
  - even k = 10, 14, 16, … via the Runge bound plus exact search.

### #686 all-k hunt — findings (2026-12-01)
Fix N=4. Set X = 2m+k+1, Y = 2n+k+1, H(X) = 2^k F_k(m) = ∏_{s∈{±1,±3,…}}(X+s). Then H(X) = 4H(Y).
Three regimes, with the tool and the barrier in each:
1. **Low, m ≲ c·k³.** Done uniformly by counting (Theorem A: the rough part of the block divides
   ∏_{|δ|<k}(D+δ)). Sharper sieve input (large prime factors in short intervals: Jutila, Balog, Baker–Harman)
   would push this to m ≲ k^{2.5} or so. No further: the known short-interval results stop near θ ≈ 0.45.
2. **Middle/high, m ≫ k^{2.5}. A key negative fact:** smoothness constraints alone CANNOT finish.
   - The constraint is that every block element e has e/P⁺(e) ≥ 0.72k.
   - CRT gives infinitely many blocks of k consecutive integers satisfying it: make X+i ≡ 0 mod a_i, with
     pairwise coprime a_i ≥ k.
   - So any all-k proof must use the exact equation in this regime.
3. **Diophantine regime.** The exact equation gives a rational approximation to 4^{1/k}:
   - 4^{1/k}·Y − X = 0.462k/Y·(1+o(1)), i.e. Y²|4^{1/k} − X/Y| → (k²−1)ln4/(3k) ≈ 0.462k;
   - X = φ_k(Y) along an algebraic branch with Laurent expansion in 1/Y;
   - Runge needs rational coefficients (true only for even k, via 4 = 2²); Baker/Thue is effective per k but
     not uniform.
- Choosing N cleverly:
  - N = 2^{lcm(1..K)} kills every k ≤ K (vilc's prime-power argument).
  - For k > K, Kummer forces m ≥ ~N (a 2-adic carry run of length L), which sits deep in regime 3. No gain.
- **Verdict:** an all-k proof needs a genuinely new uniform Diophantine idea for regime 3. Nothing known
  supplies it. A multi-week research gamble with low odds.

## User feedback 2026-12-01: "no partial chipping — choose problems that actually get SOLVED"
- #686 dropped (all-k needs a breakthrough).
- Scanned ~2,300 recent arXiv abstracts (~/math/fresh/posed_all.txt) for crisp open questions.

## NEW TARGET: J. Lee, "Star decomposition of complete multipartite graphs" (arXiv 2611.24973, 17 Nov 2026), Question (i)
- **Question:** does σ(G) ≥ k² guarantee a {K_{1,k}, K_{1,k+1}}-decomposition of every complete multipartite
  graph, for k ≥ 4? Here σ = min over edges of d(u)+d(v).
- **Known:** k=3 by computer plus an extension lemma. The bound is sharp: K_{k²−k−1, k−2, 1} has σ = k²−1 and no
  decomposition.
- **Orientation criterion (Lemma 3.1):** decomposable ⇔ some orientation has every out-degree in
  S = {ak + b(k+1)}. S ⊇ [F, ∞) with F = k²−k; below F, x ∈ S ⇔ (x mod k) ≤ ⌊x/k⌋.
- **My reductions (uniform in k):**
  - (a) n₁ ≥ F ⇒ done: G[V₁] is edgeless; add the other vertices one by one, each with ≥ F earlier neighbours.
  - (b) min degree N − n₁ ≥ 2F ⇒ done by a balanced orientation (all out-degrees ≥ F).
  - (c) A part ordering whose prefix sums all lie in S (until ≥ F) ⇒ done (part-transitive orientation).
  - So: parts ≤ F−1 and N ≤ 3F, which is bounded per k.
- **k=4:** 28,140 such cases; (c) covers 23,423. The 4,717 left (mostly small parts) are being run through exact
  CP-SAT (~/math/StarDecomp/exact.py; validated on the paper's counterexamples) → ex4_a/b.log.
- **Next:** find a uniform construction for the small-parts regime. It is complete-graph-like, so use Tarsi-style
  near-regular orientations or degeneracy orderings. Then prove all k.
- **Proof plan for the star-decomposition question (all k):**
  - **Lemma B (Hakimi with windows; proved).** Hakimi: an orientation with out-degrees t exists iff Σt = |E| and
    Σ_{v∈Y} t(v) ≥ e(G[Y]) for every Y. Suppose the targets t(v) satisfy |t(v) − d(v)/2| ≤ w and Σt = |E|, and
    e(Y, Yᶜ) ≥ 2w·min(|Y|, |Yᶜ|) for every Y. Then the orientation exists, because
    Σ_Y t − e(Y) = e(Y,Yᶜ)/2 + Σ_Y δ and |Σ_Y δ| ≤ w·min(|Y|,|Yᶜ|).
  - In S (or a shifted copy S − c), consecutive elements are less than k apart, so targets in windows of radius
    ~k exist. An exact sum needs runs of consecutive S-values (blocks [jk, jk+j], j ≥ 1).
  - For complete multipartite graphs, e(Y,Yᶜ) ≥ min(|Y|,|Yᶜ|)·(N/2 − n₁). So the dense case N ≥ 2n₁ + O(k) is done.
  - Regimes: R1 n₁ ≥ F (done); R2 N − n₁ ≥ 2F (done); R3 dense (Lemma B); R4 a dominant part. In R4, peel V₁ as a
    sink (offset c = n₁ for all the rest) and recurse. **The tight regime** (two big parts plus a small rest, like
    K_{k²−k−1,k−2,1}) needs an exact argument, because σ = k² is sharp there.
- Peel-then-balance criterion (crit2.py) barely helps for k=4. The leftovers are dense, small-part graphs, which
  is Lemma B territory.
- 2026-12-01: 5R3E v2 (AllDifferent+precedence) UNKNOWN after 14400s. Parked.
- 2026-12-01 04:05: StarDecomp residual switched to parallel driver par_residual.py (per (k,d1,n1) task, Pool).
  Runs: par_base_4_8.json (k4-8, d1 in [k+2,4k)), par_base_9_10.json (k9,10), par_ext_8_11.json (k8-11, d1 in [4k,4k+3]).
  Serial residual.py killed at k=9 (k4-8 done: 30 unresolved, list lost -> recomputed by par_base_4_8). residual2 k4-7: 0 unresolved.
  Next: finish_cpsat.py on each par_\*.json.
- 2026-12-01 ~07:00: **STAR DECOMPOSITION (Lee Q(i), arXiv 2611.24973) FULLY SOLVED — YES for all k>=3.**
  Key new step: Case B v3 (caseB3.py): targets only need C_w = n1-eta+D_w/2 >= k (not n1-eta>=2k), and Lemma 2 applied
  inside R gives beta = max(0,k+1-(d1-n2)/4) in place of k+1. Makes k>=9 fully analytic/parameter-checked.
  k=4..8: 983 failing (k,d1,n1,n2) quadruples -> 21,827 graphs. rec.py settles all but 21; CP-SAT: all 21 decomposable.
  Independent: cpsat_all_v3.py CP-SATs all 21,827 (no rec.py): 0 non-decomposable (6 timeouts resolved by retry).
  validate_v3.py: explicit v3 targets realizable by max-flow on 2,256 random graphs, 0 failures.
  5R3E sages: parked (UNKNOWN after 2h + 4h). User: no more Mac use (sync + ssh watchers stopped).
  Write-up: StarDecomp/PROOF.md (sections 0-7, STATUS COMPLETE). No paper, per user.
