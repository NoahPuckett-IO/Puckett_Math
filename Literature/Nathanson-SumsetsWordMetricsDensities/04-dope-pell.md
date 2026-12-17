# A Pell witness for the positive-rational square-root case

*Noah Puckett · December 2026 · on Conjecture 17 of Alon, Kravitz and O'Bryant (arXiv:2205.09302)*

**In one sentence.** In the positive-rational square-root case, a Pell equation shows that equivalent triples must have the same square.

**Partial only.** [Alon, Kravitz and O'Bryant, Conjecture 17](https://arxiv.org/pdf/2205.09302#page=13) concerns equality of the sets of all derivative vanishing patterns at ordered triples for every exact degree. The paragraph after the conjecture singles out square roots of positive rationals.

Suppose $\lambda^2=p/q$ with $p,q$ coprime positive integers and $p/q$ nonsquare. Then equivalence of $(0,1,\lambda)$ and $(0,1,\mu)$ forces $\mu^2=p/q$.

Indeed $pq$ is nonsquare. By Pell's theorem take positive integers $u,v$ with $u^2-pqv^2=1$. Squaring the unit if needed gives $u$ odd and $v$ even, since the squared coefficients are $1+2pqv^2,2uv$. Put
$$2b-1=u+pv,\qquad 2a-1=u+qv.$$
These are odd integers exceeding one. Expanding gives
$$q(2b-1)^2-p(2a-1)^2=q-p,\qquad
\frac{b(b-1)}{a(a-1)}=\frac pq.$$

Take $N=\max(a,b)$ and
$$P(X)=X^N-\frac{N(N-1)}{a(a-1)}X^{N-2}.$$
For $2\le t\le N$,
$$P^{(N-t)}(X)=\frac{N!}{t!}X^{t-2}\left(X^2-\frac{t(t-1)}{a(a-1)}\right).$$
Thus the order $N-a$ derivative vanishes at 1 and the order $N-b$ derivative vanishes at $\lambda$. The pattern at zero forces every polynomial with that row to have exactly the two indicated nonzero coefficients, since the derivatives there read out factorial multiples of the coefficients. Normalizing to monic, the vanishing at 1 fixes the second coefficient uniquely. Hence any polynomial realizing the same matrix at the second triple equals $P$ up to scale. Since $\mu\ne0$, the last vanishing forces the claimed square. The two possible values are conjugate and give equivalent triples by the field automorphism observation in the source.

**Check.** For $p/q=2$, $(u,v)=(3,2)$ gives $a=3,b=4$. The witness $X^4-2X^2$ vanishes at $\pm\sqrt2$, with first derivative zero at 1. Reflection of the ordered triple is unnecessary. The argument allows $b<a$ as well.

This leaves arbitrary algebraic parameters unresolved. [Bisain](https://arxiv.org/abs/2209.13811) resolves the generic classification, a different conjecture. Do not count this case.
