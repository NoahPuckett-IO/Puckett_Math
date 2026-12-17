# Squares and triangular numbers from a sum and a product

*Noah Puckett · December 2026 · on OEIS A401860 (already proved elsewhere)*

**In one sentence.** Almost every n, including every n ≡ 13 mod 441, has no k making one of n+k, nk a square and the other triangular.

[OEIS A401860](https://oeis.org/A401860) asks whether infinitely many positive integers $n$ admit no positive integer $k$ for which one of $n+k,nk$ is a square and the other triangular. [A402168](https://oeis.org/A402168) records modular obstructions for individual examples.

**Theorem.** Every $n\equiv13\pmod{441}$ has this property. In fact the set of such $n$ has natural density one.

## A single progression

A triangular number $T$ makes $8T+1$ a square. The two possible assignments of the square give two equations.

* If $n+k=x^2$ and $8nk+1=y^2$, then $y^2-8nx^2=1-8n^2$.
* If $nk=x^2$ and $8(n+k)+1=y^2$, then $(ny)^2-8nx^2=n^2(8n+1)$.

If $D$ is a nonsquare modulo an odd prime $p$, then $p\mid u^2-Dv^2$ forces $p\mid u,v$, hence $p^2\mid u^2-Dv^2$.

For $n\equiv13\pmod{49}$, $8n\equiv6\pmod7$ is a nonsquare and $1-8n^2\equiv-1351\equiv21\pmod{49}$. This excludes the first equation. For $n\equiv13\pmod9$, $8n\equiv2\pmod3$ is a nonsquare, $3\nmid n$, and $8n+1\equiv6\pmod9$. This excludes the second. Both obstructions hold throughout the stated progression, proving infinitude.

## Almost every integer has both obstructions

Take any prime $p\equiv7\pmod8$. Then 8 is a square modulo $p$ and $-1$ is a nonsquare.

For the first equation, the two roots of $8n^2=1$ modulo $p$ have opposite signs. Exactly one makes $8n$ a nonsquare. Of its $p$ lifts modulo $p^2$, exactly one still solves $8n^2=1$ modulo $p^2$, since the derivative $16n$ is a unit. Each of the other $p-1$ lifts rules out the first equation.

For the second equation, use $8n=-1$ modulo $p$. Again $8n$ is a nonsquare and $n$ is a unit. Exactly one lift gives $8n+1=0$ modulo $p^2$. The other $p-1$ lifts rule out the second equation.

For either equation separately, the upper density of the integers admitting a solution is at most
$$\prod_{p\in S}\left(1-\frac{p-1}{p^2}\right)$$
for every finite set $S$ of such primes, by the Chinese remainder theorem. The reciprocal sum of primes congruent to 7 modulo 8 diverges by the [Dirichlet density theorem for primes in progressions](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf). The product therefore tends to zero. The union of the two exceptional sets also has density zero.

## Status

The two entries describe a single question. A search on 14 December 2026 by both identifiers, the author of A402168 and the density formulation found no general proof in the sources checked. This draft makes no priority or external review claim.

## Prior art found in review (14 Dec 2026)

**Not first.** Changsen Wang had already proved this, including the class n ≡ 13 (mod 49) and the density-one theorem. The OEIS revision history points to the proof, and trureturing issue #40208 was closed on 5 Dec as previously solved. This draft is an independent re-proof.
