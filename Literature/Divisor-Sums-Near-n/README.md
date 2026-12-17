# Almost no n have a sum of distinct divisors just below n

*Noah Puckett · December 2026 · a uniform version of a remark by Benkoski and Erdős (1974)*

**In one sentence.** For any offset h(n) = o(n), the integers n with a sum of distinct divisors in [n − h(n), n) have density zero.

**Known for fixed offsets.** In the last paragraph of [On Weird and Pseudoperfect Numbers, p. 622](https://www.renyi.hu/~p_erdos/1974-24.pdf#page=6), S. J. Benkoski and P. Erdős (1974) state without proof that for each fixed integer $t>0$, the integers $n$ for which $n-t$ is a sum of distinct divisors of $n$ have density zero. Taking $t=1$ answers [Melfi's question](https://mathoverflow.net/questions/519616) about [A125225](https://oeis.org/A125225).

**Uniform version.** Let $h(n)\ge1$ with $h(n)=o(n)$. The set of integers $n$ for which some sum of distinct positive divisors of $n$ lies in $[n-h(n),n)$ has natural density zero.

The offset may depend on $n$. Even the union over all integer offsets from 1 through $h(n)$ has density zero. The fixed-offset statement alone would only justify a finite union with a fixed upper limit.

Dividing the sum by $n$ turns its terms into reciprocals of distinct divisors. When there is a gap in the prime factors of $n$, the small denominators lie on a common grid and the large denominators contribute too little to bridge even half a grid step.

## 1. One gap rules out a whole interval

Choose integers $K\ge 2$ and $y\ge 2$. Write
$$m_y(n)=\prod_{p\le y}p^{v_p(n)},\qquad
T_y(n)=\sum_{\substack{d\mid n\\d>y^K}}\frac1d.$$

Call the scale $y$ good for $n$ if

1. no prime in $(y,y^K]$ divides $n$,
2. $m_y(n)\le y^{K/2}$, and
3. $T_y(n)<\tfrac12 y^{-K/2}$.

Every divisor $d\le y^K$ of $n$ then divides $m_y(n)$. A sum of reciprocals of these divisors strictly below 1 is at most $1-1/m_y(n)$. Even adding every remaining reciprocal leaves the sum below
$$1-\frac1{m_y(n)}+\frac12 y^{-K/2}\le 1-\frac12 y^{-K/2}.$$

The map $e\mapsto n/e$ permutes the divisors, and $e/n=1/(n/e)$. Hence every distinct-divisor sum strictly below $n$ misses $n$ by at least $\tfrac12 n y^{-K/2}$.

## 2. Bounding the exceptional density

We show that for any $\varepsilon>0$ a **fixed finite** list of scales leaves upper density less than $\varepsilon$ without a good scale. The order of choices matters because the final bound on the gap must be uniform in $n$.

Choose $n$ uniformly from $1,\ldots,N$. All scales stay fixed as $N\to\infty$. Write $G_y$ for condition 1. By the Chinese remainder theorem its limiting probability is
$$q_y=\prod_{y<p\le y^K}(1-1/p).$$

We need a positive lower bound for $q_y$ that depends only on $K$. For every integer $z\ge2$,
$$\sum_{p\le z}\frac{\log p}{p-1}
\le 2\sum_{p\le z}\frac{\log p}{p}
\le \frac4z\log(z!)\le4\log z.$$
The middle inequality counts multiples of each prime in $z!$, using $\lfloor z/p\rfloor\ge z/(2p)$. Since $-\log(1-1/p)\le1/(p-1)$, taking $z=y^K$ gives
$$-\log q_y\le \frac1{\log y}\sum_{p\le y^K}\frac{\log p}{p-1}\le4K.$$

The same estimate controls the small prime factors when a gap occurs.
$$\lim_{N\to\infty}\mathbb E[1_{G_y}\log m_y(n)]
=q_y\sum_{p\le y}\frac{\log p}{p-1}\le 4q_y\log y.$$
Indeed, expand $v_p(n)$ as the sum of indicators of $p^a\mid n$. Each joint probability tends to $q_y/p^a$ by coprimality and is at most $1/p^a$, justifying summation. Markov's inequality now bounds the limiting upper probability of a gap failing condition 2 by $8q_y/K$.

For condition 3 we need no independence. Uniformly in $N$,
$$\mathbb E T_y(n)\le\sum_{d>y^K}d^{-2}\le y^{-K},\qquad
\Pr(T_y(n)\ge\tfrac12 y^{-K/2})\le 2y^{-K/2}.$$

Choose $K$ large and take $J$ scales $y_1,\ldots,y_J$ with $y_{j+1}>y_j^K$. Put $Q=\sum_j q_{y_j}\ge Je^{-4K}$. The gap events are independent in the limiting distribution by the Chinese remainder theorem because their prime intervals are disjoint. The number of gaps therefore has limiting mean $Q$ and variance at most $Q$.

* By Chebyshev, the limiting probability of fewer than $Q/2$ gaps is at most $4/Q$.
* By Markov, the upper limiting probability that at least $Q/2$ gaps fail condition 2 is at most $16/K$.
* By the union bound, the probability that any scale fails condition 3 is at most $2\sum_j y_j^{-K/2}$.

Outside these events at least one good scale remains. Make the three errors together less than $\varepsilon$ by choosing first $K$, then $J$, then sufficiently large scales. Only the gap events were treated as independent.

## 3. Conclusion

For these fixed choices every integer with a good scale has a forbidden interval immediately below $n$ of length at least $cn$, where $c=\tfrac12 y_J^{-K/2}>0$. Eventually $h(n)<cn$, so the exceptional integers have upper density at most $\varepsilon$. Letting $\varepsilon$ decrease to zero proves the theorem.

The strict upper endpoint is essential. An exact sum of $n$ could already come from the small denominators and would escape the grid argument. The result therefore does not give a zero-density conclusion for semiperfect numbers.

## Prior work and status

The reciprocal decomposition also appears in Benkoski and Erdős, equations (16) and (17). Their lemma concerns multiples of a fixed weird number. Here we estimate how often a suitable gap occurs as the integer varies. [The density of sums of distinct divisors](https://arxiv.org/abs/2609.25446) fixes the target sum itself, a different quantifier.

The literature check on 14 December 2026 found the fixed-offset statement above. I found no earlier statement of this uniform version in the sources checked. This note makes no priority claim and does not count as an open-problem closure.
