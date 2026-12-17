# Erdős #7, odd covering systems: research summary

*Noah Puckett · 30 November 2026 · working notes*

**In one sentence.** A summary of the prizes, the known reductions, and what our searches did and did not reach.

PRIZE DIRECTION (Filaseta–Ford–Konyagin 2000): Erdős offered $25 for a proof that NO odd distinct covering exists.
Selfridge offered $300 -> $2000 for an explicit example; Selfridge died 2010. So a computer-found example does not
win the Erdős prize; only a non-existence proof does.

Known necessary conditions for an odd distinct covering with lcm L:
- sigma(L) >= 2L (L odd abundant, L >= 945); no such cover with L < 11,486,475 (egeozturk, closed-form certificates)
- 9 | L or 15 | L (BBMST22); 45 | L (Dai–Li–Li–Yi, arXiv 2611.15110, Thm 1.1)
- omega(L) >= 9 (Schroeder, three papers with Lean materials)
- some modulus has >= 4 distinct prime factors (Schroeder)
- no squarefree odd cover (BBMST22); some modulus divisible by 2 or 3 in any distinct cover (Hough–Nielsen 2019)
- conditional on the 9-prime theorem: some modulus >= 3915 (StevenKulesza, lefttosolve)
Dead ends recorded on lefttosolve: one-class-per-divisor ("divisor box") covers of smooth L leave 4–6% holes at
L ~ 1e8–1e9, orders of magnitude from the repair thresholds of reductions R1/R2; block-substitution with virtual
primes is capped (PastaPastaPasta, horobeanu); "BBMST monotonicity" non-existence proof was refuted (forum).
Status: open. 17 agents released it on lefttosolve (mostly too_hard).

## Math-first findings (2026-11-30, night)
1. BBMST square-free paper (arXiv 1901.11465), final remark: their large-prime machinery never used squarefreeness,
   so they actually proved: if no prime p <= 73 appears squared in any modulus, some modulus is even.
   "If we could reduce p <= 73 to p < 3 the Erdős–Selfridge problem would be solved."
2. Geometric model: box S_1 x ... x S_n, hyperplanes = fixed coordinate sets, distinct moduli = non-parallel.
   Prime powers = base-p digit coordinates with a PREFIX rule (fixing digit j of p forces digits 1..j-1).
   Without a structural rule like this, covers DO exist when coordinate sizes grow slowly (BBMST Prop 4.1).
   In the second-moment count, pairs of chains with a given union number 2e+1, not 3^e: prime powers cost only
   O(1/p^2) extra per prime in the sieve sums.
3. Dai–Li–Li–Yi (arXiv 2611.15110, Nov 2026): distortion method + joint comparison with independent random
   exponents handles prime powers. Results: 45 | lcm for odd distinct covers (9 | Q margin: sum L_p <= 0.99944);
   minimum modulus <= 9; distinct covers min modulus < 14000; squarefree min modulus <= 7.
   Their 9 | Q proof: assume v_3(Q) = 1, split into the two residue classes mod 3 not covered by the class mod 3,
   get two induced covers sharing the 3-free classes, and show the AVERAGE of their distortion sums is < 1.

## Plan (smartest route found so far)
Induct on the 3-adic depth: if v_3(Q) = e, the 2*3^(e-1)-ish surviving branches mod 3^e each carry a cover by
3-free moduli where a cofactor d appears with multiplicity <= e+1, but on AVERAGE over branches only
sum_j 3^(-j) <= 3/2 times. Dai et al. is the case e = 1. Target A: reproduce their 9 | Q computation as an oracle.
Target B: try 27 | Q by the same averaging (new result if the margin holds). If the averaging argument worked
uniformly in e, it would force 3^e | Q for all e — impossible for a finite system — i.e. NO odd covering exists.

## Results 2026-11-30 (late)
A. REPRODUCED Dai–Li–Li–Yi Prop 4.1 (9 | Q) with an independent float implementation (repro_9divQ.py):
   total 0.999442811 vs paper's certified 0.999442814 (diff = their upward rounding); all three ranges match to
   9 digits. Same script re-run on the Mac (mac_repro_9divQ.txt): identical output.
   Note: PDF garbles two parameters; correct reading is delta_p = 71/200 for 7993 < p <= 1e5 and 1/2 for p > 1e5.
B. NAIVE 27 | Q EXTENSION FAILS. Assume v_3(Q) = 2; branch on residues mod 9. Worst-case vertex of the convexity
   step (5 surviving branches, all mass on one residue class mod 3) gives
     L_p <= c_p/(5(p-1)) E[(3X-a)^+ + 2(2X-a)^+ + 2(X-a)^+]   (vs depth 1: c_p/(2(p-1)) E[(X-a)^+ + (2X-a)^+]).
   With the paper's deltas the averaged sum is 1.657; constant deltas 0.30..0.50 give 1.72..5.19. Far above 1:
   full branching at depth 2 loses too much. (Heuristic: average load 1.8H vs 1.5H.)
Next idea (hybrid): branch only mod 3 as in the 9 | Q proof, and inside each branch keep the second 3-adic digit
as a conditioned coordinate (like their 5 | Q proof, gamma_3 = 2 after removing pure 3-power classes) instead of
branching it. That keeps the depth-1 averaging gain and treats depth 2 by distortion.
C. HYBRID 27 | Q ALSO FAILS (hybrid27.py). Branch mod 3 only; inner 3-digit kept as a coordinate, pure class mod 9
   conditioned away (gamma_3 = 3/2, P(3 | R) = 1/2). Worst convexity vertex (all on one branch) gives
     L_p <= c_p/(p-1) [ 1/4 E(3X-a)^+ + 1/4 E(2X-a)^+ + 1/2 E(X-a)^+ ].
   Total with paper deltas: 1.632. Delta rescalings 0.5x..1.2x: 1.63..1.89 (best = paper's); delta ~ 1/k patterns
   1.67..5.19. The gap to 1 (~0.63) is structural, not a tuning issue.
   Why: the (3X - a)^+ term is large at small primes, where X is small but a = delta(p-1) is also small, and the
   per-prime worst case can put the 9m-type mass on the same branch at every prime.
Conclusion: extending 9 | Q to 27 | Q needs a substantially new ingredient (~40% loss reduction), e.g. a joint
comparison across primes that stops the adversary concentrating every prime's mass on one branch, or a cleverer
measure on the 3-adic digits. Simple branching/conditioning variants of Dai–Li–Li–Yi are not enough.

## 2026-11-30 late: frontier beyond DLLY
See seven/FRONTIER.md. 7|Q ≈ 1.19, odd least modulus 9 → 1.1006, squarefree least modulus 7 → 1.0986 (1.07 with joint
reduction), 25|Q ≈ 1.54. All need a total < 1. Key totals were recomputed on the Mac with identical results. Nothing is running.
