# OEIS A054925: Bala's q-series conjecture

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** The even part of the q-binomial theorem at z = q^{3/2} and Gauss's ψ give the conjectured exponents ⌈n(n−1)/4⌉.

**Status:** proved by hand, 14 December 2026. The script checks the identity to q^400 as a sanity check only.

## Statement

**Conjecture (Bala, Apr 2025).** Apart from the first term, the terms of A054925, a(n) = ⌈n(n−1)/4⌉, are the exponents in

  S(q) = Σ_{n≥0} q^(3n)·Π_{k≥2n+1}(1 − q^k) = 1 − q − q² + q³ + q⁵ − q⁸ − q¹¹ + + − − …

**Theorem.** Let T_k = k(k+1)/2. Then

  S(q) = Σ_{k≥0} ε_k·q^⌈T_k/2⌉,

where ε_k = +1 for k ≡ 0, 3 (mod 4) and ε_k = −1 for k ≡ 1, 2 (mod 4).

The exponents ⌈T_k/2⌉ = ⌈k(k+1)/4⌉ = A054925(k+1) are strictly increasing, so nothing cancels. This proves the conjecture, together with the sign pattern + − − +.

## Proof

Factor out the full product:

  S = (q;q)_∞ · Σ_n q^(3n)/(q;q)_{2n}.

By the q-binomial theorem, Σ_m z^m/(q;q)_m = 1/(z;q)_∞. Keeping only the even m and taking z = q^(3/2) gives

  S = ½·(q;q)_∞·[1/(q^(3/2);q)_∞ + 1/(−q^(3/2);q)_∞].

Now put q = p². This is formal in p. Use (p;p²)_∞ = (1−p)·(p³;p²)_∞ and Gauss's identity ψ(p) = Σ_k p^(T_k) = (p²;p²)_∞/(p;p²)_∞. Then

  (p²;p²)_∞/(p³;p²)_∞ = (1−p)·ψ(p),
  (p²;p²)_∞/(−p³;p²)_∞ = (1+p)·ψ(−p).

Therefore

  2S = (1−p)·ψ(p) + (1+p)·ψ(−p)
     = Σ_k p^(T_k)·(1 + (−1)^(T_k)) − Σ_k p^(T_k+1)·(1 − (−1)^(T_k)).

So in powers of q:

- T_k even gives the term +q^(T_k/2).
- T_k odd gives the term −q^((T_k+1)/2).

Finally, T_k is even exactly when k ≡ 0, 3 (mod 4). ∎

This is the same method as for the companion series A039825 (Puckett_Math project 29).
