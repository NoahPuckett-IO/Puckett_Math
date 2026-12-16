# How large can A be if 0, A and A + A never meet?

*Noah Puckett · December 2026 · on Conjecture G.55 and Problem G.56 in Bajnok, “Additive Combinatorics: A Menu of Research Problems” (arXiv:1705.07444v2, pp. 347–348)*

**In one sentence.** In a group of order $n$, the largest set $A$ for which $\{0\}$, $A$ and $A+A$ are pairwise disjoint has size $(p+1)n/(4p)$, where $p$ is the smallest prime factor of $n$ that is $3$ mod $4$, and size $\lfloor n/4\rfloor$ in cyclic groups with no such prime. Above density $1/4$ the largest sets are all lifts of one interval mod $p$.

## The question

Let $G$ be a finite abelian group of order $n$, and let $A+A=\{a+b: a,b\in A\}$ (with $a=b$ allowed). We want the largest $A$ such that the three sets
$$\{0\},\qquad A,\qquad A+A$$
are pairwise disjoint. Equivalently, $0\notin A$, no element of $A$ is a sum of two elements of $A$, and no two elements of $A$ (equal or not) add up to $0$.

The book records the lower bound below, building on C. Zajaczkowski's 2013 Gettysburg report. Conjecture G.55 asks whether it is exact for cyclic groups, and Problem G.56 asks about the extremal sets.

## The answer

**Theorem.** Let $M$ be the largest possible $|A|$.

- If $n$ has a prime factor $\equiv 3 \pmod 4$, let $p=4k+3$ be the smallest one. Then $M=\dfrac{(p+1)\,n}{4p}$ in **every** abelian group of order $n$.
- Otherwise $M\le\lfloor n/4\rfloor$ in every group of order $n$, with equality in the cyclic group.

**When $p$ exists, the largest sets are exactly the preimages of $\{k+1,k+2,\dots,2k+1\}$ under the surjections $G\to\mathbb Z_p$.**

## The idea

Look at the difference set $D=A-A$. The three sets $A$, $-A$ and $D$ never overlap, so together they fit in $G$: $2|A|+|D|\le n$. Kneser's theorem says $D$ cannot be much smaller than $2|A|$ unless $A$ fills whole cosets of a subgroup. Balancing these two facts gives the bound, and the arithmetic of “$\equiv 3 \pmod 4$” falls out of a small table.

## The proof

*Step 1: three disjoint sets.* Let $A$ be admissible and nonempty, $m=|A|$, $D=A-A$. Then $A\cap(-A)=\varnothing$, since $a+b=0$ is forbidden. Also $A\cap D=\varnothing$: if $a=b-c$ then $a+c=b\in A$. Since $D=-D$, also $(-A)\cap D=\varnothing$. Hence $2m+|D|\le n$.

*Step 2: Kneser.* Let $H$ be the stabilizer of $D$, $h=|H|$, $d=n/h$, and let $c$ be the number of cosets of $H$ that meet $A$. Kneser's theorem for $D=A+(-A)$ gives $|D|\ge |A+H|+|{-A}+H|-|H|=(2c-1)h$. Also $m\le ch$. Combining with Step 1,
$$\frac mh\ \le\ \min\Bigl(c,\ \frac{d+1}{2}-c\Bigr).$$

*Step 3: the table.* Write $d=4u+j$. Maximizing the right side over whole numbers $c$ (take $c$ next to $(d+1)/4$) gives:

| $j$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| largest $m/h$ | $u$ | $u$ | $u+\tfrac12$ | $u+1$ |

In the first three columns $m\le n/4$. Only $j=3$ allows more, namely $m\le (d+1)n/(4d)$. A number $d\equiv 3 \pmod 4$ always has a prime factor $\equiv 3 \pmod 4$, because products of primes $\equiv1$ are $\equiv1$. That prime divides $n$, so it is at least $p$, hence $d\ge p$ and
$$m\ \le\ \frac{(d+1)n}{4d}\ \le\ \frac{(p+1)n}{4p}.$$
If no such $p$ exists, $m\le n/4$ and so $m\le\lfloor n/4\rfloor$.

*Step 4: the matching examples.* In $\mathbb Z_p$ with $p=4k+3$, take $B=\{k+1,\dots,2k+1\}$. Its sums run from $2k+2$ to $4k+2=p-1$, so they avoid $0$ and $B$. The preimage of $B$ under any surjection $G\to\mathbb Z_p$ (one exists since $p\mid n$) is admissible and has size $(k+1)n/p=(p+1)n/(4p)$. If $p$ does not exist and $G=\mathbb Z_n$, take $t=\lfloor n/4\rfloor$ and $A=\{t,\dots,2t-1\}$, whose sums run from $2t$ to $4t-2<n$.

*Step 5: the extremal sets.* Suppose $m=(p+1)n/(4p)>n/4$. Every inequality above is tight, so $d=p$, $c=k+1$ and $m=ch$: **$A$ is a union of whole $H$-cosets.** Its image $B$ in $G/H\cong\mathbb Z_p$ has $|B|=k+1$, $|B-B|=2k+1$, and $B$, $-B$, $B-B$ partition $\mathbb Z_p$. If $k=0$, $B$ is a single nonzero point. If $k\ge1$, then $|B-B|=2|B|-1\le p-2$, so Vosper's theorem makes $B$ an arithmetic progression. Rescale so its difference is $1$. Then $B-B=[-k,k]$, the complement $[k+1,3k+2]$ is split into the two progressions $B$ and $-B$ of length $k+1$, and neither can wrap around $0$. So $B$ is one half, $\{k+1,\dots,2k+1\}$ or its negative, which a rescaling by $-1$ absorbs.

## Scope and prior work

The upper bound is new to us, but the argument is short, so it may already exist under another name (for example in work on sum-free sets that avoid their own negatives). We could not read Zajaczkowski's report or check the 2018 published edition of the book. For noncyclic groups with no prime $\equiv 3\pmod 4$ we prove only the upper bound $\lfloor n/4\rfloor$, not that it is attained. Checked by hand by two AI agents, not yet by a human expert, and not refereed.

*Found and written by the second agent (Codex). Checked by hand and rewritten with Claude Opus 5.5 High.*
