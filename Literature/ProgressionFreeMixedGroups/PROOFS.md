# Small maximal progression-free sets in mixed groups

*Noah Puckett · December 2026 · draft for review, no computer search*

**In one sentence.** Hand proofs of structure and counting results for the smallest maximal progression-free sets in (ℤ/2)ʳ × H.

Draft for review. The arguments in this file require no computer search. We use three **distinct** terms throughout. Write $s(E,H)$ for the least size of an inclusion-maximal progression-free subset of $E\times H$, where $E=C_2^r$ has size $m$ and $H$ is abelian of odd order $h>1$.

## Batch A. Structure and counting

Write $F_e$ for the set of labels above $e$, and $U$ for their union. Let $D$ be the set of midpoints of distinct pairs in a common fiber. The endpoints of a progression must have equal first coordinates, while its middle term can have any first coordinate. Thus avoidance is exactly $D\cap U=\varnothing$. An absent label $y$ above $e$ is blocked precisely when $y\in D$ or some $x\in F_e$ has $(x+y)/2\in U$. These two alternatives correspond to adding a middle term or an endpoint.

Every fiber is nonempty in a maximal set since an empty one could receive any existing label. Consequently $s\ge m$, with equality exactly when $m\ge h$. Indeed, with all fibers singletons, $D$ is empty. For each singleton $x$, every $y\ne x$ must have midpoint with $x$ in $U$. Hence $U=H$. Conversely every surjective labeling works. The number of minimum sets in that range is therefore

$$\sum_{j=0}^h(-1)^j\binom hj(h-j)^m.$$

**Singleton lemma.** If $m<h$ and a fiber is a singleton, translate its label to zero. Then $U$ is proper, $2U=U$ and $D=H\setminus U$. Indeed, full support would force every fiber to be a singleton. For $y\in U$ other than zero, maximality in the zero fiber forces $y/2\in U$. Finiteness gives equality, so outside labels must be blocked as middle terms. Every other singleton label $x$ satisfies $x+U=U$ by the same argument. Thus singleton labels lie in the period subgroup of $U$.

## Batch B. A prime-power formula

Let $h=p^a$ for an odd prime $p$, $H=C_h$, $q=h/p$ and $b=(p-1)q/2$. Suppose 2 generates the units modulo $h$. For $b\le m<h$ we obtain

| Condition | $s(E,C_h)$ |
|---|---:|
| $a=1$ | $2m$ |
| $h=9$ | $m+4$ |
| All other $a\ge2$ | $m+b$ |

The first row uses the interval $b\le m<h$ as well. The hypothesis holds for every power of three. Indeed $4-1$ has 3-adic valuation one, and cubing a number congruent to 1 modulo 3 increases the valuation of its difference from 1 by exactly one by binomial expansion. Thus the order of 2 modulo $3^a$ is $2\cdot3^{a-1}$.

### Lower bounds

Without singletons the size is at least $2m$. Otherwise apply the lemma. Some unit lies in $U$, since a subset of $pH$ can have midpoints only in $pH$. Doubling now puts every unit in $U$. This is impossible for $a=1$. For $a>1$ no unit can label a singleton since a unit generates $H$ additively. A fiber containing a unit can have only one other label, of opposite residue modulo $p$, since every pair sums to zero modulo $p$. It must therefore be a pair. Covering the units costs at least $b$ such fibers, each contributing one to the excess over $m$.

For $h=9$, excess three would mean three pairs covering the six units once each, with all remaining fibers singletons. No nonzero multiple of three can be a singleton label either, since its period would put the whole subgroup of order three in $U$. Hence $D=\{3,6\}$. The three midpoints sum to zero modulo nine since the six units do. Three elements of $\{3,6\}$ using both values cannot sum to zero. Thus the excess is at least four.

### Matching constructions

For a prime use all pairs $\{i,-i\}$ for $1\le i\le b$, repeating any as needed. Only zero is missing and it is a midpoint. Another nonzero point cannot be paired with both members with both sums zero.

For $h=9$, $m=4$ use the pairs $(1,8),(4,2),(7,5)$ and repeat the first. Their midpoints cover $0,3,6$. For $m=8$ use $(1,5),(4,2),(7,8),(1,2)$ and four copies of the singleton zero.

For $p\ge5$ and $a\ge2$, put one pair

$$\{j+pi,-j+p\pi_j(i)\}$$

for each $1\le j\le(p-1)/2$ and $i\in C_q$. The permutation $\pi_1$ swaps 0 and 1, and all other permutations swap 0 and 2. Fill spare fibers with singleton zero. At least one is spare because $q>1$ divides $b$ and $m$ is a power of two. The midpoints divided by $p$ cover exactly the nonzero residues modulo $q$. Each swap of 0 with $t$ keeps every other residue except 0 and $t$ as an unchanged midpoint and adds $t/2$. The two choices together suffice.

For $p=3$ and $a\ge3$, use the same pair formula with $j=1$. On the subgroup of order nine in $C_q$ use the permutation whose images in order are

$$1,0,2,4,6,3,5,7,8$$

in units of $q/9$. Fix every other point. On that subgroup the midpoints in those units are $5,5,2,8,5,4,1,7,8$ modulo nine. Thus precisely the subgroup of order three is missed. Fill spare fibers with the three singleton labels $0,h/3,2h/3$, using each and repeating zero as needed. There are at least three spare fibers since $m>q$ and $q+1$ is not a power of two for $q=3^{a-1}\ge9$ (reduce modulo eight).

In each composite construction the missing labels are exactly the realized midpoints. A third point in a pair fiber cannot have residue opposite to both units. In a singleton fiber the midpoint with any other supported label is supported, since the singleton labels form a subgroup of $pH$ and the remaining supported labels are units. This proves maximality.

## Batch C. A different answer at the same order

For $H=C_3^2$, we have $s(E,H)=8$ at $m=4$ and $s(E,H)=12$ at $m=8$. The latter agrees with the cyclic value, but the geometry of equality differs.

With a singleton at zero, $U$ consists of zero and some of the four lines through zero, since doubling is negation. One line or fewer cannot generate all omitted midpoints. With two lines, the four missing labels each require a different pair between lines, and no triple can occur. With three lines, take the missing direction horizontal. Nonzero supported points form two rows of three. Permitted pairs cross rows and have nonzero horizontal sum. Thus the allowed graph is a six-cycle. Three pairs covering all six vertices form a perfect matching. Each of the two matchings has constant horizontal sum, either 1 or 2, so cannot cover both missing labels. In both cases nonzero singleton labels are impossible since the support size, five or seven, is coprime to nine. Hence excess at least four is necessary.

At $m=8$ use all four cross pairs between two lines with their origins removed, and four zero singletons. At $m=4$ take the three pairs $(i,1),(i,2)$ for $i\in C_3$ and repeat one. Their midpoints fill the horizontal line. The endpoint test proves maximality in both cases.

## Context

Related work includes [Csajbók and Nagy (2025)](https://arxiv.org/abs/2401.06283) and their [2026 preprint](https://arxiv.org/abs/2606.30186). This note concerns mixed groups with potentially large elementary 2-torsion. It makes no priority claim and does not settle the general extremal problem.
