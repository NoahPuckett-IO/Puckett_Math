# Positive density with a prescribed terminal sphere

**Partial.** [Nathanson, Problem 17](https://www.theoryofnumbers.com/melnathanson/pdfs/nath2011-139.pdf#page=13) asks for the greatest density, and in particular for the largest growth exponent. The exponent is 1, attained. The density optimum for general radius remains open in this draft.

Write $T=\pm W$ for the requested finite symmetric nonzero sphere and $h=r-1$. We want exactly $\mathbb Z\setminus T$ in the ball of radius $h$. For $h=1$ take all positive integers except $W$. Otherwise choose $h$ distinct primes larger than $\max W$, with product $M$. Include every positive multiple of $M$. All further letters will be supported on at most one coordinate modulo these primes. A forbidden word of length at most $h$ must cover every coordinate. Thus it must use exactly $h$ letters, none divisible by $M$.

At step $j$ take the next positive $x\notin W$. Split its residue vector into its $h$ individual axes. For the first $h-1$ choose integer representatives $c_i$ by CRT and put
$$b_i=c_i+MN^i,\qquad b_h=x-\sum_{i<h} b_i.$$
Adjoin their absolute values. A short signed word using only these and finitely many previous exceptional generators has value
$$v+u_h x+\sum_{i<h}(u_i-u_h)b_i,$$
where $v$ is the old part and $u_i$ are net multiplicities for the signed $b_i$. Unequal coefficients give a nonconstant polynomial and therefore exclude only finitely many $N$ per target. Equal coefficients are all zero or all the same unit sign. The first possibility leaves an old word and the second gives $\pm x$ with no budget left. There are finitely many patterns to test by the coordinate observation. Choose $N$ so large that all new magnitudes exceed $2^j$ and no forbidden word occurs.

All allowed integers are covered, and every forbidden one has length exactly $h+1$ by subtracting a sufficiently large multiple of $M$. The counting function is $t/M+O_h(\log(2+t))$. In particular no exponent loss is necessary.

**Sharp density for $h=2$.** Let $L=\max W$. Use the directed graph on binary words of length $L$ having no ones at a distance in $W$. Shift and append a bit when the entire length $L+1$ word obeys the restriction. Give the edge weight equal to the appended bit. The maximum cycle mean bounds upper density by removing cycles from a finite walk. A maximizing cycle gives a periodic set attaining that density for the difference restriction.

Discard its terms up to $L$. For each positive $x\notin W$ at stage $j$, reserve a pair $y,y+x$ above $2^j+L$ and more than $L$ past all earlier pairs. From the periodic set delete all integers at any forbidden distance from any pair member, then insert all the pairs. No pair member conflicts with another, all sums exceed $L$, and each needed difference occurs. The changes up to $t$ cost only $O_W(\log(2+t))$. This attains the upper bound, including for natural density. For larger $h$ a single new letter could conflict with infinitely many old pairs, so this deletion argument does not establish optimality.
