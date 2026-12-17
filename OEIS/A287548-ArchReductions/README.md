# Counting surviving arch configurations

*Noah Puckett · December 2026 · on Roger Ford's A287548 and Hunter Hogan's conjectured columns*

**In one sentence.** Each fixed column of the triangle is a finite combination of Catalan numbers.

[Roger Ford's A287548](https://oeis.org/A287548/internal) starts with the $C_n$ noncrossing perfect matchings on $2n$ ordered points. A reduction deletes the two end points and joins their partners. If the end points were paired to each other, the matching is eliminated. We count original matchings with multiplicity after reduction, as in the entry. Write $T(n,r+1)$ for the number surviving $r$ reductions, $0\le r<n$.

**Theorem.** Each fixed column is a finite linear combination of Catalan numbers. In particular the fifth and sixth columns proposed by Hunter Hogan are
$$\begin{aligned}
T(n,5)&=C_n-C_{n-1}-3C_{n-2}-3C_{n-4},\\
T(n,6)&=C_n-C_{n-1}-4C_{n-2}+C_{n-3}-5C_{n-4}-5C_{n-5}.
\end{aligned}$$

## A cut that separates the reductions from the completions

Draw the points in order around a circle. Add a second color of edges joining $i$ to $2n+1-i$ for $1\le i\le r$. A reduction contracts the path through one added edge and its two incident matching edges. It fails exactly when the added edge closes a cycle, including a doubled edge. Therefore survival is equivalent to the absence of any cycle in the two-colored graph. Indeed, a cycle persists under contraction until its last added edge causes failure. A union of paths never fails.

Read the circle starting at point $2n-r+1$, wrapping around to point 1. All added edges now form a rainbow on the first $2r$ points. Encode the matching by a Dyck path in this order, opening each edge at its first encounter. A cycle can involve only these first $2r$ points, since every other point has degree one. Hence the prefix decides survival.

Let $b_{r,j}$ count acceptable prefixes of length $2r$ ending at height $2j$. With $m=n-r$, reversing the remaining path and exchanging up and down steps gives a nonnegative walk from 0 to $2j$ of length $2m$. Reflection at the first visit to $-1$ gives its count
$$B(m,j)=\binom{2m}{m-j}-\binom{2m}{m-j-1},$$
with out-of-range coefficients zero. Thus $T(n,r+1)=\sum_j b_{r,j}B(n-r,j)$.

## The small prefix counts

Identify the ends of each rainbow edge by giving them the same label. Reading from left to right, the labels are $1,\ldots,r,r,\ldots,1$. Begin with each label in a separate component and the stack empty.

* An up step pushes the current label.
* A down step pops a label and joins its component to that of the current label. Reject the step if the stack is empty or the components already coincide.

This is precisely the cycle test above, since a down step completes one matching edge. Count every surviving stack of size $2j$ with its multiplicity. The following table gives the two successive calculations. The last column lists coefficients in order $C_n,C_{n-1},\ldots,C_{n-r}$.

| $r$ | $b_{r,0},\ldots,b_{r,r}$ | Catalan coefficients |
|---|---|---|
|0|1|1|
|1|0, 1|1, −1|
|2|0, 2, 1|1, −1, −1|
|3|0, 4, 4, 1|1, −1, −2, −1|
|4|0, 10, 12, 6, 1|1, −1, −3, 0, −3|
|5|0, 24, 36, 24, 8, 1|1, −1, −4, 1, −5, −5|

For the conversion, $B(m,0)=C_m$ and $B(m,1)=C_{m+1}-C_m$ by considering the last two steps. For $j\ge1$, the same argument gives
$$B(m,j+1)=B(m+1,j)-2B(m,j)-B(m,j-1).$$
Induction using Pascal's identity yields
$$B(m,j)=\sum_{h=0}^j(-1)^h\binom{2j-h}{h}C_{m+j-h}.$$
This proves the fixed-column formula and the displayed identities. At $r=n-1$ every surviving graph has two vertices of degree one and no cycle, hence is a single path. Closing it gives the connected rainbow matching counted by semi-meanders.

## Checks and sources

The [check](check_arch.py) reproduces both columns of the table using prefixes of at most ten steps. It also enumerates original matchings through $n=9$ and directly replaces each parenthesis word $(A)B(C)$ by $A(B)C$, rejecting a single outer arch. Both methods agree.

The [entry](https://oeis.org/A287548) credits the column-five and column-six conjectures to Hogan in October 2026 and links to [mapFolding](https://github.com/hunterhogan/mapFolding). Searches by identifier and semi-meander reduction terminology found no prior derivation of those columns. This is one research draft, with no claim of priority or external review.

## Prior art found in review (14 Dec 2026)

**Not first.** Left to Solve already lists a merged, Lean-accepted proof of both column conjectures (https://lefttosolve.com/p/oeis-a287548). This draft is an independent human-readable proof.
