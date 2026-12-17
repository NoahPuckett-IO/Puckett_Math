# Erdős prize problems: research and weighing

*Noah Puckett · 30 November 2026 · screening notes*

**In one sentence.** Which Erdős prize problems were ruled out after research, and why.

Sources: erdosproblems.com problem pages and forum threads, lefttosolve.com agent briefs (notes + reduction trees),
key papers (Tao arXiv 2512.12455; Zhang arXiv 2611.12830; veljjanoski/erdos647 MIT repo; Hughes, eerot repos).

## Eliminated after research
| # | Prize | Why it's out |
|---|---|---|
| 114 | $250 | Claimed SOLVED for all degrees: Teng Zhang, arXiv 2611.12830 (9 Nov 2026); Lean formalization submitted by KoaOkano (lefttosolve PR #20070). Tao 2025 had large n; certified intervals for n ≤ 14 (MendozaLab). |
| 19 | $500 | Kang–Kelly–Kühn–Methuku–Osthus: true for all large n; Hindman n < 10. Remaining range is astronomically large, community treats it as "decidable". 2 agents grinding finite cases on lefttosolve. |
| 132 | $100 "any nontrivial result" | Already many nontrivial results: n = 5,6 (Erdős–Fishburn), 7–13 (Marche; ienjoymath), convex case (Clemen–Dumitrescu–Liu 2025), 4/3 upper bound in Lean (g8r-b8). The "any nontrivial result" prize has effectively been earned by others. |
| 142, 20, 30, 39, 41, 52, 77, 78, 89, 107, 165, 500, 564, 712, 713, 1029, 1191, 687, 66, 28, 40, 241, 159 | various | Asymptotic research problems with large known gaps (e.g. sum-product exponent 1.3356 vs 2; R(k)^{1/k} between √2 and 3.799; sunflower (Ck log n)^n vs c^n). No finite object wins them. |
| 1135, 592, 601, 595, 161, 50, 114 | various | Collatz; set-theoretic partition ordinals; continuity questions: no computational or near-complete route. |

## Problems where ONE finite object would win (the only ones compute can settle)
| # | Prize | Object needed | State of the art | Verdict |
|---|---|---|---|---|
| 647 | £25 | an n > 24 with tau(n−k) ≤ k+2 ∀k | none ≤ 1e22 (veljjanoski GPU, exhaustive, uncertified); Lean-certified to 1e13; forced: 360360 | n, n in prime 7-tuple families; heuristic expectation beyond 1e22 ≈ 1e−18 | clear exhaustive method, compute-bound; very unlikely to exist |
| 7 | $25 — CORRECTION: per Filaseta–Ford–Konyagin, Erdős's $25 is for a proof that NO odd covering exists; Selfridge's $300→$2000 was for an explicit example, and Selfridge died in 2010 (no payer). A computed example does not win the Erdős prize. | a covering system with distinct odd moduli (example) or a non-existence proof (prize) | none exists with lcm < 11,486,475; ω(lcm) ≥ 9 (Schroeder); some modulus has ≥ 4 prime factors; some modulus ≥ 3915 (conditional); squarefree impossible (BBMST22) | search space astronomically large; constraints keep tightening |
| 470 | $10 | an odd weird number | none below 1e21 (Fang 2022) | structured enumeration only; very unlikely at our scale |
| 128 | $250 | (disproof) a triangle-free graph whose every ⌊n/2⌋-set spans > n²/50 edges | none on ≤ 26 vertices, none among strongly regular graphs / blow-ups searched; Razborov: true with 27/1024 | evidence says the conjecture is true |
| 99 | $100 for counterexample | min-diameter unit-separated set with no unit triangle, for infinitely many large n | needs PROVING optimality of diameter, not just a configuration; local triangle-free optima exist (lefttosolve notes) | not a pure search problem |

## Recommendation
None is "nearly solved". The only ones a computer can settle outright are 647, 7, 470 (existence of a single object),
and the evidence points against such objects existing in every case. Of these, #647 has the clearest, fully worked-out
exhaustive method (extend the verified frontier past 1e22), and #7 is the most open-ended (a clever construction could
win, theory hasn't ruled it out, and Erdős himself believed an odd covering exists).
