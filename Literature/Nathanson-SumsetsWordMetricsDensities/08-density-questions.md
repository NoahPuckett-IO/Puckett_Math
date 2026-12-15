# When a density cannot be cut in half

*Noah Puckett · December 2026 · on Questions 3–7 of §7 in P. Leonetti and S. Tringali, “On the notions of upper and lower density” (arXiv:1506.04664)*

**In one sentence.** Under the axioms of upper (quasi-)densities, there are densities in which a set of measure $\tfrac12$ has no subset of measure $\tfrac14$, the range of values on subsets need not be convex or closed, and the lower density need not be translation-invariant or homogeneous.

## Background

Work on $H=\{0,1,2,\dots\}$. An **upper quasi-density** is a function $U$ from subsets of $H$ to $[0,1]$ with:

- $U(H)=1$;
- $U(A\cup B)\le U(A)+U(B)$;
- $U(kA+h)=U(A)/k$ for integers $k\ge1$, $h\ge0$, where $kA+h=\{ka+h: a\in A\}$.

An **upper density** is in addition monotone. The matching lower function is $L(A)=1-U(H\setminus A)$, and a set is *measurable* when $L(A)=U(A)$, with common value $\mu(A)$. Write $d^*$ for the ordinary upper asymptotic density.

The answers below share a few examples. They are one piece of work, not five separate results.

## 1. A set of measure $\tfrac12$ that cannot be halved (Question 4)

**Theorem.** There is a monotone upper density $U$ and a set $X$ with $\mu(X)=\tfrac12$ such that every measurable $Y\subseteq X$ has $\mu(Y)\in\{0,\tfrac12\}$. In particular no subset has measure $\tfrac14$.

This also settles the question about the induced density raised at the end of *Upper and lower densities have the strong Darboux property* (arXiv:1510.07473). Their theorem about $U$ and $L$ separately is unaffected.

### The idea

Color the integers so randomly that $X$ looks independent of every rescaled copy of itself. Then define $U$ as the cheapest way to cover a set with rescaled copies of $X$ and of its complement. The only cheap way to cover a big part of $X$ is with $X$ itself, and that copy costs the full $\tfrac12$.

### Step 1: a balanced coloring

Choose $X\subseteq H$ such that for all integers $a\ge1$ and $b$ with $(a,b)\ne(1,0)$, the pair $\big(1_X(n),\,1_X(an+b)\big)$ takes each of its four values with frequency $\tfrac14$. A random set works with probability one: color each integer by an independent fair coin, then apply Chebyshev's inequality along the squares and Borel–Cantelli to each of the countably many pairs $(a,b)$. In particular $d(X)=\tfrac12$.

### Step 2: the covering cost

A **tile** is a set $(aZ+b)\cap H$ with $Z\in\{X,\ H\setminus X\}$, an integer $a\ge1$, and any integer $b$. A tile costs $\frac1{2a}$, which equals its density. Let $U(E)$ be the infimum cost of a **finite** set of tiles covering all but finitely many points of $E$.

- *Normalization and subadditivity:* $X$ and its complement cover $H$ at cost $1$, and covers can be combined. Monotonicity is built in.
- *Comparison:* $d^*(E)\le U(E)$, because a finite cover has density at most its cost.
- *Scaling law:* pushing a cover forward by $n\mapsto kn+h$ gives $U(kE+h)\le U(E)/k$. For the reverse, pull back each tile of scale $a$. If $k\mid a$ the preimage is a tile of scale $a/k$, costing $k/(2a)$. Otherwise it lies in a single residue class mod $a/g$, where $g=\gcd(a,k)$, and two tiles cover that class at cost $g/a\le k/(2a)$. Negative offsets $b$ are needed here.

### Step 3: the obstruction

$X$ and $H\setminus X$ both cost exactly $\tfrac12$, so $\mu(X)=\tfrac12$. Every tile *other than $X$ itself* meets $X$ in density at most half its cost, by the balance property.

Now let $Y\subseteq X$ with $U(Y)<\tfrac12$. A cheap cover of $Y$ cannot use the tile $X$ itself, which already costs $\tfrac12$. Hence $d^*(Y)\le U(Y)/2$. But $L(Y)\le d^*(Y)$, so if $Y$ is measurable then $U(Y)=L(Y)\le U(Y)/2$, which forces $U(Y)=0$. $\blacksquare$

There is no conflict with the strong Darboux property of $U$ alone. Subsets of upper value $\tfrac14$ exist, but their lower value is at most $\tfrac18$.

## 2. The spectrum need not be convex or closed (Question 3)

Let $D_X(U)=\{(L(Y),U(Y)) : Y\subseteq X\}$. Section 1 already gives a nonconvex example. Here is one that is neither convex nor closed.

**Ingredients.** Let $P$ be the **upper Banach density**: the largest proportion of $E$ in long intervals. It satisfies the axioms. Build a sparse set $S$ from very short, very far-apart blocks $I_j=[2^{2^j},\,2^{2^j}+j]$. Split the blocks into infinitely many infinite families, giving sets $S_1,S_2,\dots$, each with $P(S_i)=1$ while $d(S)=0$.

Say $E$ *fits* $T$ if some rational affine map $x\mapsto rx+s$ with $r>0$ sends $E$ into $T$. Because the blocks are so far apart, an infinite set fits at most one $S_i$. Define
$$U(E)=\max\Big(d^*(E),\ \sup_{i:\ E \text{ fits } S_i}\tfrac{i}{i+1}\,P(E)\Big).$$

**The example.** Take $X=2H\cup S$. Its spectrum contains $(0,\tfrac{i}{i+1})$ for every $i$, but not $(0,1)$, so it is not closed. It contains $(\tfrac12,\tfrac12)$ and $(0,\tfrac34)$ but not their midpoint, since any subset with upper value above $\tfrac12$ must fit $S$ and so has lower value $0$. So it is not convex.

## 3. Null sets with positive subsets, and lower densities that move under shifts (Questions 5 and 7)

Use $V(E)=\max\big(d^*(E),\ P(E)\cdot[E\text{ fits }S]\big)$. The only rational affine map of $S$ into itself is the identity, because the blocks are rigid. Therefore:

- $S\cup\{0\}$ does not fit $S$, so $V(S\cup\{0\})=0$ while $V(S)=1$. A null set has a positive subset, and adding one point changes the value.
- For $E=H\setminus S$ we get $L_V(E)=0$ but $L_V(E+1)=1$. The lower quasi-density is not translation-invariant.

## 4. Lower densities need not be homogeneous, even when monotone (Question 7)

Take $W=\max(d^*,\,P/2)$, a monotone upper density. For $E=H\setminus S$ we have $L_W(E)=\tfrac12$ and also $L_W(2E)=\tfrac12$, whereas homogeneity would require $\tfrac14$.

## 5. Extending from the positive integers (Question 6)

Leonetti and Tringali answer this in their note added in proof. For completeness: the unique extension of $U_+$ from $\{1,2,\dots\}$ to $H$ is $U(E)=U_+(E+1)$, and the axioms carry over by shifting.

## A small remark

The induced density $\mu$ is always monotone on its domain. If $A\subseteq B$, subadditivity applied to $H=B\cup(H\setminus A)$ gives $L(A)\le U(B)$.

*Found with substantial help from an AI system (Claude). Not independently refereed. Corrections are welcome.*
