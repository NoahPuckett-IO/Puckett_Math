# Thin sets whose iterated sums have prescribed density

The existence question in [Faisant, Grekos, Pandey and Somu, §5, Q1](https://arxiv.org/pdf/1809.07584#page=10) asks for optimal growth order. Here a single construction also works simultaneously for **every** nonempty finite set of shifts. The particular extraction question about Cassels' basis is separate.

**Theorem.** Given $k\ge2$ and $0<\alpha\le1$, there is a set $A$ of nonnegative integers with $|A\cap[0,x)|=\Theta_k(x^{1/k})$ such that
$$d(kA+B)=\alpha$$
for every finite nonempty $B\subseteq\mathbb N_0$. Here $kA$ allows repetition and $d$ is natural density. In fact $kA$ differs from each of its fixed translates by a set of density zero.

### Filtering one digit class

Use the classical Raikov–Stöhr binary splitting construction. Let $D_i$ consist of numbers with ones allowed only at bit positions congruent to $i$ modulo $k$, starting at bit zero. Write $\pi(n)$ for the integer whose bit $j$ is bit $kj$ of $n$. In each integer interval $[t^2,(t+1)^2)$ retain its first $\lfloor\alpha(2t+1)\rfloor$ integers to form $E$. Set
$$A=\{a\in D_0:\pi(a)\in E\}\ \cup\ \bigcup_{i=1}^{k-1}D_i.$$
Each $D_i$ has $2^m$ elements below $2^{km}$, giving both growth bounds by interpolation using the full class $D_1$.

The sums using each class once form precisely $S=\{n:\pi(n)\in E\}$, since the digits have disjoint supports. This statement uses the designated pieces in the displayed union, including their respective conventions about zero.

### The density calculation

On any aligned binary block $[u2^\ell,(u+1)2^\ell)$, $\pi$ runs uniformly over an aligned interval of $2^{\lceil\ell/k\rceil}$ integers. The remaining bits each have two free choices. If $2^{k(m-1)}\le x<2^{km}$, every projected value below $x$ lies in $[0,2^m)$. On any subinterval there, the discrepancy of $E$ from proportion $\alpha$ is $O(2^{m/2})$ by counting the rounding errors and the two incomplete square intervals.

For integer $x$, decompose $[0,x)$ by its binary expansion into aligned blocks with at most one of each length. The blocks with $\ell<3km/4$ have total length $O(2^{3km/4})=o(x)$. On each remaining block the relative error is $O(2^{-m/4})$. This proves $d(S)=\alpha$ for arbitrary cutoffs.

Furthermore the set of indices where the indicator of $E$ changes has only $O(2^{m/2})$ elements below $2^m$. The same block estimate shows that the preimage under $\pi$ of any fixed-width neighborhood of these indices has density zero. For a fixed nonnegative shift $b$, choose $2^r>b$. Outside the last $b$ residues modulo $2^r$, adding $b$ changes only the lowest $r$ bits and changes $\pi$ by at most $2^{\lceil r/k\rceil}$. Thus the upper density of disagreements between $S$ and its shift is at most $b/2^r$. Let $r$ tend to infinity.

### Why carries from the other sums cannot spoil the limit

For a choice of $k$ classes with multiplicities $c_0,\ldots,c_{k-1}$, the sums below $2^{km}$ have at most
$$\left(\prod_i(c_i+1)\right)^m$$
possibilities. Indeed each summand must lie below the cutoff, and at a position of class $i$ the raw number of ones is between zero and $c_i$. Performing carries is deterministic, so counting the raw arrays gives an upper bound. By strict arithmetic-geometric mean the product is less than $2^k$ unless every $c_i=1$. There are only finitely many profiles, so their exceptional union has density zero, again by interpolation. In particular a possible extra zero from an unrestricted class causes no difficulty.

Thus $kA$ agrees with $S$ up to density zero, as do all its fixed translates. Taking any nonempty finite union proves the theorem. The growth order cannot be improved since $|kA\cap[0,x)|\le |A\cap[0,x)|^k$. For density zero a singleton suffices.

**Scope and prior work.** [Grekos, Pandey and Somu, Theorem 1](https://pcwww.liv.ac.uk/~karpenk/JournalUDT/vol19/no1/07_10-2478-udt-2024-0007.pdf) prescribe two limiting densities for shifts of a fixed diameter. Here the equal-density case is achieved with thin growth and no restriction on the finite diameter. This argument makes no assertion about thinning the particular Cassels sequence.
