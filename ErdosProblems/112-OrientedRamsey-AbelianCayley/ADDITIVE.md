# Finite abelian groups as Ramsey and additive test cases

*Noah Puckett · 13 December 2026 · computations for Erdős Problem #112 and related additive questions*

**In one sentence.** Exact Ramsey and additive extremal values over finite abelian groups, found by exhaustive computer search and not yet independently checked.

Research computations for review, 13 December 2026. Use mixed radix with the first factor least significant. In $C_a\times C_b$ the integer $x$ denotes $(x\bmod a,\lfloor x/a\rfloor)$. No priority claim is made.

## Triangle Ramsey numbers

Define $R_{\rm ab}(3,t)$ as one plus the largest order of a triangle-free undirected abelian Cayley graph without an independent $t$-set. No monotonicity in group order is assumed.

| t | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|
| Computed abelian value | 39 | 46 | 49 | 58 |
| Published cyclic value | 39 | 46 | 49 | 58 |

Thus allowing **all abelian groups** preserves the [reported cyclic values](https://fabiofurini.github.io/ramsey-number-lower-bounds/known-numbers.html) in these four cases. At order 48 for $t=12$ the successful groups are $C_{48}, C_2\times C_{24}$ and $C_2^2\times C_{12}$.

Use the [classical upper bounds](https://www.ramseygraphs.org/numbers) 36, 41, 50 and 59 for $R(3,t-1)$. Each neighborhood is independent, so degree $d\le t-1$. The nonneighbors of a vertex cannot contain an independent $(t-1)$-set. Thus $N-d\le R(3,t-1)$ and we can stop at orders 44, 49, 58 and 70 respectively, also using $R(3,11)\le50$ in the second case.

Triangle.cs uses the group enumeration and first-orbit reduction in RAMSEY.md. A symmetric connection set must satisfy $S\cap(S+S)=\varnothing$. Add inverse pairs together, counting involutions once. Exclude zero and order-three elements. Reject a pair if it meets the previous sumset or if twice a new element is in the old set. These tests suffice since a forbidden triple sums to zero by symmetry. Recursively test independence through vertex zero.

For order 64 at $t=13$, disconnected components are equal cosets, so two disjoint unions of components of size 32 would each have independence number at least seven by $R(3,7)=23$. Therefore the graph is connected. The projection of $S$ onto the elementary direct factor $C_2^r$ spans it. When $r\ge2$, choose a projected basis, sort its lifts by complementary coordinate and use an invertible binary change of basis to normalize their projections to the standard basis. Seed tries every such sorted lift sequence before completing it.

Run triangle.ps1 for exclusions and audit.py for independent checks of the six positive certificates and coverage of 70 group/order rows.

## Translation-invariant three-colorings of the complete graph on 16 vertices

Count colorings with no monochromatic triangle, keeping group labels fixed and ignoring color names.

| Group | Partitions |
|---|---:|
| $C_{16}$ | 0 |
| $C_2\times C_8$ | 0 |
| $C_4\times C_4$ | 8 |
| $C_2^2\times C_4$ | 0 |
| $C_2^4$ | 336 |

Every color degree is at most five since six neighbors in one color would induce a monochromatic triangle in one of the other two by $R(3,3)=6$. Degrees sum to 15, so all equal five. Partition the nonzero elements into inverse-closed sum-free five-sets, taking the part containing the smallest unused element first. The function schur in audit.py exhausts these partitions. See the [Greenwood–Gleason background](https://www.mathstat.dal.ca/FQ/Scanned/22-3/sun.pdf).

## Nine additive extremal questions

| Group | Sidon max / min maximal | Weak Sidon max / min maximal | 3-AP-free max / min maximal | Difference basis min | Sum basis min | Restricted sum basis min |
|---|---:|---:|---:|---:|---:|---:|
| $C_{36}$ | 6 / 5 | 7 / 6 | 10 / 7 | 7 | 10 | 10 |
| $C_2\times C_{18}$ | 5 / 5 | 7 / 6 | 16 / 8 | 7 | 10 | 10 |
| $C_3\times C_{12}$ | 5 / 5 | 7 / 6 | 9 / 6 | 7 | 9 | 10 |
| $C_6^2$ | 6 / 4 | 7 / 6 | 16 / 8 | 7 | 10 | 10 |
| $C_{45}$ | 6 / 5 | 8 / 6 | 10 / 8 | 8 | 11 | 12 |
| $C_3\times C_{15}$ | 6 / 5 | 8 / 6 | 10 / 8 | 8 | 11 | 12 |

Sidon means distinct unordered pair sums including doubles. Weak Sidon restricts to pairs of distinct elements. A progression requires three distinct elements with $x+z=2y$. Minimum maximal means the smallest admissible set to which no single point can be added. A basis covers the whole group by differences, sums, or sums of distinct elements. These are finite analogues of questions including [Erdős #156](https://www.erdosproblems.com/156). We do not settle the integer asymptotic problem.

**Proof by enumeration.** Translation preserves the properties, so include zero. Pack generates admissible subsets in increasing order. For a Sidon extension by $z$ new sums are mutually different by cancellation, so only collisions with old sums matter. For progression avoidance store forbidden third points for each pair. Maximality is checked against the entire complement, including earlier points skipped in recursion. Cover tries sizes in increasing order. With $d$ selected points and $h$ left, at most $h(2d+h-1)$ new ordered differences can appear. For sums the bounds are $h(2d+h+1)/2$ and $h(2d+h-1)/2$. Prune if this cannot fill the missing residues. Run survey.ps1 and python audit.py to reproduce and check the examples.

## A sharp stability theorem

Let $E=C_2^r$, $m=|E|$, and let $H$ be either group of order nine. Every three-distinct-term progression-free subset of $E\times H$ of size **strictly greater than $3m$** lies in a unique $E\times B$ with $B$ a progression-free four-set. Thus for $3m<j\le4m$ the number of such $j$-sets is

$$c_H\binom{4m}{j},\qquad c_{C_9}=27,\quad c_{C_3^2}=54.$$

**Proof.** Checking all 126 four-subsets of each $H$ shows that every progression-free four-set has each external point as the midpoint of two distinct members. The function fibers in audit.py gives both counts and checks this property. Thus no five-set works. Some fiber above $E$ contains four points $B$. Every midpoint of two distinct points in $B$ is forbidden in every fiber since doubling annihilates $E$. Hence the whole projection is $B$. Conversely, endpoints of a progression must have equal $E$-coordinates. Distinct endpoints in the product therefore project to distinct elements of $B$, whose midpoint cannot be in $B$. Every subset above the threshold projects onto all four elements, proving uniqueness and the count.

**Sharpness for $r\ge2$.** In $C_9$ put 1 and 4 in every fiber and add one of 0, 3, 6 to each, using all three choices. For $C_3^2$ in the table encoding put 3 and 4 in every fiber and add one of 0, 1, 2, using all three choices. The midpoint of each pair within a fiber is outside the five-point support. These sets have size $3m$ but cannot fit in any product with a four-set. The verifier checks these midpoint conditions.

**General enumerator.** For any finite odd-order abelian group $H$ and $U\subseteq H$, join distinct $x,y\in U$ if $(x+y)/2\notin U$. Write $P_{U,V}(z)$ for the clique polynomial on the induced subset $V\subseteq U$, including the empty clique. The polynomial counting progression-free subsets by cardinality in $E\times H$ is

$$\sum_{U\subseteq H}\sum_{V\subseteq U}(-1)^{|U|-|V|}P_{U,V}(z)^m.$$

Fix the exact projection $U$. Endpoints have equal $E$-coordinate, and a middle point can lie in any fiber. Thus every fiber must be a clique for this fixed $U$. Inclusion-exclusion removes families missing any point of $U$. Keeping $U$ in the edge definition while varying $V$ is essential.
