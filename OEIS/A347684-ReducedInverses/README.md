# Block differences of reduced modular inverses

*Noah Puckett · December 2026 · on OEIS A347684 and A347687 (already proved elsewhere)*

**In one sentence.** Consecutive blocks satisfy F(n, jn+i) = F(n,i) + 2nj·D(n,i), as conjectured in A347687; this was proved by others before us.

Let $d(u,v)$ be the least absolute value of an inverse of $u$ modulo $v$, with $d(u,1)=0$. For coprime positive integers set
$$F(n,k)=n\,d(n,k)+k\,d(k,n),$$
and otherwise set $F(n,k)=0$. This is [A347684](https://oeis.org/A347684). Its first block in each row is [A347683](https://oeis.org/A347683).

**Theorem.** For $n\ge2$, $1\le i\le n$ and $j\ge0$,
$$F(n,jn+i)=F(n,i)+2njD(n,i),$$
where $D(n,i)=d(i,n)$ for coprime arguments and is zero otherwise. Thus every pair of consecutive blocks gives the same rescaled differences, as conjectured in [A347687](https://oeis.org/A347687). The formula for $D$ itself is credited there to Ridouane Oudra.

## Proof

Coprimality is constant along a residue class, so suppose $\gcd(i,n)=1$. Choose the inverse $v$ of $i$ modulo $n$ in $(-n/2,n/2]$. For $k=jn+i$ set
$$u=\frac{1-kv}{n}.$$
This is an integer and $nu+kv=1$. We claim that $u$ already has least absolute value among inverses of $n$ modulo $k$.

If $v>0$, then $|u|=(kv-1)/n\le k/2$. If $v<0$, we have $2|v|\le n-1$ and $k\ge2$, since $k=1$ would give $v=1$. Therefore
$$2|u|=\frac{2+2k|v|}{n}\le\frac{2+k(n-1)}n\le k.$$
This proves the claim, including the possible tie. Consequently
$$F(n,k)=|1-kv|+k|v|=2k|v|-\operatorname{sgn}(v).$$
The sign depends only on the residue class. Subtracting the value at $k=i$ proves the theorem.

## The boundary row and prior work

At $n=1$ the first value is 0 and all later values are 1. [Left to Solve](https://lefttosolve.com/p/oeis-a347684) already records this obstruction to the unrestricted statement and explicitly separates the unresolved question for $n\ge2$. Its finite check went through row 59. The formula above handles every nondegenerate row and specifies the exceptional row separately. No credit is claimed for the counterexample or the expression for $D$. The two OEIS statements describe one problem.

## Prior art found in review (14 Dec 2026)

**Not first.** The positive identity for n ≥ 2, which is the A347687 conjecture, already has a merged, Lean-accepted proof on Left to Solve (https://lefttosolve.com/p/oeis-a347687).
