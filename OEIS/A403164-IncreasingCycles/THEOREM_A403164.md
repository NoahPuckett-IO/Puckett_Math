# OEIS A403164: proof of the conjectured generating function

*Noah Puckett · 13 December 2026 · proved by hand*

**In one sentence.** Splitting these permutations by their 3-cycles gives explicit generating functions whose sum is the conjectured one.

**Sequence (A. S. Al Adawi, Dec 3 2026).** a(n) is the number of permutations of [n] that avoid 123 and have all cycles increasing. A cycle is increasing if it can be written (c₁ c₂ … c_k) with c₁ < c₂ < … < c_k.

**Theorem (conjectured in the entry).**

  Σ_{n≥0} a(n) xⁿ = ( (1+3x−2x²−7x³)/√(1−4x²) − (1+x+2x²−3x³) ) / ( 2x(1−x)² ).

More precisely, write r = √(1−4x²) and C = C(x²) = (1−r)/(2x²) for the Catalan generating function at x². Then

  Σ a(n)xⁿ = I + S₁ + S₂,

where
- I = 1/r + (1/r − 1)/(2x) counts the 123-avoiding involutions (no 3-cycle);
- S₁ = x³/(1−x)² · ( 2C / (1 − x²C/(1−x)) − C ) counts those with exactly one 3-cycle;
- S₂ = x⁶C³ / ((1−x)² r) counts those with exactly two 3-cycles.

There are never three or more 3-cycles.

A side result: the number with two 3-cycles is Σ_{3≤k≤n/2} (n−2k+1)·C(2k−3, k−3).

## 0. Tools

**(T1)** π avoids 123 if and only if every entry is a left-to-right minimum (LRmin) or a right-to-left maximum (RLmax). The middle entry of a 123 is neither; conversely, an entry that is neither has a smaller entry before it and a larger entry after it.

Points are written (position, value). Below, "earlier" and "later" refer to positions.

**(T2)** An increasing cycle of length ≥ 4 contains a 123 (see the entry). So every cycle is a fixed point, a 2-cycle, or an increasing 3-cycle (a b c) with a < b < c, π(a) = b, π(b) = c, π(c) = a. The three points are P₁ = (a,b), P₂ = (b,c), P₃ = (c,a).

**(T3) Ballot lemma.** Let W(m,p) be the number of 123-avoiders of [m] in which the values 1..p appear in decreasing order. Then

  Σ_m W(m,p) y^m = y^p C(y)^{p+1}.

*Proof.*
- Taking inverses, W(m,p) also counts 123-avoiders whose first p entries decrease, i.e. whose first p entries are LR-minima.
- The Simion–Schmidt bijection Av(123) → Av(132) preserves the positions and values of LR-minima. So W(m,p) also counts 132-avoiders whose first p entries decrease.
- Write a 132-avoider as α m β, where m is the maximum, every entry of α exceeds every entry of β, and α, β avoid 132.
- For p ≥ 1, either α is empty (then m comes first, and β must have its first p−1 entries decreasing), or |α| ≥ p and α has its first p entries decreasing. A nonempty α with |α| < p is impossible, because the last entry of α is below m.
- So W_p = y·W_{p−1} + y·C·W_p with W₀ = C. Using 1/(1−yC) = C, this gives W_p = yC·W_{p−1}. ∎

**(T4) Two-sided ballot lemma.** Let Z(P,R,q) be the number of 123-avoiders h of [P+q+R] such that:
- the values 1..P appear in decreasing order;
- the last R entries are decreasing and all exceed P.

Then Z(P,R,q) = W(P+q+R, P+R).

*Proof.*
- Pass to g = h⁻¹. Now the first P entries of g decrease, and the top R values appear in decreasing order at positions > P.
- Delete the top R values from g. The result g̃ is a 123-avoider of length P+q whose first P entries decrease.
- A top value can only be the "3" of a 123, since anything later and larger would be a larger top value, which comes earlier. So the top values may be reinserted, in decreasing order, into any slot after position i with P ≤ i ≤ d. Here d is the length of the initial decreasing run of g̃, so the non-top entries before each top value decrease.
- Multiset choice of slots gives Z = Σ_{d≥P} D(P+q, d)·C(d−P+R, R), where D(n,d) = W(n,d) − W(n,d+1).
- Summing by parts and using (T3): Σ_q Z y^q = y^{−P} Σ_{d≥P} C(d−P+R−1, R−1) y^d C^{d+1} = C^{P+1}/(1−yC)^R = C^{P+R+1}.
- By (T3), this is also Σ_q W(P+q+R, P+R) y^q. ∎

## 1. At most two 3-cycles, and how two of them sit

Let (a b c) be an increasing 3-cycle in a 123-avoider.
- P₁ is not an RLmax, because P₂ is later and larger. So P₁ is an LRmin: every position x < a has π(x) > b.
- P₂ is not an LRmin, because P₁ is earlier and smaller. So P₂ is an RLmax: every position x > b has π(x) < c.

Take two such cycles with a < a'.
- Position a < a' carries the value b, so b > b'.
- Position b > b' carries c, so c < c'.
- If c < a', then position c < a' would carry a < b', which is impossible.

Hence a < a' < b' < b < c < c'.

Three cycles would have pairwise increasing points P₃ = (c,a), (c',a'), (c'',a''), which form a 123. ∎

## 2. Exactly one 3-cycle

Let A = [1,a), B = (a,b), C = (b,c), D = (c,n]. The rest of π is an involution τ on A∪B∪C∪D.

**Step 1: allowed pairings.**
- By §1, τ(A) ⊆ C∪D and τ(C∪D) ⊆ A∪B∪C.
- A point in B×C would form a 123 with P₁ and P₂, so it is excluded.
- Because τ is an involution, the possible pairs are A–C, A–D, B–B, B–D and C–C. Write p, q, r for the numbers of A–C, A–D and B–D pairs.
- P₃ is an LRmin iff there are no C→A points, i.e. p = 0. It is an RLmax iff there are no D→B points, i.e. r = 0. So **p = 0 or r = 0**.

**Step 2: point-by-point test with (T1).**

| point type | LRmin? | RLmax? | conclusion |
|---|---|---|---|
| B×B | iff earlier B×B values are larger | never (b, which is later, maps to c) | B–B part is the order-reversing involution of its support |
| C×C | never (a earlier, value b) | iff later C×C values are smaller | same for C |
| B×D, D×B | never | iff later points of the same type are smaller | B–D matching is order-reversing |
| C×A | iff earlier C×A values are larger | never (c later, value a) | A–C matching is order-reversing |
| A×C | then automatic | never | — |

For an A–D pair (u, v = f(u)), the A×D point and the D×A point both reduce to the same condition:

 (★) [u < min A₁ and f has no point SW of (u,v)] **or** [v > max D₂ and f has no point NE of (u,v)].

Here A₁ is the set of A–C rows and D₂ is the set of D-partners of B.

No other constraint arises. In particular, the order in which A₁ and A₃ are interleaved in A, B₀ and B₂ in B, and C₀ and C₁ in C is free, except through (★).

**Step 3: encoding the A–D part.**
- *Case r = 0.* List the A rows in order. Give each A–C row a small value (decreasing, as forced), and give each A–D row its f-value. This word g avoids 123 iff (★) holds, by (T1). Conversely, g determines A₁, f and the interleaving. So the A-part is counted by W(p+q, p).
- *Case p = 0.* Symmetrically, append the B–D rows after the A rows. Counting by (T4) gives Z(0, r, q) = W(q+r, r).

**Step 4: generating functions.** Let y = x² and z = 1/(1−x). In case r = 0, the pieces contribute:
- the 3-cycle: x³;
- the free reversal block B: 1/(1−x);
- the C block, with p of its elements matched to A: Σ_γ C(γ,p)x^γ = x^p z^{p+1};
- the A and D blocks: W(p+q, p)·x^{p+2q}.

So case r = 0 contributes x³ z² Σ_p (yz)^p C^{p+1} = x³ z² C/(1−yzC). Case p = 0 gives the same, and the overlap p = r = 0 is x³ z² C. Hence S₁ = x³z²(2C/(1−yzC) − C). ∎

## 3. Exactly two 3-cycles

By §1 the special elements are ordered a < a' < b' < b < c < c'. Let G₀, …, G₆ be the gaps between them, in order.

**Step 1: allowed pairings.** The LRmin/RLmax test applied to the six special points gives:
- G₀ ↔ G₅∪G₆;
- G₆ ↔ G₀∪G₁;
- G₂ ↔ G₂ and G₄ ↔ G₄;
- G₃ ↔ G₁∪G₃∪G₅;
- G₅ ↔ G₀∪G₁∪G₃.

**Step 2: point-by-point test.** The table test, done as in §2, gives:
- G₁→G₅ points are forbidden: a is earlier with a smaller value (b), and b' is later with a larger value (c').
- G₃→G₃ points are forbidden: a' is earlier with a smaller value (b'), and b is later with a larger value (c).
- G₂ and G₄ are order-reversing involutions of arbitrary size. This is the factor 1/(1−x)².
- The matchings G₁–G₃, G₃–G₅, G₀–G₅ and G₁–G₆ are order-reversing.
- The interleavings inside G₁, G₃ and G₅ are free.
- The G₀–G₆ bijection f satisfies (★), with A₁ = {G₀ rows matched to G₅} and D₂ = {G₆-partners of G₁}.

**Step 3: encoding.** List the G₀ rows, then the G₁→G₆ rows. This word is exactly an h as in (T4) with P = #G₀–G₅ pairs and R = #G₁–G₆ pairs.

**Step 4: counting.** Let s₁₃ = #G₁–G₃ pairs and s₃₅ = #G₃–G₅ pairs. The count is

  x⁶/(1−x)² Σ Z(P,R,q) · C(s₁₃+R, R) · C(s₁₃+s₃₅, s₁₃) · C(P+s₃₅, P) · y^{P+q+R+s₁₃+s₃₅}.

Sum in stages:
- over q, by (T4): C^{P+R+1};
- over R: C^{s₁₃+1};
- over P: C^{s₃₅+1};
- over s₁₃ + s₃₅ = t: a factor 2^t.

Altogether S₂ = x⁶ C³ Σ_t (2yC)^t / (1−x)² = x⁶C³/((1−x)²(1−2yC)), and 1 − 2yC = r. ∎

## 4. Adding up

- **Involutions.** These are the permutations with no 3-cycle. They are counted by C(n,⌊n/2⌋) (Simion–Schmidt, Prop. 3), with generating function 1/r + (1/r − 1)/(2x).
- **Simplifying S₁.** x²C = (1−r)/2, so 1 − x²C/(1−x) = (1−2x+r)/(2(1−x)).
- **Final step.** Substitute this, multiply out over the common denominator 2x(1−x)²r, and use r² = 1 − 4x² to eliminate r². The result is exactly the conjectured expression. A computer-algebra simplification of the difference also returns 0.

**Checks (not part of the proof).** Brute force for n ≤ 15 confirms all of the following:
- the structure theorems of §2 and §3 (verify1.py, verify2.py);
- the class counts: one 3-cycle 1, 2, 6, 12, 28, …; two 3-cycles 1, 2, 8, 14, 41, …;
- the totals: 1, 1, 2, 4, 8, 16, 33, …, 14064.
