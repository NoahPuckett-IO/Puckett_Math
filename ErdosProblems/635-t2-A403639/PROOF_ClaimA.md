# Claim A holds for evens with prime odd part (Erdős #635, t = 2)

*Noah Puckett · December 2026 · a partial result toward OEIS A403639*

**In one sentence.** All evens of the form 2^a p up to n can be matched to distinct odd neighbors, so such independent sets have at most ⌈n/2⌉ elements.

**Partial result.** Let $n$ be a positive integer. Join two distinct vertices $x,y\in[1,n]$ when $|x-y|\ge2$ and $|x-y|$ divides both. Suppose $S$ is independent and each even member of $S$ has the form $2^a p$ with $a\ge1$ and $p$ an odd prime. Then
$$|S|\le \lceil n/2\rceil.$$

In fact, **all** the evens of this form in $[1,n]$ can be matched to distinct odd neighbors. No independence assumption on the evens is needed for the matching.

## The assignment

Write $M_a=2^a-1$ and $F_a=2^a+1$. The two possible odd neighbors of $x=2^a p$ are
$$L(x)=M_a p,\qquad U(x)=F_a p,$$
with the second available only if it is at most $n$. Indeed, an odd difference dividing $x$ and greater than one must be $p$.

Group the evens by $L(x)$. In each group give the largest even its lower neighbor and give every other even its upper neighbor. Call these latter evens *moved*. For example, at $n=28$, the evens 24 and 28 both have lower neighbor 21. The assignment gives 21 to 28 and 27 to 24.

If $x=2^a p$ moves, there is a larger $y=2^b q$ with
$$M_a p=M_b q,\qquad q>p,\qquad b<a.$$
Here $q>p$ follows by subtracting the common lower neighbor. The equality then gives $b<a$. Since $M_a>2M_b$, we have $q>2p$, so
$$U(x)=L(x)+2p<L(x)+q=y\le n.$$
In particular the move always stays inside the interval. Also $p\mid M_b$ since $p,q$ are distinct primes. Thus $b\ge2$ and $a\ge3$.

It remains to prove that a moved upper neighbor cannot collide with any assigned neighbor. The next two observations separate smaller and larger exponents.

## 1. A moved upper neighbor misses both labels at every larger exponent

Suppose $2^b q$ moved. The preceding argument gives $q\mid M_c$ for some $c<b$, hence $q\le 2^{b-1}-1$.

Suppose for some $a>b$ that
$$F_b q=(2^a+\epsilon)p,\qquad \epsilon\in\{-1,1\}.$$
The coefficient on the right exceeds $F_b$ since $b\ge3$, so $p<q$. Consequently $p\mid F_b$. Put $D=F_b/p$. Then $2^a+\epsilon=Dq$. Since $D$ divides both coefficients, it divides
$$2^{a-b} F_b-(2^a+\epsilon)=2^{a-b}-\epsilon.$$
It follows that
$$2^a-1\le Dq\le (2^{a-b}+1)(2^{b-1}-1)<2^a-1,$$
where the last inequality follows by expansion and $a\ge b+1$. This is impossible.

## 2. A moved upper neighbor misses the lower labels at smaller exponents

Suppose $2^a p$ moved because $M_a p=M_b q$ with $b<a$ and $q>p$. Assume also that
$$F_a p=M_c r,\qquad c<a,$$
where $r$ is an odd prime. Then $r>p$. Cancelling the common factors in each equality gives
$$p=\frac{M_b}{\gcd(M_a,M_b)}
  =\frac{M_c}{\gcd(F_a,M_c)}.$$

Put $g=\gcd(a,b)$. The Euclidean algorithm gives $\gcd(M_a,M_b)=M_g$. Since $p>1$, $g$ is a proper divisor of $b$ and $g\le b/2$. Hence
$$p=\frac{2^b-1}{2^g-1}\ge 2^{b/2}+1.$$
But $p$ divides both $M_b$ and $M_c$, so it divides $M_{\gcd(b,c)}$. If $b$ did not divide $c$, the latter number would be at most $2^{b/2}-1$. Thus $b\mid c$.

If $c=b$, the two denominators in the expression for $p$ coincide. Their common value divides both $M_a$ and $F_a$, so it equals 1. We would have $q=M_a$ and $r=F_a$ both prime. One is divisible by 3 and both exceed 3 since $a\ge3$.

If $c>b$, then $c\ge2b$. Put $D=\gcd(F_a,M_c)$ and $h=\gcd(a,c)$. Modulo $D$ we have $2^a=-1$ and $2^c=1$. By Bézout's identity $2^h$ is congruent to $1$ or $-1$ because 2 is invertible modulo the odd integer $D$. If $h=c$ then $c\mid a$, forcing $D=1$. Otherwise $h\le c/2$. In either case $D\le 2^{c/2}+1$. Therefore
$$2^b-1\ge p=\frac{2^c-1}{D}\ge 2^{c/2}-1\ge 2^b-1.$$
Equality forces $c=2b$, $p=M_b$ and $D=F_b$. The first formula for $p$ then gives $\gcd(a,b)=1$. Yet $F_b$ divides $F_a$, so $b\mid a$. Indeed, writing $a=tb+s$ with $0\le s<b$ gives $(-1)^t2^s\equiv-1\pmod{F_b}$, impossible for $0<s<b$. This contradicts $b\ge2$ and $\gcd(a,b)=1$.

## Conclusion

Equal upper labels at the same exponent come from the same even. An upper and a lower label at the same exponent would require $F_a p=M_a q$, hence $M_a\mid p$ by coprimality. For a moved even $p\le M_b<M_a$, so this too is impossible. The two observations exclude every collision at different exponents, and the construction keeps lower labels distinct.

Every selected even therefore excludes a different odd from $S$. There are $\lceil n/2\rceil$ odds in total, proving the stated bound.

## Why the same rule fails for composite odd parts

Take the independent evens $24,42,54$ in $[1,54]$. Their pairwise differences $18,30,12$ divide neither endpoint of the corresponding pair. Both 24 and 42 have lower neighbor 21, so the rule sends 24 to 27. But 27 is already the lower neighbor of 54. We can repair this example by sending 54 to $54-3=51$. The proof above gives no general way to make these repairs simultaneously.

This leaves Claim A open for unrestricted odd parts. See the [reduction](NEXT_STEPS.md), [Erdos problem 635](https://www.erdosproblems.com/635), [discussion](https://www.erdosproblems.com/forum/thread/635) and [A403639](https://oeis.org/A403639).

## Prior work and scope

The [working report for problem 635](https://www.erdosproblemaday.com/report/635) already gives a Hall reduction and finite checks. The result here is an explicit matching for the restricted family above, for every $n$. The [check](scripts/check_prime_matching.py) tests the assignment through 200,000. It does not test the full conjecture. This partial result is excluded from the closure count.
