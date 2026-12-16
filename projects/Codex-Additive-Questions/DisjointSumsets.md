# The largest set disjoint from its sums and its negatives

*[B. Bajnok, Additive Combinatorics, Conjecture G.55 and Problem G.56, pp. 347–348](https://arxiv.org/pdf/1705.07444v2)*

**In one sentence.** A cyclic group admits such a set larger than one quarter of the group exactly when its order has a prime divisor congruent to three modulo four, and the least such prime determines every maximizer in this case.

## The question

Write $A+A=\{a+b:a,b\in A\}$, allowing $a=b$. In a cyclic group of order $n$, how large can $A$ be if $\{0\}$, $A$ and $A+A$ are pairwise disjoint?

**Answer.** Let $p$ be the smallest prime divisor of $n$ congruent to $3$ modulo $4$, when there is one. The maximum is
$$
\begin{cases}
(p+1)n/(4p)&\text{if such a prime exists},\\
\lfloor n/4\rfloor&\text{otherwise}.
\end{cases}
$$
The upper bound holds in every finite abelian group of order $n$. When $p$ exists, equality holds in every such group. Write $p=4k+3$. All maximizers then arise by taking the inverse image of $\{k+1,\ldots,2k+1\}$ under a surjective homomorphism to the group of order $p$.

## The idea

The difference set misses both $A$ and $-A$. Its translation symmetries partition the group into equal parts. Counting the parts meeting $A$ keeps an integer constraint that would be lost in a density estimate alone.

## Proof

*Reserve space for the differences.* The empty set satisfies the bound. Otherwise put $m=|A|$ and $D=A-A$. Since $0\notin A+A$, we have $A\cap(-A)=\varnothing$. An equality $a=b-c$ with $a,b,c\in A$ would give $a+c=b$, which is forbidden. Thus $D$ misses $A$ and, by symmetry, $-A$.

*Count occupied cosets.* Let $H=\{x:D+x=D\}$, $h=|H|$, $d=n/h$, and let $c$ count the cosets of $H$ meeting $A$. Apply [Kneser's addition theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf) to the nonempty sets $A$ and $-A$. Both have size $ch$ after adding $H$, so
$$
(2c-1)h\le |D|\le n-2m,\qquad m\le ch.
$$
Hence $m/h\le\min(c,(d+1)/2-c)$. For $d=4u+j$ the largest right side over integer $c$ is obtained next to $(d+1)/4$.

| Remainder $j$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Largest value | $u$ | $u$ | $u+1/2$ | $u+1$ |

Only the last column permits $m>n/4$. Then $d$ has a prime factor congruent to three modulo four, since it is odd and a product of primes congruent to one would be congruent to one. Therefore $d\ge p$ and
$$
m\le (1+1/d)n/4\le (1+1/p)n/4.
$$
If there is no such prime, integrality gives the claimed bound.

*Attain the bound.* The cyclic lower bound is already in Corollary G.54 of the source, following work of C. Zajaczkowski. With no such prime take $t=\lfloor n/4\rfloor$ and use the interval $[t,2t-1]$, empty if $t=0$. For positive $t$ its sums lie between $2t$ and $4t-2<n$.

When $p$ exists, use $[k+1,2k+1]$ modulo $p$. Its sums range from $2k+2$ to $4k+2=p-1$. Every finite abelian group whose order is divisible by $p$ maps onto the cyclic group of order $p$ by its cyclic factor decomposition. Taking the full inverse image preserves the exclusions and gives the stated size.

*Identify the equality cases.* For $m=(1+1/p)n/4$, the inequalities force $d=p$, $c=k+1$ and $m=ch$. Thus $A$ contains each occupied coset in full. Its image $B$ in the quotient satisfies $|B-B|=2k+1$, by equality in both bounds on $D$. Also $B,-B,B-B$ partition the quotient, since their full inverse images partition the original group.

For $k=0$ a nonzero singleton gives the result after scaling. Otherwise $|B|=|-B|\ge2$ and $|B-B|=2|B|-1\le p-2$. [Vosper's theorem](https://arxiv.org/pdf/1501.06419#page=10) makes $B$ an arithmetic progression. Scale its difference to one. The complement of $[-k,k]=B-B$ is the interval $[k+1,3k+2]$. The two disjoint intervals $B$ and $-B$ each have length $k+1$ and cannot cross zero. They are exactly the two halves. Negation exchanges them, and the surjection absorbs both scaling and negation.

## Scope

The equality classification above one quarter does not decide the noncyclic maximum when the order has no prime divisor congruent to three modulo four. No claim of priority is made.

*Proof and exposition developed with OpenAI Codex. This draft has not been refereed.*
