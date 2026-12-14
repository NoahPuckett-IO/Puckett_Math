# When a density cannot be subdivided

Research draft, 14 December 2026. The question numbers below refer to [Leonetti and Tringali, On the notions of upper and lower density, §7](https://arxiv.org/pdf/1506.04664#page=23). The constructions give answers to Questions 3–7 under their Definitions 1–3. Several answers share the same example. They should not be credited as five independent discoveries. Priority and external review are unverified.

Work on $H=\{0,1,\ldots\}$. An upper quasi-density $U$ takes values in $[0,1]$, is normalized by $U(H)=1$, is subadditive under unions, and satisfies $U(kA+h)=U(A)/k$ for positive integers $k$ and nonnegative integers $h$. Here $kA$ denotes dilation. An upper density is also monotone. Write $L(A)=1-U(H\setminus A)$ and let $\mu$ be their common value where $L=U$. Write $d^*$ for ordinary upper asymptotic density.

## 1. A monotone example with an indivisible set of measure one half

**Theorem (Question 4).** There is an upper density, even a monotone one, whose induced density has a set $X$ of value $1/2$ such that the only values on measurable subsets of $X$ are 0 and $1/2$. In particular the midpoint $1/4$ is impossible.

This also answers the question about the induced function at the end of [Upper and lower densities have the strong Darboux property](https://arxiv.org/pdf/1510.07473#page=9). Their theorem about the two everywhere-defined functions separately is unaffected.

### A balanced coloring

Choose $X\subset H$ with density $1/2$ such that for every integer $a\ge1$ and $b\in\mathbb Z$ with $(a,b)\ne(1,0)$, the pairs
$$ (1_X(n),1_X(an+b)) $$
have each of the four values with limiting frequency $1/4$. Ignore negative arguments, which affect only finitely many terms.

For existence color each integer independently by a fair bit. For any fixed map and pair of colors the count up to $N$ has expectation $N/4+O_{a,b}(1)$ since there is at most one fixed point. The variance is $O_{a,b}(N)$ because two indicators are independent unless their index pairs overlap, and each pair intersects only boundedly many others by injectivity. Chebyshev's inequality and the first Borel–Cantelli lemma give convergence almost surely along $N=m^2$, first at each positive rational tolerance and then at all tolerances. Interpolate by monotonicity of counts between consecutive squares. Intersect the countably many probability-one events. The marginal gives the asserted density.

### A covering cost

Use tiles $(aZ+b)\cap H$ with $Z=X$ or $H\setminus X$, $a\ge1$ integral and $b$ any integer. Charge $1/(2a)$ per tile. Define $U(E)$ as the infimum cost of **finite** covers of $E$ up to finitely many exceptions. The empty cover is permitted. Every tile has natural density equal to its cost, so $d^*(E)\le U(E)$. The two original color classes cover $H$ at cost 1. This proves the range and normalization. Monotonicity and subadditivity follow by taking covers.

Pushing a cover forward by $n\mapsto kn+h$ gives $U(kE+h)\le U(E)/k$. For the reverse direction pull back one tile of scale $a$. Let $g=\gcd(a,k)$. If the congruence $kn+h\equiv b\bmod a$ fails to have a solution the preimage is empty.

* If $k\mid a$, the nonempty preimage is a tile of scale $a/k$ with offset $(b-h)/k$. Its cost is $k/(2a)$.
* Otherwise the preimage lies in one residue class modulo $a/g$. Cover that class by the two color tiles of this scale and common residue offset. Their total cost is $g/a\le k/(2a)$ because a proper divisor $g$ of $k$ is at most $k/2$.

Finite exceptions remain finite. Taking infima gives $U(E)\le kU(kE+h)$. This proves the axiom including translations. Allowing negative tile offsets was important in this step.

### The obstruction

Both $X$ and its complement have cost exactly $1/2$, so $\mu(X)=1/2$. For every tile except the identity copy of $X$, the intersection with $X$ has density at most half the tile cost. Indeed the identity complement misses $X$, and all other cases follow by counting pairs in the coloring lemma up to $(N-b)/a$.

If $Y\subseteq X$ and $U(Y)<1/2$, choose covers with costs tending to $U(Y)$ strictly below $1/2$. They cannot use the identity copy of $X$. Intersecting with $X$ therefore gives $d^*(Y)\le U(Y)/2$. But $L(Y)\le 1-d^*(H\setminus Y)\le d^*(Y)$. Hence $L(Y)=U(Y)<1/2$ forces $U(Y)=0$. This proves the theorem.

**Check.** A countable cover would invalidate the cost bound from asymptotic density. Only finite covers are used. No attainment of the infimum is assumed. There is no contradiction with the strong Darboux theorem for $U$ because a subset of upper value $1/4$ must have lower value at most $1/8$.

## 2. A spectrum that is neither convex nor closed (Question 3)

Write $D_X(U)=\{(L(Y),U(Y)):Y\subseteq X\}$. Section 1 already shows nonconvexity for a monotone upper density. Here one example fails both properties for the requested quasi-density class.

Let $P(E)$ denote upper Banach density, the limsup over lengths $m$ of the maximum proportion of $E$ in a length-$m$ interval in $H$. It is subadditive and $P(kE+h)=P(E)/k$. For the latter, pulling an interval back gives at most $\lceil m/k\rceil$ consecutive candidate positions, and pushing an interval forward puts it inside one of $k$ times the length. The maximal count divided by length has a limit by subadditivity of maximal counts.

For $j\ge1$ put $I_j=[2^{2^j},2^{2^j}+j]\cap H$. Partition the indices into infinite classes $J_i$ for $i\ge1$, for example by the exponent of 2 in $j$ plus one. Write $S_i=\bigcup_{j\in J_i}I_j$ and $S=\bigcup_i S_i$. Then $d(S)=0$ by the quadratic total length through block $j$, and $P(S_i)=1$.

Say $E$ fits $T$ if $rE+s\subseteq T$ for some positive rational $r$ and rational $s$. This condition is hereditary and unchanged by replacing $E$ by $kE+h$, by composing with the inverse affine map. Fitting $S$ forces $d^*(E)=0$ by injectivity and linear growth. An infinite set cannot fit two distinct $S_i$: two witness images would have points tending to infinity in different blocks with ratio tending to a fixed positive finite constant. Ratios of larger to smaller points from distinct blocks tend to infinity as the smaller index grows.

Define
$$U(E)=\max\left(d^*(E),\ \sup_{i:E\text{ fits }S_i}\frac{i}{i+1}P(E)\right),$$
where an empty supremum means zero. Each additional term, set to zero off its fitting class, is subadditive since fitting a union implies fitting both parts. All terms obey the dilation and translation law, as does the supremum. This proves the axioms.

Take $X=2H\cup S$. The points $(0,i/(i+1))$ occur via $S_i$. No subset of $X$ has upper value 1, since a finite set has value zero and an infinite set fits at most one class, with $d^*\le1/2$. Thus the spectrum is not closed. It contains $(1/2,1/2)$ via $2H$ and $(0,3/4)$ via $S_3$. Their midpoint has positive first coordinate and second coordinate greater than $1/2$, impossible because every set with such a second coordinate fits $S$ and has lower value zero.

## 3. Null subsets, finite changes and lower translations (Questions 5 and 7)

Use the same $S$ and put $V(E)=\max(d^*(E),P(E)1_{\{E\text{ fits }S\}})$. The preceding verification applies. Any rational affine map $r x+s$ carrying $S$ into itself has $r=1$ by the block-ratio argument. Then $s=0$ because a fixed nonzero shift sends one endpoint of every sufficiently large block into a gap.

Consequently $S\cup\{0\}$ cannot fit $S$. Its value is zero while $V(S)=1$. This is simultaneously a null set with a positive subset and a change of value under deletion of one point.

Put $E=H\setminus S$. Its lower value is zero. The complement of $E+1$ is $\{0\}\cup(S+1)$. Any embedding of that complement into $S$ would have to act by $x\mapsto x-1$ on $S+1$ by rigidity, which fails at zero. Thus $L_V(E+1)=1$. The lower quasi-density fails translation invariance.

## 4. Lower homogeneity can fail even with monotonicity (Question 7)

Take the monotone upper density $W=\max(d^*,P/2)$. The normalization comes from $d^*$, and both terms satisfy the other axioms. For $E=H\setminus S$, we have $L_W(E)=1/2$. The complement of $2E$ is the union of the odds and $2S$. Its asymptotic density is $1/2$, and the Banach contribution is bounded by $1/2$. Thus $L_W(2E)=1/2$, whereas homogeneity would give $1/4$.

## 5. Extension across zero (Question 6)

For an upper quasi-density $U_+$ on the positive integers the unique extension is $U(E)=U_+(E+1)$. Uniqueness and agreement on the old domain follow from translation invariance. Normalization and subadditivity are immediate. The sets $kE+h+1$ and $k(E+1)$ differ by an integer translation, with both sets positive, so shifting the earlier one forward shows $U(kE+h)=U(E)/k$. No invariance under adjoining a point is needed.

## Additional clarification

For the [2024 discussion after Theorem 2.3](https://doi.org/10.1017/S000497272300062X), the induced partial function is always monotone under these definitions. If $A\subseteq B$, subadditivity applied to $H=B\cup A^c$ gives $L(A)\le U(B)$. On their common domain this says $\mu(A)\le\mu(B)$. This elementary observation carries no separate novelty claim.
