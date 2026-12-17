# Area of a right-angle spirolateral

*Noah Puckett · December 2026 · on Brooklyn Appling's OEIS A402918*

**In one sentence.** The area of a right-angle spirolateral is an explicit quadratic in each of three index classes, as Appling conjectured.

[Brooklyn Appling's A402918](https://oeis.org/A402918/internal) counts unit squares with nonzero winding number. Walk east, north, west, south in turn, cycling through the lengths $1,\ldots,k$. Stop when the position, direction and length cycle all reset. The index $n$ lists the positive orders $k$ not divisible by four.

**Theorem.** For $m\ge0$ and $t=2m$, the areas are

| Index | Order | Area |
|---|---|---|
| $3m+1$ | $4m+1$ | $12t^2+4t+1$ |
| $3m+2$ | $4m+2$ | $7t^2+5t+2$ |
| $3m+3$ | $4m+3$ | $12(t+1)^2-4(t+1)$ |

Substituting $m$ gives the three polynomials in the conjecture.

## A shortcut for one block

Call one run of lengths $1,\ldots,k$ a block. Write $O=(0,0)$ and start east. After $4j$ steps we are at $(-2j,-2j)$, since each group of four moves by $(-2,-2)$. The next three vertices are
$$(2j+1,-2j),\quad (2j+1,2j+2),\quad (-2j-2,2j+2).$$

Replace a block by a shorter path with the same endpoints. The original followed by the reversed shortcut is a closed loop. Thus the whole walk has winding equal to the sum of the loop windings and the winding of the joined shortcuts. We evaluate at cell centers, so boundaries never need a convention.

On any horizontal line through cell centers, if all downward crossings of a loop are to the left of all upward crossings, the winding is positive between the extreme crossings and zero elsewhere. Indeed, scanning from the left, each downward crossing adds one and each upward crossing subtracts one. Repeated crossings count with multiplicity.

## Orders $4m+1$ and $4m+2$

For order $4m+1$ use the shortcut
$$O\to(0,-t)\to(t+1,-t).$$
For order $4m+2$ append the actual last step north to $(t+1,t+2)$, which cancels in the loop.

In both loops all downward edges have negative abscissas and all upward edges have nonnegative abscissas. For $t>0$ the last downward edge runs the full height at $x=-t$, from $y=t$ to $y=-t$. The rightmost upward crossing on every occupied row lies between $0$ and $t-1$, by the vertex list. Thus the loop covers the entire rectangle $[-t,0]\times[-t,t]$ and any additional cells lie in $[0,t]\times[-t,t]$. For $t=0$ the loop is empty.

* At order $4m+1$ the four successive shortcuts turn by a quarter turn between blocks. Together they trace the square $[0,2t+1]\times[-t,t+1]$ counterclockwise. Each loop adds a rectangle of area $2t^2$ outside its own side. The rectangles have disjoint interiors, and all other loop cells lie inside the square. The total is $(2t+1)^2+8t^2$.
* At order $4m+2$ the second shortcut is a half turn of the first, starting at its endpoint. The two trace $[0,t+1]\times[-t,2t+2]$ counterclockwise. The two exterior rectangles lie on opposite sides, giving $(t+1)(3t+2)+4t^2$.

## Order $4m+3$

Put $s=t+1$. The endpoint is $(-s-1,s+1)$. Use the shortcut
$$O\to(0,s+1)\to(-s-1,s+1).$$
The next block turns clockwise by a quarter turn. Each horizontal or vertical return from the common center $(0,s+1)$ cancels the first segment of the next shortcut, cyclically. The shortcuts contribute zero winding.

Move the origin to that center. The last upward edge is now at $x=s$, spanning $-2s\le y\le0$. The last actual downward edge, when present, lies at $x=1-s$ and spans $-2s\le y\le-2$. The reversed shortcut adds a downward edge at $x=0$ on the top $s+1$ rows. All other vertical edges lie between the outer ones, with downward edges on the left and upward edges on the right. The vertex list therefore gives exactly
$$[0,s]\times[-2s,0]\quad\text{and}\quad[1-s,0]\times[-2s,-2]$$
as the two rectangles making up the loop's support. This also holds at $s=1$, when the second rectangle is empty.

The four rotated copies cover the central square $[-s,s]^2$, one quadrant from each first rectangle. Outside it, each loop contributes a strip of depth $s$ and width $2s-1$. The strips lie on different sides, and all windings are nonnegative. The area is $4s^2+4s(2s-1)$, as claimed.

Finally, summing the three quadratic sequences using $\sum_{m\ge0}m^2z^m=z(1+z)/(1-z)^3$ and its lower-degree counterparts gives the conjectured generating function
$$\frac{x(1+2x+8x^2+54x^3+34x^4+72x^5+41x^6+20x^7+16x^8)}{(1-x^3)^3}.$$

## Status

Full draft for the [entry](https://oeis.org/A402918). The 14 December 2026 search by identifier, author and winding-area description found [general background](https://mathworld.wolfram.com/Spirolateral.html) but no proof of these formulas. The generating function and area formula are one result. No priority or external review is claimed.
