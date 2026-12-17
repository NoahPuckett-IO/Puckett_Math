# String graphs formed by a cycle plus long chords: a bipartiteness criterion

*Noah Puckett (with Claude), 2026-12-13. Context: the complexity of recognizing subcubic string graphs is open
(Chudnovsky–Eppstein–Fischer, arXiv 2509.00278; Mustață–Pergel, arXiv 2201.08498, Table 1, "string, degree 3: ?").*

**In one sentence.** A cycle with long chords is a string graph exactly when the crossing graph of its chords, with adjacent pairs removed, is bipartite, so such graphs are recognized in polynomial time.

## Setting

Let $C$ be a cycle. Let $P_1,\dots,P_m$ be paths ("chords"), each of length at least 2. Each chord has its two ends on $C$,
its interior is disjoint from $C$ and from the other chords, and all $2m$ ends are distinct. Let
$G = C \cup P_1 \cup \dots \cup P_m$. Then $G$ has maximum degree 3. Equivalently, $G$ is obtained from a subcubic graph with a
Hamiltonian cycle $C$ by subdividing every non-$C$ edge at least once.

- Two chords **cross** if their ends alternate around $C$. Let $X(G)$ be the crossing graph on $\{1,\dots,m\}$.
- A crossing pair $\{i,j\}$ is **adjacent** if some end of $P_i$ and some end of $P_j$ are consecutive on $C$.
- Let $H(G) = X(G)$ minus all adjacent pairs.

## Theorem

$G$ is a string graph if and only if $H(G)$ is bipartite. So these graphs are recognizable in polynomial time
($O(n^2)$).

By CEF Theorem 7, a graph of maximum degree 3 is a string graph iff it has a matching $M$ such that $G/M$ is planar.
So it suffices to prove:

> **(★)** $G$ has a planarizing matching $\iff$ $H(G)$ is bipartite.

If $m \le 2$, then $G$ is planar and $H(G)$ has at most one edge. So assume $m \ge 3$; then $|C| \ge 6$.

**Tool (Tutte's bridge theorem).** Let $K$ be a graph and $C'$ a cycle of $K$ such that $C' \cup B$ is planar for every
$C'$-bridge $B$. Then $K$ is planar iff the overlap graph of the $C'$-bridges is bipartite. Two bridges overlap iff they
are skew (they have attachments $u,w,u',w'$ alternating on $C'$, with $u,u'$ in one and $w,w'$ in the other) or share
at least 3 attachments.

### Step 1. Normal form for planarizing matchings

Let $M$ be a planarizing matching.

**(a) Edges at degree-2 vertices can be dropped.** Suppose $e \in M$ has an end $z$ of degree 2 in $G$. Then $z$ still
has degree 2 in $K = G/(M-e)$, because $M$ is a matching. Contracting an edge at a degree-2 vertex is the inverse of
subdividing an edge (or deletes a pendant digon). So $K$ is planar iff $K/e = G/M$ is planar, and $M-e$ is still
planarizing.

**(b) What remains.** The degree-3 vertices are exactly the $2m$ ends. Chords have length at least 2, so after (a) every
edge of $M$ is an edge of $C$ joining two ends.

**(c) The planarity condition for such $M$.** Let $M \subseteq E(C)$ consist of edges joining two ends.
- $C' = C/M$ is a cycle of length at least $|C|/2 \ge 3$.
- The $C'$-bridges of $G/M$ are the images $P_i'$ of the chords. Each has at most 2 attachments, so $C' \cup P_i'$ is
  planar and no two bridges share 3 attachments.
- The quotient $C \to C'$ only identifies consecutive vertices, so it preserves cyclic order. An end of $P_i$ and an end
  of $P_j$ become the same vertex iff $M$ contains the edge joining them.
- Hence $P_i'$ and $P_j'$ are skew iff $P_i$ and $P_j$ cross in $C$ and $M$ has no edge joining an end of $P_i$ to an
  end of $P_j$.

By Tutte, $G/M$ is planar iff the following graph is bipartite:
$$O(M) = X(G) - \{ij : M \text{ has an edge joining an end of } P_i \text{ to an end of } P_j\}.$$

### Step 2. (⇒)

Take a planarizing $M$ in the normal form of Step 1. Every pair deleted in $O(M)$ is adjacent, so $H(G) \subseteq O(M)$.
Since $O(M)$ is bipartite, so is $H(G)$.

### Step 3. (⇐)

**Choosing a coloring.** Let $H(G)$ be bipartite. Among all proper 2-colourings $c$ of $H(G)$, pick one minimizing
$\mu(c)$, the number of crossing pairs with $c(i) = c(j)$. Every such pair is adjacent, because $c$ is proper on $H(G)$.

**The matching.** Let $F$ be the set of edges $xy \in E(C)$ such that:
- $x$ is an end of $P_i$ and $y$ is an end of $P_j$, with $i \ne j$;
- $P_i$ and $P_j$ cross;
- $c(i) = c(j)$.

**Claim.** $F$ is a matching.

Given the claim, put $M = F$. Every monochromatic crossing pair is adjacent, so an edge of $F$ joins their ends, and the
pair is deleted in $O(F)$. So $c$ properly colours $O(F)$, and by Step 1(c) $G/F$ is planar.

**Proof of claim.** Suppose a vertex $p$ of $C$ meets two edges of $F$, namely $(p-1,p)$ and $(p,p+1)$. Then:
- $p$ is an end of some chord $P = (p, q)$;
- $p-1$ is an end of a chord $X \ne P$, and $p+1$ is an end of a chord $Y \ne P$;
- $X$ and $Y$ both cross $P$, and $c(X) = c(P) = c(Y)$.

*Case $X = Y$.* Then $X = (p-1, p+1)$. One arc of $C$ between its ends contains only $p$, so $X$ crosses only $P$.
Recolouring $X$ keeps $c$ proper on $H(G)$ and lowers $\mu$ by 1. This contradicts minimality.

*Case $X \ne Y$.* First, $X$ and $Y$ cross:
- Write $X = (p-1, x)$ and $Y = (p+1, y)$. Let $A^+$ and $A^-$ be the open arcs of $C - \{p, q\}$ containing $p+1$
  and $p-1$ respectively.
- $X$ crosses $P$ and $p-1 \in A^-$, so $x \in A^+$, with $x \ne p+1$.
- $Y$ crosses $P$ and $p+1 \in A^+$, so $y \in A^-$, with $y \ne p-1$.
- Going around $C$ from $p-1$, the ends therefore appear in the order $p-1,\ p+1,\ x,\ y$. They alternate, so $X$ and
  $Y$ cross.

Next, $X$ and $Y$ form an adjacent pair. They cross and have the same colour, and $c$ is proper on $H(G)$, so they cannot
form an edge of $H(G)$.

Now find the consecutive ends:
- $p-1$ and $p+1$ are not consecutive, since $p$ lies between them.
- $x$ and $y$ are not consecutive: every neighbour of $x$ on $C$ lies in $A^+ \cup \{p, q\}$, and $y$ is not there.
- So either $x = p+2$ or $y = p-2$.

If $x = p+2$, then $X = (p-1, p+2)$. One arc of $C$ between its ends contains only $p$ and $p+1$, the ends of $P$ and
$Y$. So $X$ crosses only $P$ and $Y$, and both pairs are adjacent, which makes $X$ isolated in $H(G)$. Recolouring $X$
lowers $\mu$ by 2, a contradiction. The case $y = p-2$ is symmetric (recolour $Y$). ∎

## Remarks and checks

1. **Necessity of "length ≥ 2".** With single-edge chords (the cubic Hamiltonian case), contracting a chord pinches $C$
   and lets one side flip, and (★) fails. Cubic Möbius ladders with $r = 5, 6$ rungs have planarizing matchings,
   although $H$ is not bipartite.
2. **Example.** Take the Möbius ladder with $r$ rungs, each rung subdivided once. All rungs pairwise cross, and the
   adjacent pairs are rungs $i, i+1$. So $H$ is the complement of $C_r$. Therefore this graph is a string graph iff
   $r \le 4$, while the unsubdivided ladders with $r = 5, 6$ are string graphs.
3. **Machine check.** hamthm\*.py enumerates *all* matchings (chord edges included) and tests planarity of $G/M$ with
   networkx:
   - 100 random instances agree with the criterion (all planarizable);
   - 10 random instances where $H$ is not bipartite are confirmed non-planarizable ($n = 12, 13$, six chords);
   - Möbius ladders $r = 3, 4, 5$ agree.

   No disagreements.
4. **Where this stands on the open problem.** This settles the "rigid single cycle" case. The obstruction notes
   (NOTES.md §6–8) show that tree bridges and twisted-cycle bridges on a single cycle also yield only 2-SAT/affine
   relations. What remains open is chord contractions (pinching), i.e. general cubic Hamiltonian graphs, and
   3-connected frames with flips.
