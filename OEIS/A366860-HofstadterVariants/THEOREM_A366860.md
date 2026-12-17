# The recurrence a(n) = n − a(⌊a(n−1)/k⌋) grows like c_k·n

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** The ratio a(n)/n converges to the positive root of x² + kx − k = 0.

**Status:** proved by hand, 14 December 2026. Numerics (a(N)/N at N = 10^5) are only a sanity check.

## Statement

**Theorem.** Fix an integer k ≥ 2. Let a(0) = 0 and a(n) = n − a(⌊a(n−1)/k⌋). Then

  a(n)/n → c_k = (√(k² + 4k) − k)/2,

which is the positive root of x² + kx − k = 0.

**OEIS conjectures settled:**

| k | entry | c_k |
|---|---|---|
| 3 | A366860 | (√21 − 3)/2 |
| 4 | A366870 | 2(√2 − 1) |
| 5 | A366871 | (3√5 − 5)/2 |
| 2 | A286389 | √3 − 1 |

The k = 2 case was already known through Dekking's morphism argument combined with Shallit's mechanized proof of Irvine's conjecture (arXiv:2310.14252). The proof below is short, uniform and by hand.

## Proof

### Step 1: the sequence is well defined and slow

Here "slow" means 0 ≤ a(n) ≤ n and a(n) − a(n−1) ∈ {0, 1}. We prove this by strong induction on n. The base is a(0) = 0, a(1) = 1.

Let m_n = ⌊a(n−1)/k⌋. Then m_n ≤ (n−1)/k < n, so a(m_n) is already defined.

Since a(n−1) − a(n−2) ∈ {0, 1}, we get m_n − m_{n−1} ∈ {0, 1}. Hence a(m_n) − a(m_{n−1}) ∈ {0, 1}, and therefore

  a(n) − a(n−1) = 1 − (a(m_n) − a(m_{n−1})) ∈ {0, 1}.

Finally, n − a(n) = a(m_n) ≥ 0.

### Step 2: linear growth

We have n − a(n) = a(m_n) ≤ m_n ≤ (n−1)/k. So a(n) ≥ (1 − 1/k)·n, and m_n → ∞.

### Step 3: the squeeze

Let l = liminf a(n)/n and L = limsup a(n)/n. Then 1 − 1/k ≤ l ≤ L ≤ 1. Put f(x) = 1 − x²/k.

Since m_n = a(n−1)/k + O(1) and a(m_n)/m_n eventually lies in [l − ε, L + ε]:

  a(n)/n = 1 − a(m_n)/n ∈ [1 − (L+ε)²/k − o(1),  1 − (l−ε)²/k + o(1)].

So l ≥ f(L) and L ≤ f(l). Since f is decreasing on [0, ∞), this gives

  L ≤ f(f(L))  and  l ≥ f(f(l)).

### Step 4: f∘f has only one fixed point in [0, 1]

Suppose f(x) = y and f(y) = x with x ≠ y. Subtracting the two equations gives (y² − x²)/k = y − x, so x + y = k ≥ 2. For x, y ∈ [0, 1] this forces x = y = 1, a contradiction. So the only fixed point of f∘f in [0, 1] is c_k, the fixed point of f.

Now look at G(x) = f(f(x)) − x on [1 − 1/k, 1]:

- At the right end, G(1) = f(1 − 1/k) − 1 < 0.
- At the left end, f(x) < 1 implies f(f(x)) > f(1) = 1 − 1/k = x, so G(1 − 1/k) > 0.

So G > 0 on [1 − 1/k, c_k) and G < 0 on (c_k, 1].

The inequality L ≤ f(f(L)) means G(L) ≥ 0, so L ≤ c_k. The inequality l ≥ f(f(l)) means G(l) ≤ 0, so l ≥ c_k. Hence l = L = c_k. ∎

## Remarks

- For k = 1 (Hofstadter's G) Step 4 fails, since 2-cycles with x + y = 1 exist. That case needs the known Beatty formula.
- The empirical discrepancy a(n) − c_k·n stays bounded (in [−1.13, 1.52] for k = 3 and n ≤ 2·10^5). Proving it is bounded is left open.
