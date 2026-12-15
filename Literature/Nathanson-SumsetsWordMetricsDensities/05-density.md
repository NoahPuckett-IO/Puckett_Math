# Large generating sets with a prescribed last sphere (partial)

*Noah Puckett · December 2026 · on Problem 17 of M. B. Nathanson, “Problems in additive number theory, IV” (Integers 11A, 2011)*

**In one sentence.** If you want the word metric of $\mathbb Z$ to end on a prescribed finite sphere, the generating set can still have positive density, so no growth is lost. For $r=3$ we also find the exact best density.

## The question

Fix a radius $r\ge2$ and a finite symmetric set $T=\pm W$ of nonzero integers. We want a generating set $A$ of positive integers whose word metric has
$$B_{r-1}=\mathbb Z\setminus T\quad\text{and}\quad B_r=\mathbb Z .$$
In other words, $T$ is exactly the set of points at distance $r$. Problem 17 asks how dense $A$ can be, and in particular for the best growth exponent.

## Result 1: the exponent is 1

**Theorem.** Such an $A$ always exists with $|A\cap[1,t]|=t/M+O(\log t)$ for some integer $M$. In particular it has positive density.

*The idea.* Put $h=r-1$. For $h=1$ take every positive integer outside $W$. For $h\ge2$, choose $h$ primes larger than $\max W$, let $M$ be their product, and put **every multiple of $M$** into $A$; this is the dense part. Every other generator is chosen to be nonzero modulo **at most one** of the primes. A word that reaches a target outside $M\mathbb Z$ must then fix all $h$ coordinates mod the primes, so it needs $h$ separate letters.

*The sparse part.* For each allowed $x\notin W$ in turn, split $x$ by the Chinese remainder theorem into $h$ pieces, each living on a single prime. Make them enormous using a parameter $N$:
$$b_i=c_i+MN^i\ (i<h),\qquad b_h=x-\sum_{i<h}b_i .$$
These $h$ letters reach $x$. Any short word using them gives a value of the form “old stuff $+\ u_hx+\sum_{i<h}(u_i-u_h)b_i$”, which is a polynomial in $N$. If it is nonconstant, it hits a forbidden point for only finitely many $N$. If it is constant, it is either an old word or exactly $\pm x$ using the whole budget. So for $N$ large enough no forbidden point $t\in T$ gets reached early. Finally, everything in $T$ is reached at distance $h+1$, by subtracting a large multiple of $M$.

## Result 2: the sharp density for $r=3$

Let $L=\max W$. Now $h=2$. Once the elements up to $L$ are discarded, every sum $a+b$ already exceeds $L$, so the condition becomes: no element of $A$ and no difference of two elements lies in $W$, while one or two letters reach everything else.

**Upper bound.** A set whose differences avoid $W$ is a walk in a finite graph. Its vertices are binary windows of length $L$, and an edge appends one bit when no two 1s in the window sit at a distance in $W$. Density is the average number of 1s along the walk, so it is at most the **maximum cycle mean** $\mu_W$ of this graph.

**Matching construction.** Take the periodic set coming from a best cycle. For each needed $x\notin W$, reserve a pair $y,\ y+x$ far out, more than $L$ beyond all earlier pairs. Delete from the periodic set the few points at a forbidden distance from a pair, then add the pairs. The changes up to $t$ cost $O(\log t)$, so the density is still $\mu_W$, which is optimal.

## What remains open

For $r\ge4$ the best density is not determined here. The pair-insertion trick fails because a single new letter could conflict with infinitely many old ones.

*Found with substantial help from an AI system (Claude). Not independently refereed. Corrections are welcome.*
