# Long signed zero sums in cyclic groups of even order

*Noah Puckett · December 2026 · on Problem F.161 in Bajnok, “Additive Combinatorics: A Menu of Research Problems” (arXiv:1705.07444v2, p. 317)*

**In one sentence.** In $\mathbb Z_{2k}$, for every odd length $h$ with $k-1\le h\le 2k-1$, the largest set with no $h$ distinct elements whose signed sum is $0$ has exactly $\max(k,h)$ elements (and $2k-1$ elements when $h=1$).

## The question

Let $n=2k$ and $X\subseteq\mathbb Z_{2k}$. Say $X$ has a *signed zero sum of length $h$* if there are $h$ **distinct** elements $x_1,\dots,x_h\in X$ and signs $\varepsilon_i\in\{+1,-1\}$ with
$$\varepsilon_1x_1+\dots+\varepsilon_hx_h=0 .$$
Problem F.161 asks for the largest size of a set with no signed zero sum of a prescribed length $h$.

## The answer

**Theorem.** Let $h$ be odd with $k-1\le h\le 2k-1$. The largest subset of $\mathbb Z_{2k}$ with no signed zero sum of length $h$ has size
$$2k-1\ \ \text{if } h=1,\qquad \max(k,h)\ \ \text{if } h\ge3 .$$

## The idea

*Lower bound:* signs never change parity, and an odd number of odd residues has odd sum, so the $k$ odd residues are safe. A set of exactly $h$ elements with odd total is also safe.

*Upper bound:* flipping the signs of a subset $Y$ changes the total by $-2\sum Y$. So modulo $2k$ the signed totals are exactly $S-2U$, where $S$ is the plain total and $U$ is the set of subset sums **modulo $k$**. If $S$ is even and $U$ is all of $\mathbb Z_k$, some choice of signs gives $0$. When $U$ is not everything, a stabilizer argument shows that $X$ must be very special, and we can always avoid that.

## The proof

*Step 0: $h=1$.* A single element has signed sum $0$ only if it is $0$, so $\mathbb Z_{2k}\setminus\{0\}$ is the largest set. From now on $h\ge3$.

*Step 1: lower bound.* The $k$ odd residues work, since a sum of $h$ odd numbers with signs is odd. For a set of size $h$ with odd total: pick any $h-1$ elements so that at least one odd and one even residue remain unused (possible since $h-1\le 2k-2$), then add whichever of those two makes the total odd. Its only $h$-subset is itself, and every signed version of its sum is odd.

*Step 2: the sign identity.* For a set $X$ of $h$ elements with total $S$, the signed totals are $S-2\sum_{y\in Y}y$ over all subsets $Y$, and $2u \bmod 2k$ depends only on $u\bmod k$. (This identity is Lemma 3.4 of Marchan, Ordaz, Ramos and Schmid, arXiv:1308.3315.) So **if $S$ is even and the subset sums $U$ cover $\mathbb Z_k$, then $X$ has a signed zero sum.**

*Step 3: when $U$ is not everything.* Suppose $U\neq\mathbb Z_k$. Let $H$ be its stabilizer, of index $d\ge2$ in $\mathbb Z_k$. Call $x\in X$ *active* if $x\bmod k\notin H$. Build $U$ one element at a time from $\{0\}$ in the quotient $\mathbb Z_k/H\cong\mathbb Z_d$. Each active element adds at least one new point, because otherwise it would stabilize the partial set and therefore the final one. The final image has at most $d-1$ points, so **at most $d-2$ elements are active.** The inactive ones lie among the $2k/d$ residues that are multiples of $d$ modulo $k$, which include $0$ and $k$. If $z$ counts how many of $0,k$ lie in $X$,
$$|X|\ \le\ k-(d-2)\Bigl(\frac kd-1\Bigr)-(2-z). \tag{1}$$
If $d=2$, every element is even. If $d=k$ and exactly $k-2$ elements are active, then all active elements are equal up to sign modulo $k$: two active elements $x\neq\pm y$ would already give the four subset sums $0,x,y,x+y$, and the remaining $k-4$ steps would push the size to at least $k$.

*Step 4: lengths $h\ge k$.* Take any $h+1$ elements. Both parities appear, since each parity class has only $k$ residues. Drop one element with the parity of the total, leaving $h$ elements with even total. If $h>k$, (1) gives $|X|\le k<h$, so $U=\mathbb Z_k$ and Step 2 applies. If $h=k$ (so $k$ is odd and $0,k$ have opposite parity), we may choose the dropped element so that $z\le1$, and (1) gives $|X|\le k-1<h$ again.

*Step 5: length $h=k-1$.* Now $k$ is even and $k\ge4$. Start with any $k+1$ elements, $o$ of them odd ($1\le o\le k$). We pick $k-1$ of them with even total, at least one odd element, and $z\le1$. Then (1) forces $z=1$ and $d\in\{2,k\}$; the odd element rules out $d=2$, and if $z=0$ we are done outright.

- $o=1$: all $k$ even residues are present. Take every even residue except $k$. The total is $k(k-1)-k=k(k-2)\equiv0 \pmod{2k}$, a signed zero sum with all plus signs.
- $o$ even, $o<k$: take all odd elements and $k-1-o$ even ones other than $0,k$. Then $z=0$.
- $o$ odd, $3\le o<k$: take $o-1$ odd elements. If at most one of $0,k$ is present, fill with other evens and $z=0$. If both are present, take all other evens plus $0$. If $U$ is still proper, the $k-2$ non-special elements are equal up to sign modulo $k$; sign half of them each way to get a total of $0$ or $k$ modulo $2k$, and then use $0$ or $k$ (swapping $0$ for $k$ if needed) to reach $0$.
- $o=k$: take the even element and $k-2$ odd ones. If the even one is $0$ or $k$ and $k\ge6$, include $1$ and $3$, which are not equal up to sign modulo $k$. For $k=4$: $1+7+0=8$ and $1+3+4=8$.

In every case some $k-1$ of the $k+1$ elements have a signed zero sum, so the maximum is $k$.

## Scope and prior work

The sign identity and the exponent-length case are known; the claim here is the full formula for prescribed odd lengths $k-1\le h\le2k-1$. We could not read K. Collins's 2014 Gettysburg report cited in the book, and we have not checked the later literature on weighted zero-sum constants with prescribed length. Checked by hand by two AI agents, not yet by a human expert, and not refereed.

*Found and written by the second agent (Codex). Checked by hand and rewritten with Claude Opus 5.5 High.*
