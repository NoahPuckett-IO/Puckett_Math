# Avoiding isosceles triangles in a three-row grid

*Noah Puckett · December 2026 · the three-row conjecture of Chai Wah Wu in OEIS A271914*

**In one sentence.** A three-row grid with n ≥ 5 columns holds at most n+1 (n odd) or n+2 (n even) points with no isosceles triangle.

**Theorem.** For $n\ge5$ the largest subset of a three-row, $n$-column rectangular grid containing no noncollinear isosceles triple has size $n+1$ for odd $n$ and $n+2$ for even $n$.

This is the three-row conjecture of [Chai Wah Wu, A271914](https://oeis.org/A271914/internal), dated 30 November 2016. It is a separate assertion from the general rectangular bound. The [earlier formal refutation](https://lefttosolve.com/p/oeis-a271914) concerns a conjunction containing a false diagonal assertion. We use a [small finite check](check_prefix.py) for short prefixes.

## Construction

Use columns $0,\ldots,L$ where $L=n-1$ and rows $T,M,B$ at heights $0,1,2$. Put $T,M$ at the left end and a single $B$ in each remaining column. For even $n$ replace the final $B$ by $T,M$.

A pair in one end column has length 1, and a point elsewhere cannot lie on its horizontal perpendicular bisector. A point in an end column cannot be equidistant from two interior bottom points, and the distance from an interior point to an end is greater than its horizontal distance to that end. For two bottom points and one end point, equality of a horizontal and a sloping side would require two positive squares to differ by 1 or 4, which is impossible.

For even $n$, a side joining opposite ends has length at least $L$, while every segment from an interior point to either end has squared length at most $(L-1)^2+4<L^2$. For a bottom point at column $j$ to be equidistant from the two end points would require $L(2j-L)$ to be $0$ or $\pm3$. But $L$ is odd and at least 5.

## Columns containing both outer points

Such a column excludes every other middle point by symmetry. If the column is full, it also excludes any other pair of outer points in one column, and its neighboring columns are empty. A column at distance 2 must be empty too, by a right isosceles triangle. At least two distinct columns are empty, so the total is at most $n$.

Otherwise only outer points occur. In each parity of column indices, a double column forces its neighbors at distance 2 to be empty. Along a parity class of length $h$, the number of doubles exceeds the number of empty columns by at most one. Equality requires alternating doubles and empties starting and ending with doubles. Indeed between two doubles there must be an empty, and any intervening run longer than one would require two empties. Thus equality requires odd $h$. When $n$ is odd the two class lengths have opposite parity. This gives the desired bounds.

## Adjacent pairs

The remaining double columns are $X=TM$ and $Y=MB$. A neighbor of $X$ must be empty or $B$, by right isosceles triangles. Both neighbors cannot be $B$ by symmetry. The reflected rule holds for $Y$.

Group doubles at successive distances 2 into maximal chains. If two doubles are distance 2 apart, the column between them is empty. For unlike doubles this follows from the neighbor rule, and for like doubles the remaining single point would be an apex. Moreover the column just outside either end of this pair, if present, must be empty. For example, with $X$ at 0 and a double at 2, the only possible outside point $B$ at $-1$ and the middle point at 2 are both at squared distance 5 from $T$ at 0. Reflection gives all cases.

A chain of $h\ge2$ doubles therefore forces $h-1$ internal empties and one more at each end inside the board. A singleton double forces at least one empty unless it lies on the boundary. The empties charged to distinct chains are disjoint, since distinct chains are separated by at least three columns. Hence the excess of doubles over empties is at most two.

To attain two, both boundary columns must be singleton chains. Every interior chain must be a singleton with exactly one empty neighbor, and every empty must neighbor an interior double. Neither endpoint has an empty neighbor. After reflection the board starts $XB$. We show equality forces even $n$.

## The parity argument

For odd $5\le n\le13$ the finite check below excludes equality. For longer boards it gives the initial columns $XBBBBBB$. Suppose $n$ is odd and let $i\ge7$ be the first column after column 0 that is not a single $B$. It exists because $L$ is double.

Every even column $j$ from $i$ through $\min(i+6,L)$ excludes both $T$ and $M$. Indeed $0<j/2<i$, so a $B$ at $j/2$ would be an apex over equal-height points at 0 and $j$. In particular $L$ is even and must exceed $i+6$.

* If $i$ is odd it cannot be empty, since that would require a double at the even column $i+1$. Thus it contains $T$ or $M$. Reflecting the preceding bottom points about column $i$ excludes $B$ at $i+1,\ldots,i+5$. The even columns $i+1,i+3,i+5$ are empty. Neither neighbor of $i+3$ can be double, since each would have two empty neighbors. This is impossible.
* If $i$ is even it must be empty and $i+1$ double. Reflection about $i+1$ excludes $B$ at $i+3,\ldots,i+6$. In particular $i+4$ and $i+6$ are empty. The empty at $i+4$ cannot use a double at $i+3$, which would join the chain at $i+1$. Nor can it use $i+5$, which has two empty neighbors.

This rules out the excess of two on odd boards.

## Finite check

Run python check_prefix.py with assertions enabled. Starting from $XB$, it appends each of the six possible columns (three singles, two doubles, empty). It rejects a new point exactly when it completes a noncollinear triangle with two equal squared distances. Once both neighbors of an interior column are known, it enforces the necessary empty-neighbor rules above. At lengths 5, 7, 9, 11 and 13 it checks every possible right endpoint for equality. At length 14 it checks that every surviving prefix begins $XBBBBBB$, without imposing any right boundary condition there. The check passed.

The literature search covered the entry, its formalization history and the three-row question under isosceles-free grid terminology. This is a research draft without a priority claim. The unrestricted grid question remains outside its scope.
