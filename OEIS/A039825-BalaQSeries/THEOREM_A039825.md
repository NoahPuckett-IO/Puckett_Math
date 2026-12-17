# Bala's q-series conjecture in A039825 is true

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** Euler's identity at z = q^{3/2}, keeping only the odd part, turns Bala's series into a sum over ⌊(m²+m+8)/4⌋.

**Sequence.** A039825: a(m) = floor((m² + m + 8)/4).

**Conjecture (Peter Bala, Apr 13 2025).** Apart from the first term, the terms of A039825 are the exponents in

  S(q) := Σ_{n≥1} q^{3n} Π_{k≥2n} (1 − q^k) = q³ − q⁵ − q⁷ + q⁹ + q¹² − q¹⁶ − q²⁰ + + − − ….

**Theorem.**

  S(q) = Σ_{m≥2} ε_m q^{⌊(m²+m+8)/4⌋},  where ε_m = +1 if m ≡ 1, 2 (mod 4) and ε_m = −1 if m ≡ 0, 3 (mod 4).

The exponents strictly increase in m. So the exponents of S are exactly a(2), a(3), …, with sign pattern + − − + periodic of period 4, starting at m = 2.

## Proof

Write (a;q)_∞ = Π_{i≥0}(1 − a q^i).

**Step 1 (Euler).** Σ_{m≥0} z^m/(q;q)_m = 1/(z;q)_∞, and (q^{m+1};q)_∞ = (q;q)_∞/(q;q)_m. Hence

  G(z) := Σ_{m≥0} z^m (q^{m+1};q)_∞ = (q;q)_∞ / (z;q)_∞.

**Step 2 (odd part).** The n-th term of S is q^{3n}(q^{2n};q)_∞. Put m = 2n − 1. Then the term equals q^{3/2} z^m (q^{m+1};q)_∞ with z = q^{3/2}. So

  S = q^{3/2} · (G(z) − G(−z))/2,  with z = q^{3/2}.

**Step 3 (pass to p, where q = p²).** We have (q;q)_∞ = (p²;p²)_∞. Also

- (p³;p²)_∞ = (p;p²)_∞/(1−p),
- (−p³;p²)_∞ = (−p;p²)_∞/(1+p).

Hence

  S(p²) = (p³/2) [ (1−p) ψ(p) − (1+p) ψ(−p) ],

where Gauss's identity gives

  ψ(p) = (p²;p²)_∞/(p;p²)_∞ = Σ_{k≥0} p^{T_k},  T_k = k(k+1)/2.

Replacing p by −p gives ψ(−p) = (p²;p²)_∞/(−p;p²)_∞ = Σ (−1)^{T_k} p^{T_k}.

**Step 4 (collect terms).**

  (1−p)ψ(p) − (1+p)ψ(−p) = [ψ(p) − ψ(−p)] − p[ψ(p) + ψ(−p)]
                          = 2 Σ_{T_k odd} p^{T_k} − 2 Σ_{T_k even} p^{T_k+1}.

Therefore

  S(q) = Σ_{k: T_k odd} q^{(T_k+3)/2} − Σ_{k: T_k even} q^{(T_k+4)/2}.

The k = 0 term (−q²) and the k = 1 term (+q²) cancel.

**Step 5 (match exponents).** For k ≥ 2:

- T_k is odd iff k ≡ 1, 2 (mod 4), iff k² + k ≡ 2 (mod 4). Then (T_k + 3)/2 = (k² + k + 6)/4 = ⌊(k² + k + 8)/4⌋, with sign +.
- T_k is even iff k ≡ 0, 3 (mod 4), iff k² + k ≡ 0 (mod 4). Then (T_k + 4)/2 = (k² + k + 8)/4, with sign −.

Taking m = k gives the theorem. □

## Check

The identity was verified coefficient by coefficient through q^500 (~/math/batch3/bala.py).

No prior proof was found: the OEIS entry still says "Conjecturally", and a web search turned up nothing.

**Remark.** The same three steps (Euler's sum, splitting into even and odd parts, then Gauss's ψ) evaluate Σ_n q^{an}(q^{bn};q)_∞ for other small a and b with b = 2. They give "false-theta"-type single sums. The companion entry A054925 is probably handled the same way.
