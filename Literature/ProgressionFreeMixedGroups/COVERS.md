# A finite covering formula for an odd prime

*Noah Puckett · December 2026 · supplement to PROOFS.md*

**In one sentence.** For an odd prime p, the smallest maximal progression-free set reduces to a finite clique-covering problem.

Use the notation and singleton lemma of [PROOFS.md](PROOFS.md). Suppose $(p-1)/2\le m<p$ and $H=C_p$. Consider proper subsets $U$ containing zero with $2U=U$ and $U+U=H$. Form a graph on the nonzero points of $U$ by joining distinct points whose sum is outside $U$.

A maximal clique $C$ costs $|C|-1$ and covers its vertices and all sums of pairs of distinct members. Let $\delta(p)$ be the least cost of covering every nonzero residue with such cliques for one fixed admissible support, minimizing over supports. Use infinity if no support works. Then

$$s(E,C_p)=m+\min(m,\delta(p)).$$

Indeed, the antipodal construction gives $2m$. Below that size there is a singleton, which we move to zero. Every singleton is now zero by primality and the period condition. Zero cannot share a fiber with another point. Each remaining fiber must be a maximal clique since adding a supported label cannot create a middle term. The covering requirement records both support and the need for all omitted points to be midpoints. Doubling permutes the omitted points. Conversely, no nonzero vertex can be isolated since this would make translation by that vertex preserve $U$. Thus each clique costs at least one. Any cover costing less than $m$ fits into fewer than $m$ fibers. Fill the rest with zero singletons. Maximality follows from the endpoint and midpoint tests.

**Finiteness criterion.** The cost is finite exactly when 2 is not primitive modulo $p$. If 2 is primitive, there is no admissible support. Otherwise remove one nonzero doubling orbit from $H$. The remainder has size greater than $p/2$, so every translate of its negative intersects it and its sumset is $H$. Every omitted residue is a sum of two distinct nonzero supported points, and the corresponding edge extends to a maximal clique. Taking all maximal cliques suffices.

## Checked examples

| p | Supports tested | Minimum cost | m | Minimum size |
|---|---:|---:|---:|---:|
| 7 | 2 | 2 | 4 | 6 |
| 17 | 2 | 8 | 16 | 24 |
| 23 | 2 | 12 | 16 | 28 |
| 31 | 56 | 8 | 16 | 24 |
| 41 | 2 | 16 | 32 | 48 |
| 43 | 6 | 20 | 32 | 52 |
| 47 | 2 | 19 | 32 | 51 |
| 79 | 2 | 30 | 64 | 94 |
| 97 | 2 | 36 | 64 | 100 |

For 7 one clique $\{1,2,4\}$ suffices. A single pair cannot cover six labels. For 31 the two cliques are the orbit of 1 under doubling and its negative. These certificates illustrate why a simple comparison of group orders can be misleading.

The program certificates.py lists all orbit unions, generates maximal cliques by branching on each remaining vertex and checks whether a cheaper cover can exist. It picks an uncovered point and tries every clique covering it. If costs range from $b$ to $B$, remaining budget $r$ can cover at most $r(b+1)/b$ new supported points and $r(B+1)/2$ new outside points by counting vertices and unordered pairs. Both pruning tests use integer arithmetic. The listed witnesses certify the upper bounds. The separate constructions.py checks completion directly for the chosen sets. No numerical optimizer is required for either check.
