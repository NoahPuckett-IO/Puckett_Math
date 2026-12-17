# Lonely Runner: notes from re-verifying 14 and 15 runners

*Noah Puckett · 30 November 2026 · working notes*

**In one sentence.** A log of an independent re-verification of the computer proofs, and of the 16-runner frontier.

Started 2026-11-30, about 07:30.

## Why this target
- Famous problem. The site has 91 steps on LonelyRunnerConjecture, but they only formalize small cases.
- 2026 state of the art, all computer-assisted preprints:
  - 11, 12, 13 runners: Sungkawichai–Trakulthongchai, arXiv 2604.23906.
  - 14, 15 runners: Allikvere, arXiv 2609.02604.
- Allikvere §6 says "The full computation has not been independently reimplemented or formally verified."
  An independent check is therefore real value.
- 16 runners (k=15) is not claimed anywhere I found.

## The framework (prime gates)
- If J(k,p) is empty, then p divides the speed product of any primitive counterexample.
- Allikvere's flag bound (Theorem 3.8) gives log(product) < n·log(A_n·r_n/n).
- The forced divisor lcm(2..n+1) also divides the product.
- The sum of log p over certified primes must therefore exceed the threshold.

## Rechecks of the paper's math (flagcheck.py, flag.py)
- Covolume formula covol_E = 1/(S·F_n(x)): confirmed numerically on random v, agrees to 1e-15.
- Shape factor sup R_n, by numeric optimization:
  - n=13: 0.50415 (< 101/200)
  - n=14: 0.49550 (< 1/2)
  - n=15: 0.48796
  - n=16: 0.48133
- Thresholds, after subtracting log lcm(2..n+1):
  - k=13: 341.03 − 12.79 = **328.24**. The paper did not subtract the lcm for k=13.
  - k=14: **401.98** (paper's value).
  - k=15 (16 runners): 496.67 − 13.49 = **483.2**.
- I re-read the proofs of Lemmas 3.1, 3.3, 3.5 and 3.10 and Proposition 3.4. I found no gap.

## Code (my own; written from the papers, not from their C++)
- lrc.py:
  - Cover enumeration: DFS over the rarest uncovered time, excluding earlier siblings, with an irredundance
    (private time) check and a top-r gain bound.
  - Lifting L → cL: exact clause model; for c=2 a digit DFS, otherwise DPLL with clause branching.
- gate.py: parallel driver. It runs the binary cascade to level 32 and reports persistent orbits.
- final.py: terminal levels.
  - k=13: 1 → 2 → 14.
  - k=14: 1 → 3 → 15, plus the few-exception shift lemma.
- Tests against brute force:
  - tests/t1.py: level-one families for 15 (k,p) cases, all equal to brute force.
  - tests/t2.py: 150 rows lifted with c ∈ {2,3,5,7}, and 1→2→4 vs 1→4, all equal to brute force.

## Progress, about 08:40–09:30
- Speedups:
  - Lifting: removed a huge per-call buffer, 100× faster.
  - Cover search: canonical second-element split. A lexmin orbit representative has every pairwise ratio
    fold(y/x) ≥ c2 (its second element), so forbidden partners are pruned. Exact on 10 test cases; 4–5× fewer
    nodes.
- k=13, p=211 (PC):
  - κ = 12; 6,008,718 canonical orbits; 6,957,718 rows.
  - Deaths by level: 6,877,824 at level 2, 79,833 at 4, 58 at 8, 1 at 16.
  - Persistent orbits, exactly as Allikvere reports: (1..13) and (1..11,13,24). Both die at level 14.
  - **GATE_CLOSED.** Old and new code give identical counts. New code: 1.4 CPU-h.
- k=13, p=223 (Mac): GATE_CLOSED, 0.2 CPU-h.
- Campaign launched: PC on primes 227–397; Mac on 211 (cross-check), 199, 197, 401–433.

## Progress, about 09:30–10:15
- More speed, all exact. Every change was re-verified against brute force and the reference enumeration (identical
  covers and node counts):
  - Exact last-slot and two-slot finishing.
  - Bitset search state (cover2.py, hardware popcount/cttz intrinsics). About 4M nodes/s per thread, 2.3× faster.
- Closed k=13 gates so far: 199, 211 (PC and Mac identical), 223, 227 (two code versions identical), 229, 233.
- Cost per gate near p=230: about 1.5–2 PC CPU-h. Generation dominates and grows roughly like p^6, so primes near
  500 will cost about 100× more. Plan: also try primes below 199 (cheap search, more rows).

## Around 12:00–13:45
- Small primes:
  - κ=12, closed in about 1 minute each: 191, 181, 167, 139.
  - κ=11: 197, 193, 179, 173, 163, 157, 151, 149, 137, 107. These leave thousands of persistent orbits (p=193: 4,658;
    p=197: 9,704). At about 30 s per orbit at level 14 that is too slow, so they are skipped for now. Analysis of
    p=149's orbits is running.
  - κ ≤ 10 (below about 131): skipped.
- k=15 (16 runners) probe at p=307: one of 226 jobs took more than 30 minutes, and cost grows like p^6 up to p≈750.
  Infeasible.
- Speed:
  - Faster two-slot finishing, plus int64 intrinsics (numba was promoting int64+uint64 to float64): Mac 16.0 s → 12.3 s
    on the benchmark.
  - The precheck is now limited to p < 199. It ran single-threaded and left the other cores idle.
- **The PC was on battery** (Windows throttled it to about 3 of 16 threads). Since 13:40 it is on AC: 14 of 16 threads
  busy, still on the Balanced plan.
- Status: 23 gates closed, Σ log p = 125.7 of 328.24. PC is on 313–397; Mac on 401–521, about 5 h per prime.

## Math pass (user asked: math over compute), about 14:00–15:00
- **Scheduling.** Cheapest primes go first on both machines: the PC climbs from 317, the Mac descends from 397.
  sync.sh syncs finished JSONs both ways so neither machine repeats the other's primes. The expensive top end goes
  last, so any threshold reduction saves exactly those primes.
- **Leverage.** Scaling every B_r by λ lowers the k=13 threshold by n·d/2·log λ = 78·log λ: λ=1.1 gives −7.4, λ=2
  gives −54.
- **Ellipsoid choice (Lemma 3.1).** At the worst shape (one large coordinate, the rest t≈0.078), the optimal
  diagonal Q gains q_s from 1.150 to 1.162. That is −0.9 on the threshold. Not worth it.
- **Relations theorem (2609.06259, ‖m‖₁ ≤ 2k+3).** Splitting Λ along m replaces c_d≈0.46 by 1/‖m‖² ≥ 1/841, which
  is worse. Not useful as is.
- **Where the slack is.** E touches D only along the n−1 directions (i, i_max). Randomized (Hoeffding) rounding
  would give ε up to about √(2 log 2n / n) times smaller for spread GS vectors, i.e. a factor ≈2 in B_r. A
  worst-case lattice could align with the touching directions, so this is not rigorous; it is a research direction.
- **κ=11 primes.** Even the first stage is heavy, because there are many extension rows. Analysis of the leftover
  structure at p=107 and 149 is running.

## 2026-11-30 (evening) — rigor pass and the factor-2 lead

### Factor-2 lead: does NOT survive a worst-case analysis (correcting my earlier note)
- Setup (Allikvere §3): counterexample ⇒ for every rank-r sublattice M=Λ∩W, μ_D(M) > δ0(r)=r/((n+1)(n+1-r)).
  For r=d this is an equivalence: v is a counterexample iff dist_D(½P1, Λ) > (n-1)/(2(n+1)).
  The paper uses μ_D ≤ μ_E ≤ ½·sqrt(t_1+…+t_r).
- In E-geometry the flag bound is sharp: a rectangular lattice with t_i=c_i is KZ and attains every prefix bound.
  So any gain must come from D being larger than E.
- At the extremal shape of R_13 (one fast runner, twelve at u=0.0849): the d tight normals w_{kn} have h_E=1
  and E°-Gram eigenvalues in [0.988, 1.135]; slack normals have h_E ≤ 0.762 (audit/geom_extremal.py).
  With Π = {|<w_kn,x>|≤1}: Π/(1+u) ⊂ D ⊂ Π. So D is within ~8% of a cube circumscribing (almost) E.
- r=1,2 have no worst-case gain: b_1 along a contact direction, or a rotated square in two tight axes, gives μ_D=μ_E.
- Upper bound on any possible gain: the axis-aligned rectangular lattice with t_r=B_r meets every cube constraint.
  Its covolume sits only 46.4 (k=13) / 57.8 (k=14) above the flag value, so no D-vs-E argument can gain more than
  about 46/58. A factor 2 (−54/−63) is impossible. A real rigorous gain needs the profile-dependent covering
  inequality μ_cube(M) ≤ g_r(t) < ½√Σt with simultaneous prefixes. That is an open research problem, and even a
  full gain (cap 70.7 for k=15) would leave k=15 at ≥412, still infeasible.
- Conclusion: drop the lead. The flag bound is close to the limit of the projected-lattice method.

### Exact-arithmetic audit (audit/constants.py)
- K_13 = 89348172069691/3616460531462492894939937597619200000000, min c-ratio 1175/688 > 4/3.
  log bound 341.031990695…; minus log 360360 → k=13 target **328.237131884…**.
- K_14 matches the paper; target 401.984505745….
- Shape lemma: the cubic root brackets and H(t0) > (2600/101)^2 (n=13) and > 784 (n=14) checked with exact rationals.

### Proof of the symmetry cut used in gate.py (needed for exhaustiveness)
Let C be an irredundant cover (a set of distinct folded classes). Its orbit under units mod ±1 has a lexmin sorted
representative. That representative contains 1, because scaling by the inverse of its least element produces 1, and
any set whose least element is ≥2 is lexicographically larger. So orbit-lexmin = min_{s∈C} fold(s^{-1}C), which is
exactly what is_canonical tests. Let c2 be its second element.
- **Lemma.** For distinct x, y ∈ C: fold(y/x) ≥ c2.
  *Proof.* x^{-1}C contains 1 and fold(y/x) ≠ 1, so its second sorted entry m satisfies m ≤ fold(y/x). Lexmin
  gives c2 ≤ m. ∎
- Consequences, all used in make_jobs and enum_covers2:
  - For every chosen s and every 2 ≤ j < c2, fold(sj) and fold(s j^{-1}) are excluded.
  - Classes 2..c2−1 are excluded.
  - Job c2 is skipped if fold(c2^{-1}) < c2 or if {1, c2} is redundant (a subset of an irredundant cover keeps
    its private times).
- Exhaustiveness: an improper k-multiset M contains an irredundant cover C′. Some unit s maps C′ to a canonical C,
  and sM ⊇ C is produced by extending C with all (k−|C|)-multisets. The lift and properness are invariant under the
  unit (Remark 2.3).

## 2026-11-30 (late) — decisions log
- **No papers.** User said "no papers." Deleted PAPER_DRAFT.md. Results live only in WRITEUP.md and these notes.
- **k=14 re-verification: dropped.** User asked why it would take a week. Answer: it's a finite check costing about
  2,000 CPU-h in Allikvere's code, roughly 5 days on our ~18 cores. The math (the flag bound) can't shrink the prime
  list much further (cap −58). User chose to switch to a different problem after k=13.
  - Stopped the k=14 cost probe (p=239, 2 workers) before it produced timings. No k=14 data was kept.
  - Allikvere k=14 per-prime cost table (from z15 gates.json) is noted above. Dropping p=131 is the only free saving
    (surplus 6.84).
- **k=13 continues to completion** on both machines (two-way sync, cheapest-first). When Σ log p > 328.237:
  1. Cross-check: pick one closed large prime, rerun it on the other machine, and compare counts.
  2. Record the final prime list and mass in WRITEUP.md.
  3. Stop the queues and sync loop, then move to a new problem.
