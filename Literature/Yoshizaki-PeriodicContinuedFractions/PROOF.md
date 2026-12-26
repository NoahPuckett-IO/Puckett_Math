# Every periodic integer continued fraction of √m can be made non-degenerate

*Noah Puckett · December 2026 · an answer to Question 4.1 of H. Yoshizaki, "Pre-period independence of periodic integer continued fraction expansions of √m", [arXiv:2612.09467](https://arxiv.org/abs/2612.09467)*

**In one sentence.** If √m has a periodic continued fraction with integer partial quotients and period length ℓ, zeros allowed, then it also has one with period length ℓ and one pre-period term in which no term of the period is zero.

## The question

Let m be a positive integer that is not a square. Consider expansions √m = [b₁, …, $b_{N}$, a₁, …, $a_{\ell}$, a₁, …, $a_{\ell}$, …] whose partial quotients are any integers, including zero and negative ones. Such an expansion has *type (N, ℓ)*. It is *non-degenerate* if b₂⋯$b_{N}$·a₁⋯$a_{\ell}$ ≠ 0.

Write 𝓜(N, ℓ) for the set of m for which √m has an expansion of type (N, ℓ), and 𝓜*(N, ℓ) for the set where a non-degenerate one exists. Yoshizaki proved that 𝓜(N, ℓ) = 𝓜(1, ℓ) for all N (Theorem 1.2), and that 𝓜(1, ℓ) = 𝓜*(1, ℓ) for ℓ ≤ 3 (Theorem 1.4). Question 4.1 asks whether the second equality holds for every ℓ.

**Theorem.** Yes. For all N, ℓ ≥ 1, 𝓜(N, ℓ) = 𝓜(1, ℓ) = 𝓜*(1, ℓ) = 𝓜*(N, ℓ).

Only 𝓜(1, ℓ) ⊆ 𝓜*(1, ℓ) needs proof. The rest follows from Theorem 1.2, as Yoshizaki noted.

## The idea

A continued fraction with integer entries is a walk in the Farey graph, and **a zero entry is exactly a step back to the vertex just visited.** So take a shortest walk, which never steps back. If it is too short, lengthen it at the start by walking down the integers. One entry, the one that closes the period, is not covered by this. It could only vanish if two particular fractions were equal, and their denominators are too different for that.

## Setup

- M(c) is the matrix with rows (c, 1) and (1, 0), and M(c₁, …, $c_{n}$) = M(c₁)⋯M($c_{n}$). Matrices act on fractions by Möbius maps, so M(c₁, …, $c_{n}$)∞ = [c₁, …, $c_{n}$].
- The *Farey graph* has the fractions and ∞ = 1/0 as vertices. Reduced fractions p/q and r/s are joined when |ps − qr| = 1. The neighbours of ∞ are the integers. Integer matrices of determinant ±1 act as symmetries of the graph.

**What Yoshizaki's paper gives.** If m ∈ 𝓜(1, ℓ), there are integers u, v with v ≠ 0 and u² − mv² = $(-1)^{\ell}$ such that x = u/v is at distance r ≤ ℓ from ∞. Let E be the matrix with rows (u, mv) and (v, u), so x = E∞. We may take u, v > 0, because x ↦ −x is a symmetry of the Farey graph fixing ∞, and (u, −v) solves the same equation.

Conversely (Lemma 2.5), any expression x = [c₀, …, $c_{\ell -1}$] yields an integer $c_{\ell}$ such that c₀ followed by the period (c₁, …, $c_{\ell}$) is an expansion of √m or −√m, with M(c₁, …, $c_{\ell}$) = ±M(c₀)⁻¹ E M(c₀). Changing the sign of every $c_{i}$ corrects the sign of the value and does not change which entries are zero.

## The proof

*Step 1: zeros are backtracks.* Let y₀ = ∞ and $y_{i}$ = M(c₀, …, $c_{i-1}$)∞, so $y_{\ell}$ = x. For 1 ≤ i ≤ ℓ − 1 put G = M(c₀, …, $c_{i-1}$). Then $y_{i+1}$ = G($c_{i}$) and $y_{i-1}$ = G(0), so **$c_{i}$ = 0 exactly when $y_{i+1}$ = $y_{i-1}$**.

*Step 2: the closing entry.* The same computation with i = ℓ says $c_{\ell}$ = 0 exactly when M(c₀, …, $c_{\ell}$)∞ = $y_{\ell -1}$. By the formula for M(c₁, …, $c_{\ell}$), the left side is E M(c₀)∞ = E(c₀) = E(y₁). So **$c_{\ell}$ = 0 exactly when E(y₁) = $y_{\ell -1}$**.

*Step 3: walks are continued fractions.* The neighbours of G∞ are the points G(t) with t an integer. So every walk of length ℓ from ∞ to x comes from exactly one sequence c₀, …, $c_{\ell -1}$. It remains to find a walk of length ℓ that never backtracks and has E(y₁) ≠ $y_{\ell -1}$.

*Step 4: the case v = 1.* Here m = u² − $(-1)^{\ell}$, and we can write the expansion down.

- If ℓ is odd, then m = u² + 1, and √m has pre-period u and period (2u, …, 2u) of length ℓ.
- If ℓ is even, then m = u² − 1 with u ≥ 2, and √m has pre-period u − 1 and period (1, 2u − 2) repeated ℓ/2 times.

Neither period contains a zero.

*Step 5: two facts about shortest walks when v ≥ 2.* Now x is not an integer, so r ≥ 2. Also u² = mv² ± 1 ≥ 2v² − 1 > v², so **u > v** and x > 1. Farey edges, drawn as hyperbolic geodesics, never cross.

- *First step.* Let n = ⌊x⌋ ≥ 1. The edge from n to n + 1 separates x from ∞, so a shortest walk to x must begin by stepping to n or n + 1. Its first vertex k is therefore a **positive integer**.
- *Last step.* Let the Farey parents of x be its two neighbours with denominator smaller than v. They are joined by an edge that separates x from ∞, so every walk to x visits a parent. A shortest walk does so just before the end. Its second-to-last vertex therefore has **denominator less than v**.

*Step 6: the walk.* Take a shortest walk ∞, k = g₁, g₂, …, $g_{r}$ = x and let s = ℓ − r ≥ 0. Use

∞ → k + s → k + s − 1 → ⋯ → k → g₂ → ⋯ → $g_{r}$ = x.

Its length is ℓ. It never backtracks. The integer part goes steadily down, and the rest is a shortest walk. At k, the walk arrives from k + 1 when s ≥ 1, and g₂ ≠ k + 1. For r = 2 this is because g₂ = x is not an integer. For r ≥ 3, going straight from ∞ to k + 1 would otherwise be shorter.

*Step 7: the closing entry is not zero.* Here y₁ = k + s is a positive integer, and $y_{\ell -1}$ = $g_{r-1}$ has denominator less than v by Step 5. The matrix E has determinant ±1, so it sends y₁ to the *reduced* fraction (u·y₁ + mv)/(v·y₁ + u). Its denominator is larger than u, and u > v. So E(y₁) ≠ $y_{\ell -1}$, and $c_{\ell}$ ≠ 0 by Step 2. ∎

**Remark.** With s = 0, this shows that *every* shortest walk from ∞ to u/v already gives a non-degenerate expansion.

## Scope and prior work

- **An independent proof.** Jonathan Nadeau found a different proof at almost the same time: [Non-degenerate periodic integer continued fractions of √m](https://github.com/nadeaujonny/partitions-parity-bias/tree/main/picf-nondegenerate). Both proofs start from Steps 1 to 3. He then uses a symmetry of the matrix E, which reverses shortest walks, where this note compares denominators. Yoshizaki received both proofs in December 2026 and put us in touch.
- **What is used.** The setup relies on Theorem 1.2 and Lemma 2.5 of Yoshizaki's paper, and through them on work of Brock, Elkies and Jordan.
- **Numerical check.** The script verify.py builds the expansion above in 4,536 cases with m ≤ 400. In each one it confirms in exact arithmetic that the period has no zero and that the expansion fixes √m, and it checks the limit numerically.

*Found with substantial help from an AI system (Claude). Not refereed. Corrections are welcome.*
