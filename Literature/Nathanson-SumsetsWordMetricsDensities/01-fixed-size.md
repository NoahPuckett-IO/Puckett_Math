# More sums than differences, at every size from 32 on

*Noah Puckett · December 2026 · on Problem 7 of M. B. Nathanson, “Problems in additive number theory, V” (p. 136)*

**In one sentence.** For each $k\ge32$ there are infinitely many genuinely different $k$-element sets of integers with more sums than differences.

## The question

A finite set $X$ of integers is *sum-dominant* (an MSTD set) if $|X+X|>|X-X|$. Two sets count as the same if an affine map $x\mapsto ax+b$ carries one onto the other. Problem 7 fixes the size $k$ first and asks for infinitely many inequivalent sum-dominant sets of that size. Known constructions give infinitely many sizes, but they do not pin down one size.

## The answer

**Theorem.** For every integer $k\ge32$ there are infinitely many pairwise affinely inequivalent sets $X\subseteq\mathbb Z$ with $|X|=k$ and $|X+X|>|X-X|$.

## The idea

Take a small sum-dominant set and stack copies of it in rows, far apart, so that the rows never interfere. Sums and differences of a grid behave like a product, so the grid is sum-dominant too. To hit an exact size, we leave one row slot empty and drop a *partial* row into it. The partial row lands on sums and differences that the full rows already produce, so it changes nothing except the size.

## The construction

**The seed.** The classical eight-point set
$$A=\{0,2,3,4,7,11,12,14\}$$
has $|A+A|=26$ (only $1,20,27$ are missing from $[0,28]$) and $|A-A|=25$ (only $\pm6$ and $\pm13$ are missing from $[-14,14]$).

**The rows.** Write $k=8m+s$ with $0\le s<8$, so $m\ge4$. Let
$$J=\{0,1,3,4,5,\dots,m\}=[0,m]\setminus\{2\}.$$
This set has $m$ elements and the same sums and differences as the full interval: $J+J=[0,2m]$ and $J-J=[-m,m]$. (The only hard cases are $2=1+1$ and $2=3-1$.)

**The set.** Pick any $s$-element subset $C\subseteq A$ and any integer $q>28$. Put
$$X_q=(A+qJ)\ \cup\ (C+2q).$$
Think of $X_q$ as rows $0,1,3,\dots,m$, each a copy of $A$, plus a partial copy $C$ sitting in the empty row $2$.

## Why it works

**Size.** Since $q>28$ exceeds the width of $A$, the rows do not overlap, so $|X_q|=8m+s=k$.

**Sums.** The full rows give row indices $J+J=[0,2m]$, and each row of sums is all of $A+A$. The partial row only adds sums $C+A\subseteq A+A$ in rows already present. So
$$|X_q+X_q|=26\,(2m+1).$$

**Differences.** In the same way, the rows are $J-J=[-m,m]$, each a full copy of $A-A$, and the partial row adds nothing new. So
$$|X_q-X_q|=25\,(2m+1).$$
Since $q>28$, distinct rows of sums or differences never overlap: each spans fewer than $q$ integers.

**Inequivalence.** In every $X_q$ the smallest gap between two elements is $1$ (between $2$ and $3$). An affine bijection multiplies all gaps by $|a|$, so any equivalence between two of these sets has $|a|=1$. Such a map preserves the diameter, and the diameter of $X_q$ is $mq+14$. So different values of $q$ give inequivalent sets. $\blacksquare$

## Remarks

- The bound $32$ comes only from needing $m\ge4$. The method does not determine the least size with infinitely many classes.
- Below $n$, this gives at least about $n/m$ inequivalent sets of size $k$ inside $[0,n]$.

**Related work.** Hegarty (2007) studies base expansions, translates and deletions, and the seed and the product idea are classical. What is new here is the redundant partial row, which handles every residue of $k$ mod $8$ at a fixed size.

*Found with substantial help from an AI system (Claude). Not independently refereed. Corrections are welcome.*
