# OEIS A398180: all five conjectures

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** All five of Granvik's identifications, for the diagonal, the columns, the subdiagonal and the row sums, are proved.

**Status:** proved by hand, 14 December 2026. checks4.py is only a sanity check (n ≤ 14).

## The triangle

T(n, 1) = 1, and T(n, k) = (n−1)·Σ_{i=1}^{n−1} T(n−i, k−1) for 2 ≤ k ≤ n. Also T(m, k) = 0 for k > m.

**Conjectures (Mats Granvik, Aug 2026):**

1. The diagonal is A000142.
2. The second column is A000290.
3. The subdiagonal T(n, n−1) is A125062.
4. The row sums are A193657.
5. Σ_k (−1)^(n+k)·T(n+3, k) = A000255(n).

## (1) Diagonal and (2) second column

**Diagonal.** In T(n, n) only the term i = 1 survives, since T(n−i, n−1) = 0 for i ≥ 2. So T(n, n) = (n−1)·T(n−1, n−1) = (n−1)!.

**Second column.** T(n, 2) = (n−1)·Σ_{i=1}^{n−1} 1 = (n−1)².

## (3) Subdiagonal

Let d_n = T(n, n−1). Only i ∈ {1, 2} contribute, so

  d_n = (n−1)·(d_{n−1} + (n−3)!) for n ≥ 3, with d_2 = 1.

The e.g.f. of A125062 is (1 + x·log(1/(1−x)))/(1−x). Hence

  e_m := A125062(m) = m!·(1 + H_{m−1}) for m ≥ 1.

This satisfies e_m = m·(e_{m−1} + (m−2)!):

  m·[(m−1)!·(1 + H_{m−2}) + (m−2)!] = m!·(1 + H_{m−2} + 1/(m−1)) = m!·(1 + H_{m−1}).

Also e_1 = 1 = d_2. So d_n = A125062(n−1).

## (4) Row sums

Let r_n = Σ_k T(n, k) and s_n = r_1 + … + r_n. Summing the recurrence over k gives

  r_n = 1 + (n−1)·s_{n−1}.

Let c_N = A002627(N), defined by c_N = N·c_{N−1} + 1 and c_0 = 0.

**Claim:** s_N = c_N for all N. This holds at N = 0. If s_{N−1} = c_{N−1}, then

  s_N = s_{N−1} + 1 + (N−1)·s_{N−1} = N·c_{N−1} + 1 = c_N.

So r_n = 1 + (n−1)·c_{n−1} = c_n − c_{n−1}. That is A193657(n−1), which is defined as the first difference of A002627.

## (5) Alternating sums

Let α_N = Σ_k (−1)^k·T(N, k) and σ_N = α_1 + … + α_N. In the same way,

  α_N = −1 − (N−1)·σ_{N−1},
  σ_N = −(N−2)·σ_{N−1} − 1.

**Claim:** for N ≥ 2, (−1)^(N+1)·σ_N = D_{N−2}, where D_n is the derangement number. Both sides satisfy x_N = (N−2)·x_{N−1} + (−1)^N, and they agree at N = 2.

Therefore

  (−1)^n·α_{n+3} = (n+2)·D_n − (−1)^n = D_{n+1} + D_n.

Here we used D_{n+1} = (n+1)·D_n + (−1)^(n+1).

Finally, u_n := D_{n+1} + D_n satisfies the defining recurrence of A000255:

  n·u_{n−1} + (n−1)·u_{n−2} = n(D_n + D_{n−1}) + (n−1)(D_{n−1} + D_{n−2}) = D_{n+1} + D_n = u_n,

using D_m = (m−1)(D_{m−1} + D_{m−2}). The initial values u_0 = u_1 = 1 also match. ∎
