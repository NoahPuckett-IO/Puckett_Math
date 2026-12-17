# Odd / squarefree covering systems: how far the Dai–Li–Li–Yi method reaches

*30 November 2026. Erdős #7 neighbourhood. Base paper: Dai, Li, Li, Yi, "On the moduli of distinct covering systems",
arXiv 2611.15110 (proves 45 | Q for odd distinct coverings, least odd modulus ≤ 9, least squarefree modulus ≤ 7,
least modulus < 14000). Everything below is float arithmetic (exploration, not a certificate). Code is in this folder,
and every number was recomputed on both machines with identical results.*

**In one sentence.** The Dai–Li–Li–Yi method cannot reach the remaining cases (7 | Q, odd m ≤ 7, squarefree m ≤ 6, 25 | Q); the gaps range from 0.07 to 0.5.

## 1. Reproductions (engine is correct)
| Bound in the paper | Paper | Ours |
|---|---|---|
| 9 \| Q, Prop 4.1 total | 0.9994428 | 0.9994428 (../repro_9divQ.py) |
| 5 \| Q, sum over 7 ≤ p ≤ 5000 | 0.7713268 | 0.7713268 (check5.py) |
| squarefree, all moduli ≥ 10 (Prop 6.1 + tail) | 0.9991545 | 0.9991545 (sqf.py) |
| odd, moduli ≥ 15 / least 11 / least 13 | 0.9404 / 0.9938 / 0.9616 | 0.9425 / 0.9959 / 0.9637 (minmod.py) |

The Section 5 middle range comes out about 0.002 higher than the paper's in all three cases, on the conservative side.
The initial stages and moments agree to every printed digit.

## 2. The three natural next theorems, and what the method gives
A total below 1 would prove the statement. All three come out above 1.

| Target (would be new) | Setup | Best total found | Gap |
|---|---|---|---|
| **7 \| Q** for odd coverings (so 315 \| Q) | condition on the 3-power classes (γ₃ = 2); stage 5, optionally with pure 5-powers conditioned away (γ₅ = 4/3·c₅); then p ≥ 11 | ≈ 1.19 (untuned); ideal joint-comparison gain ≈ 0.03 | ≈ 0.15 |
| **least odd modulus ≤ 7** (exclude m = 9) | class 0 mod 9 removed, ν₃ with η₃ = 9/8 (so γ₃ = 6/5 at δ₃ = 1/16); excluded moduli 3, 5, 7, 9; initial order 3, 5, 11, 7, 13 tuned; Table 2 for the rest | 1.1006 (order 3, 5, 7, 11, 13: 1.1012) | ≈ 0.10 |
| **least squarefree modulus ≤ 6** (exclude m = 7) | as in §6.2 with the 7-coordinate on the complement of 0 mod 7 (η₇ = 7/6) | 1.0986 scalar; joint-comparison reduction (36) ≈ 0.026, giving ≈ 1.073 | ≈ 0.07 |

| 25 \| Q (so 225 \| Q) | v₅(Q) = 1, branching into the 4 remaining classes mod 5 (Lemma 2.7 with λ* = 1/4), primes 3, 7, 11, … with Table 2 | ≈ 1.54 (q25.py) | ≈ 0.5 |

What was tried on top of the paper's tools:
- **Parameter tuning.** Coordinate descent on all δ_p (PC 16 cores, Mac 6). Squarefree: re-optimizing the integer
  thresholds δ_k = 2^j/p_k per prime gains only 5·10⁻⁶, so the paper's Table 1 is essentially optimal. Odd m = 9:
  tuning the initial primes gains 0.028.
- **Joint comparison (Lemmas 3.2–3.3, eq. 36) in the squarefree case**, which the paper does not use there. Computed
  with the state-dependent common kernel and B⁰ from a backward recursion over 20,000 primes. It gives a reduction of
  0.0248 for moduli ≥ 10 (0.99915 → 0.97437, a real but unneeded improvement) and 0.0256 for m = 7.
- **Conditioning on pure prime-power classes at every prime** (Lemma 2.12 / 2.4 generalized). The fibre weight drops
  from X/(p−1) to (X−1)/(p−2), but γ_p grows by (p−1)/(p−2). Before re-tuning the effect nets to about zero
  (initial stages −0.067, later stages +0.07).

## 3. Conclusion
Each of the three improvements (7 | Q; least odd modulus ≤ 7; least squarefree modulus ≤ 6) is 0.07–0.15 beyond the
distortion method with scalar or joint convex comparison. The losses are structural: the union bound
Σ_{m|R} p^{-e} and the nested worst case of the comparison. Parameter tuning is exhausted. Getting there needs a new
ingredient, not more compute: for example a comparison that exploits CRT independence between the classes of one stage
(non-nested divisor events), or exact finite casework on the {3,5}-smooth (respectively {2,3,5,7}) block, used in place
of the first distortion stages.

## Files
engine.py, check5.py (5|Q), seven.py, tune7.py, ideal7.py (7|Q), minmod.py, minmod2.py, nine.py,
nine2.py, tune9.py, tune9all.py (odd least modulus), sqf.py, sqfjoint.py, tunesqf.py, jopt.py (squarefree).
