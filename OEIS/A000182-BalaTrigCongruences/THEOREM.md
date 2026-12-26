# Periodic patterns in tangent, secant and Glaisher numbers

*Noah Puckett · December 2026 · on conjectures of Peter Bala recorded in OEIS A000182, A000464, A002439, A002114 and A000436*

**In one sentence.** Reduce the tangent numbers, or one of five related trigonometric sequences, modulo any $k$. The result is eventually periodic with period dividing $\varphi(k)$, and the sequence satisfies the Gauss congruences, exactly as Bala conjectured, with one exception: for A000464 the period does *not* always start at $n=1$, and $k=81$ is a counterexample.

## The conjectures

Let $p$ be a prime and $\varphi$ Euler's function. A sequence $a(1),a(2),\dots$ satisfies the **Gauss congruences** if
$$a(np^r)\equiv a(np^{r-1}) \pmod{p^r}\qquad\text{for all } p,\ n,\ r\ge1 .$$
By Dold's criterion this is equivalent to $\exp\big(\sum_n a(n)x^n/n\big)$ having integer coefficients. The *shifted* congruences ask the same of $a_i(n)=a(n+i)$.

| Sequence | Generating function | Result |
|---|---|---|
| A000182, tangent numbers | $\tan x$ | All three of Bala's conjectures, with exactly his stated exceptions |
| A002105 | $T(n)/2^{n-1}$ | Period dividing $\varphi(k)$ |
| A000464 | $\sin x/\cos 2x$ | Shifted Gauss congruences proved. *Pure* periodicity is **false** ($k=81$) and holds when no odd $p^4$ divides $k$ |
| A002439, Glaisher's $T$ | $\sin 2x/(2\cos 3x)$ | Both conjectures |
| A002114, Glaisher's $H'$ | $1/(2(2\cos x-1))$ | Period dividing $\varphi(k)$, Gauss congruences |
| A000436 | $\cos x/\cos 3x$ | Period dividing $\varphi(k)$, Gauss congruences, integrality |

## The idea

Each generating function, after $x\mapsto ix$, is a rational function of $e^x$ with denominators like $e^{4x}+1$. Expand it in powers of $y=e^{cx}-1$. Here is the key fact. **The $k$-th power $y^k$ has every Taylor coefficient divisible by $k!$**, because those coefficients count ordered set partitions. So modulo a prime power $q$, only finitely many powers of $y$ matter, and the $N$-th coefficient becomes a finite sum $\sum_s w_s\,s^N$. Powers $s^N$ modulo $q$ are periodic with period dividing $\varphi(q)$, which gives everything at odd primes. The prime $2$ needs its own argument, because the expansions have denominators that are powers of $2$.

## Tools

**Hurwitz series.** Let $\mathcal H$ be the ring of series $\sum c_N x^N/N!$ with integer coefficients $c_N$ (or $p$-integral ones). It contains every $e^{sx}$ with $s\in\mathbb Z$.

**Lemma 1 (divided powers).** If $h\in\mathcal H$ and $h(0)=0$, then $h^k\in k!\cdot\mathcal H$.

*Proof.* The coefficient of $x^N/N!$ in $h^k$ is a sum over ordered $k$-tuples of disjoint nonempty blocks covering $\{1,\dots,N\}$. Forgetting the order divides by exactly $k!$. $\square$

**Lemma 2 (binomials mod $2^t$).** If $s\ge t+\lfloor\log_2 j\rfloor$, then $\binom{N+2^s}{j}\equiv\binom{N}{j}\pmod{2^t}$.

*Proof.* By Vandermonde's identity. Each extra term contains $\binom{2^s}{i}$ with $1\le i\le j$, whose 2-adic valuation is $s-v_2(i)\ge t$. $\square$

**Lemma 3 (2-adic size of tangent numbers).** With $\tan x=\sum T(n)x^{2n-1}/(2n-1)!$, we have $v_2T(n)=2n-2-v_2(n)$. This follows from $T(n)=2^{2n}(2^{2n}-1)|B_{2n}|/(2n)$ and von Staudt–Clausen.

**Proposition (odd primes).** Let $p$ be odd and $q=p^e$. Suppose $c(N)=N![x^N]\,P(x)\sum_k\alpha_k(e^{cx}-1)^k$, where $P$ is an integer combination of exponentials and $\alpha_k\in\mathbb Z[\tfrac12]$. Then there are integers $s$ and $p$-integral weights $w_s$ with
$$c(N)\equiv\sum_s w_s\,s^N \pmod q\qquad\text{for all }N\ge0 .$$

*Proof.* Once $p^e\mid k!$, Lemma 1 makes the $k$-th term vanish mod $q$. What remains is a finite combination of exponentials. $\square$

**Corollary.** If $a(n)=\pm$-alternating times $c(2n+\delta)$, then at every odd $p$:

1. $a(n)\bmod q$ is periodic with period dividing $\varphi(q)$ from $n\ge\lceil(e-\delta)/2\rceil$. It is periodic from $n=0$ when no $s$ in the sum is divisible by $p$. (Terms with $p\mid s$ die once the exponent reaches $e$. The others are periodic because $(\mathbb Z/q)^\times$ is cyclic of even order.)
2. Every shift $a_i$ satisfies the Gauss congruences at $p$, since the exponents $2(np^r+i)+\delta$ and $2(np^{r-1}+i)+\delta$ differ by a multiple of $\varphi(p^r)$.

Periods at different primes combine by the Chinese remainder theorem, and $\operatorname{lcm}_p\varphi(p^{e_p})$ divides $\varphi(k)$.

## 1. Tangent numbers (A000182)

Bala conjectured: (1) the period divides $\varphi(k)$; (2) the Gauss congruences hold except at $p=2$, $n=1$, $r\in\{1,2\}$; (3) every shift $a_i$ with $i\ge1$ satisfies them.

**Theorem 1.** All three are true.

*Odd $p$.* With $y=e^{2x}-1$, $\tanh x=-\sum_{k\ge1}(-1)^k2^{-k}y^k$, and $T(n)=\pm\,c(2n-1)$. The Proposition and Corollary apply.

*$p=2$.* By Lemma 3, $T(n)$ is divisible by huge powers of 2:

- *Periodicity:* $T(n)\equiv0 \pmod{2^e}$ for large $n$.
- *Gauss:* both $T(2^rn+i)$ and $T(2^{r-1}n+i)$ have $v_2\ge r$ in every case except $i=0$, $n=1$, $r\le2$. There the congruence really fails: $T(2)-T(1)=1$ and $T(4)-T(2)=270\equiv2\pmod 4$. These are exactly Bala's exceptions. $\square$

**A002105** $=T(n)/2^{n-1}$. At odd $q$, the factor $2^{-(n-1)}$ is periodic with period dividing $\varphi(q)$. At $2^e$ the 2-adic valuation $n-1-v_2(n)$ tends to infinity.

## 2. A000464 $=\sin x/\cos 2x$, and a counterexample

**Theorem 2.**
- (a) Every shift $a_i$ with $i\ge0$ satisfies the Gauss congruences.
- (b) $a(n)\bmod k$ has period dividing $\varphi(k)$ from $n\ge\max_p\lceil(e_p-1)/2\rceil$, the maximum over odd $p^{e_p}\,\|\,k$. Modulo powers of 2 it is periodic from $n=0$.
- (c) So pure periodicity from $n=1$ holds whenever no odd $p^4$ divides $k$.
- (d) **It fails for $k=81$.** Here $\varphi(81)=54$ and $a(1)=11$, but $a(1+54j)\equiv65\pmod{81}$ for every $j\ge1$. (The residue 11 does occur again, for example at $n=19$. What fails is $a(n+54)\equiv a(n)$ at $n=1$.) It also fails for $k=625$.

*Odd $p$.* $\sinh x/\cosh 2x=e^x(e^{2x}-1)/(e^{4x}+1)$, and $1/(e^{4x}+1)=\sum_k(-1)^k2^{-k-1}(e^{4x}-1)^k$, so the Proposition applies with $\delta=1$.

*$p=2$.* Expanding $\sec 2x$ with the Euler numbers $E_{2m}$ gives
$$a(n)=\sum_{m=0}^{n}(-1)^{n-m}\binom{2n+1}{2m}4^mE_{2m}.$$
Modulo $2^e$ only $m<e/2$ survive, and Lemma 2 shows each surviving binomial is unchanged when $n\mapsto n+2^{e-1}$. The same comparison, with $2^rn+i$ against $2^{r-1}n+i$, gives the Gauss congruences. Part (d) is a direct computation. $\square$

## 3. Glaisher's $T$ numbers (A002439)

**Theorem 3.** Bala's two conjectures hold. Moreover $a(n)$ is purely periodic modulo every $2^e$ and $3^e$.

*Odd $p$.* $\sinh2x/(2\cosh3x)=(e^{5x}-e^x)/(2(e^{6x}+1))$. Every exponent $s$ in the Proposition is $\equiv\pm1\pmod 6$, so $3\nmid s$ and periodicity mod $3^e$ starts at once.

*$p=2$.* Write $2/(e^{6x}+1)=1-\tanh3x$. Then the generating function is $h\,(1-\tanh3x)$ with $h=(e^{5x}-e^x)/4\in\mathcal H$. Expanding $\tanh 3x$ with tangent numbers, only finitely many terms survive mod $2^e$ (Lemma 3). The surviving binomials are periodic by Lemma 2, and $5^M$ is periodic mod $2^{e+2}$. Both conjectures follow at 2. $\square$

## 4. Glaisher's $H'$ numbers (A002114) and A000436

**Theorem 4.** Both sequences have period dividing $\varphi(k)$ and satisfy the Gauss congruences. Also $\exp\big(\sum A000436(n)x^n/n\big)\in\mathbb Z[[x]]$.

*A002114.* With $u=2(\cosh x-1)=(e^{x/2}-e^{-x/2})^2$ we get Bala's formula
$$(-1)^na(n)=\tfrac12\sum_k(-1)^k\,(2n)![x^{2n}]\,u^k ,$$
and Lemma 1 gives $(2n)![x^{2n}]u^k\in2^k\,k!\,\mathbb Z$. At odd $p$ the Corollary applies. At $p=2$, multiply by 2: terms with $k>e$ vanish mod $2^{e+1}$, and the rest are integer combinations of $s^{2n}$. These are periodic for odd $s$ and eventually $0$ for even $s$.

*A000436.* Since $\cos3x=\cos x\,(2\cos2x-1)$, we have $\cos x/\cos3x=1/(2\cos2x-1)$, so $A000436(n)=2^{2n+1}A002114(n)$. The product of two Gauss sequences is Gauss, and $2\cdot4^n$ is Gauss at odd $p$. At $p=2$ the valuations are already at least $r$. Integrality follows from Dold's criterion. $\square$

## Prior work and checks

- **Kallat** (arXiv:2609.07238) proves these statements for every e.g.f. $G(e^t-1)$ with $G\in\mathbb Z[[y]]$, and trureturing PR #6811 formalizes that theorem in Lean. His theorem already covers A000436: with $y=e^{2x}-1$, $1/(2\cosh2x-1)=(1+y)/(1+y+y^2)$ has integer coefficients in $y$. In the same way it covers $2\cdot$A002114, and so A002114 at odd primes. Section 4 is therefore a second proof of those cases. The expansions of $\tan x$, A000464 and A002439 have coefficients in $\mathbb Z[\tfrac12]$, not $\mathbb Z$, which is where the separate argument at the prime 2 is needed. (Kallat pointed this out by email, 26 December 2026.)
- At odd primes not dividing the conductor, part of this is close to the classical Kummer congruences for Dirichlet $L$-values. The cases $p=2,3$, composite moduli, the shifted congruences, the exact exception set and the counterexample are not off-the-shelf.
- **Numerical checks:** all six sequences computed exactly to $n\approx260$. Periods divide $\varphi(m)$ for all $m\le200$ that the search could reach. The Gauss congruences hold for $p\le13$ and shifts $0$–$5$, failing only at Bala's two stated exceptions.

*Found with substantial help from an AI system (Claude). Not independently refereed. Corrections are welcome.*
