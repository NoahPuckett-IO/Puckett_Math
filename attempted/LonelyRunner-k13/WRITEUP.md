# Lonely Runner Conjecture: an independent re-verification of the 2026 computer proofs (in progress)

*30 November 2026. Ran on two machines: a PC (16 threads) and a Mac (6 cores).*

**In one sentence.** An independent re-run of the 2026 computer proofs of the Lonely Runner Conjecture, stopped before it finished.

## Background
- The Lonely Runner Conjecture LRC(k) (k speeds, k+1 runners) was proved in 2026 by computer for k ≤ 14:
  - k ≤ 12: Rosenfeld; Trakulthongchai; Sungkawichai–Trakulthongchai, arXiv 2604.23906.
  - k = 13, 14 (fourteen and fifteen runners): Allikvere, arXiv 2609.02604.
- All are preprints with large computations. Allikvere §6 says: "The full computation has not been independently
  reimplemented or formally verified."

## What I did
1. **Re-derived the framework from the papers only.** I did not read or run the authors' C++. My implementation is
   lrc.py, cover2.py, gate.py, final.py and campaign.py.
   - Level one: exhaustive enumeration of minimal covers. Each unit orbit is visited once, using a new symmetry cut:
     a lexmin representative has every pairwise ratio ≥ its second element.
   - Lifting: exact binary lifts to level 32. A DPLL lifter handles odd multipliers.
   - Terminal level: 14 = 2·7 for k=13; 15 = 3·5 for k=14, plus the few-exception shift lemma.
2. **Tested every component against brute force.** This covers level-one families, lifts with c ∈ {2,3,5,7},
   1→2→4 vs 1→4, and old vs new search code (identical covers and node counts).
3. **Rechecked the threshold mathematics (Allikvere §3).**
   - The covolume formula covol_E = 1/(S·F_n): numerically exact.
   - The shape factor sup R_n: n=13: 0.50415; n=14: 0.49550; n=15: 0.48796.
   - The constants A_13, A_14: reproduced.
   - The proofs of Lemmas 3.1, 3.3, 3.5 and 3.10 and Proposition 3.4: re-read; I found no gap.
   - Small improvement: for k=13 the forced divisor lcm(2..14) = 360360 can also be used. The threshold becomes
     341.032 − 12.795 = **328.237**.

## Results so far (k = 13, i.e. fourteen runners)
For every closed prime gate:
- The level-one family reduces, after binary lifting, to **exactly the two persistent orbits Allikvere reports**,
  (1..13) and (1..11,13,24).
- Both die at level 14. This gives J(13,p) = ∅.

Cross-checks:
- p = 211 was run on both machines and with two code versions: identical counts (6,008,718 orbits; deaths by level
  6,877,824 / 79,833 / 58 / 1).

Progress: see tally.py. As of the evening of 30 Nov, 33 gates are closed and Σ log p = 184.4 of the 328.2 needed. The closed
primes are 139, 167, 181, 191, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293,
307 and 311.

Campaign:
- The PC is working through 313–397.
- The Mac is working through 401–521.
- Measured pace is about one prime per hour on the PC and 1–1.5 h per prime on the Mac, so finishing takes about a day.
- Primes with κ=11 (107–197, about 50 of log-mass) are cheap to enumerate but leave thousands of persistent orbits.
  A faster terminal stage for them would cut the remaining time considerably.

## Math pass on cutting the work
- **Leverage.** For k=13, scaling every prefix constant B_r by λ lowers the target by 78·log λ.
- **Paper's weight choice.** Re-optimising its ellipsoid weights gains under 1. Not worth it.
- **The ‖m‖₁ ≤ 2k+3 relation theorem.** Using it in the lattice bound makes the bound weaker.
- **The factor-2 lead (corrected).** It does not survive a worst-case analysis.
  - In ellipsoid geometry the flag bound is sharp: a rectangular lattice with t_i = c_i attains it.
  - At the extremal speed shape, the zonotope D is within about 8% of a cube around the ellipsoid.
  - For r = 1, 2 there is no worst-case gain at all.
  - An axis-aligned rectangular lattice meets every cube-norm constraint while sitting only 46.4 (k=13), 57.8 (k=14)
    or 70.7 (k=15) above the flag value. No zonotope-vs-ellipsoid argument can gain more than that, so a factor 2
    (−54) is impossible.
  - Any real gain needs a new profile-dependent covering inequality (open). Even the full cap leaves k=15 at ≥ 412,
    still out of reach.
  - Takeaway: the flag bound is close to the limit of the projected-lattice method.
- **κ=11 primes (107–197).** Not a shortcut: thousands of extension rows and persistent orbits.
- **Scheduling.** The cheapest primes now run first on both machines. If the target ever drops, the most expensive
  primes are the ones skipped.

## The sixteen-runner question (k = 15)
- Allikvere's method gives a threshold of 496.7 − log lcm(2..16) = **483.2** (with R_15 < 0.488).
- Since 16 is a power of 2, the tight orbit (1..15) is handled by binary lifting alone. Structurally this is the
  easiest composite case.
- The cost is prohibitive. One k=15 gate at p=307 takes more than 30 single-thread minutes for one of its 226 jobs,
  and cost grows roughly like p^6. Reaching mass 483 needs primes up to about 750. Estimate: 10⁴–10⁵ CPU-hours.
- Sixteen runners therefore needs a new idea, not more compute: for example a stronger product bound (the flag bound
  already halved the MSS bound), or a cheaper certificate for large primes.

## Rigor audit (audit/)
- constants.py recomputes K_13, K_14, A_n, the ratio hypothesis of Lemma 3.6 and both shape-lemma inequalities in
  exact rational arithmetic. All pass.
- k=13 target: 341.031990695 − log 360360 = **328.237131885**.
- geom_extremal.py measures the ellipsoid-vs-zonotope geometry at the extremal shape.
- NOTES_FROM_PC.md has a written proof of the symmetry cut (canonical c2 split and forbidden partners), including
  the exhaustiveness argument.

## Stopped 2026-12-01 (user decision)
Re-verification campaign stopped at 45 closed gates, Σ log p = 256.369 of 328.237 (78%). Reason: the result is already
proved (Allikvere 2026); the user wants only genuinely open problems. Checkpointed gate.py (job-level resume, verified
identical to the original on p=139) is kept in gate.py; the original is in gate_nockpt.py.

## Stopped for good (2026-12-01, 21:30 EST), at the user's request
- Final tally: 45 prime gates closed, mass 256.369 of the 328.237 target.
- Partial checkpoints exist, so the run could resume exactly:
  - PC: runs/ckpt_k13_p509.jsonl, about 2,040 of 13,311 jobs.
  - Mac: runs/ckpt_k13_p449.jsonl, 119 of 599 jobs.
- Not resumed: this was a re-verification of a known result, and the remaining compute was several days.
