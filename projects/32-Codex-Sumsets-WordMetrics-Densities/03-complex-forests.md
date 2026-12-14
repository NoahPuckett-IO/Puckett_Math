# Prefix codes in forests of complex numbers

[Nathanson, Forests of complex numbers, §3, question 5](https://www.theoryofnumbers.com/melnathanson/pdfs/nath2017-165.pdf#page=10) asks for free semigroups of each rank $k\ge3$ and their forests. We give a class, identify every root and component, and give a compressed same-tree test related to question 4. Count these together. [Left-right pairs and complex forests](https://arxiv.org/pdf/1810.04349) already answers questions 1 and 2. We use no novelty claim for binary rootedness or free generation by the two elementary matrices.

### Binary addresses

Let $D$ be the open first quadrant, $L(z)=z/(1+z)$ and $R(z)=z+1$. Words act by composition with the leftmost letter outermost. Both matrices have nonnegative integral entries and determinant one. Write $z=P/Q$ starting with $(P,Q)=(z,1)$. The two operations add $P$ to $Q$ or $Q$ to $P$ respectively. Throughout, $\Im(P\bar Q)=y=\Im z>0$. Membership in $D$ amounts to $d=\Re(P\bar Q)>0$.

An outer $L$ can be removed exactly when $d>|P|^2$, an outer $R$ exactly when $d>|Q|^2$. Subtract the corresponding vector. Both tests cannot succeed since $d\le |P||Q|$. Equality in a test disallows that subtraction because the quadrant is open.

Group successive identical subtractions. For instance remove $\lceil d/|Q|^2\rceil-1$ copies of $R$ when permitted. Each subtraction decreases the changed norm because the residual vector has strictly positive dot product with the unchanged vector. Both norms stay at most $M=\max(1,|z|)$ and at least $y/M$ by the invariant area.

Read any finite reduction backward. At each addition the new norm exceeds both previous norms. After two alternating nonempty runs, the smaller squared norm is at least twice the original smaller squared norm, since each vector has been updated and their dot product remains positive. Thus the number of runs is $O(1+\log(M^2/y))$. Each run is finite by the ceiling formula. Consequently every $z$ has a unique address $w$ and binary root $u$ with
$$z=w(u),\qquad u\in D,\qquad \Re u\le1,\qquad \Re(1/u)\le1.$$
Conversely each such pair gives that address, since each prepended letter can be removed and no alternative is possible.

### A class of every rank

Take any finite prefix-free collection $C$ of at least two nonempty binary words. The corresponding matrices freely generate a semigroup. Indeed acting on the binary root $1+i$ records the concatenation exactly, and prefix-free decoding is unique. The images $c(D)$ for $c\in C$ are pairwise disjoint because they are precisely the address cylinders beginning in $c$.

Parse the address from the left, repeatedly removing a matching codeword until none matches. Write the result as $w=c_1\cdots c_t v$. Then $v(u)$ is the unique root of the component. Its vertices are precisely
$$\{a_1\cdots a_j v(u): j\ge0,\ a_i\in C\}.$$
Edges prepend a codeword. Removing a codeword strictly shortens the address, and the residual suffix and binary root are unchanged along each edge. This proves the full rooted tree description including distinctness and exhaustion. In fact if one codeword is a proper prefix of another, their image cylinders nest, so disjointness fails.

For an explicit strictly positive family take
$$C_k=\{R^j L:1\le j\le k\},\qquad R^j L=\begin{pmatrix}1+j&j\\1&1\end{pmatrix}.$$
The image of $L$ is the upper half of the open disk with diameter $[0,1]$ on the real axis, by $\Re(1/z)>1$. Consequently the roots are the quadrant with the open half-disks of diameters $[j,j+1]$, $1\le j\le k$, removed. Their circular boundaries inside the quadrant remain roots. Every root has exactly $k$ children and every other vertex has one parent and $k$ children.

### Same-tree test and its input model

For any fixed such code compare the binary roots and the undecoded suffixes of two addresses. This works on all of $D$ with exact arithmetic, order and equality. For rational real and imaginary coordinates given in binary, the test takes polynomial bit time. Clear the two coordinate denominators at the start by scaling both vectors by a common positive integer. All subsequent vector coordinates are integers bounded by the initial maximum norm after scaling, so each uses $O(B)$ bits for input size $B$. The area bound gives $O(B)$ runs and each quotient uses $O(B)$ bits. Compare final fractions by cross multiplication.

For clarity, decoding need never expand an exponential run. Let $K$ be the maximum codeword length. If a run starts with at least $K$ identical letters, the only possible match is a pure power of that letter. If present, remove the maximum whole number of copies of that pure power in a single division. Otherwise stop. A shorter initial run can be handled by inspecting at most $K$ letters per match. Each such match consumes a letter from the short run, so there are at most $K$ such matches per run. This includes the code consisting of $L^u,R^v$, where run lengths can simply be divided by the corresponding exponent. An incomplete final prefix remains in the root address.

**Limit of the algorithmic statement.** Arbitrary real coordinates supplied only by approximations need not admit an equality test. The geometric construction in question 5 does not depend on any representation of the coordinates.
