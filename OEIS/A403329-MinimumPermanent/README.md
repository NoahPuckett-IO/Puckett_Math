# Minimum permanent of a Hessenberg–Toeplitz matrix

*Noah Puckett · December 2026 · a conjecture by Fatih Sik in OEIS A403329*

**In one sentence.** The minimum permanent occurs at b = 1 and x_j = j + 1, and the minima satisfy a_n = 4a_{n−1} − 2a_{n−2}.

[Fatih Sik's conjecture, A403329](https://oeis.org/A403329/internal), concerns an $n$ by $n$ matrix with constant subdiagonal $b$, first row $(x_1,\ldots,x_n)$, constant diagonals and zeros below the subdiagonal. The $n+1$ labels permute $1,\ldots,n+1$.

**Theorem.** For every $n\ge2$ the minimum permanent occurs at $b=1$ and $x_j=j+1$. The minima satisfy
$$a_2=7,\quad a_3=24,\quad a_n=4a_{n-1}-2a_{n-2}\quad(n\ge4).$$

## Counting by the first row

Let $P_m$ be the permanent of the leading square of order $m$, with $P_0=1$. If the first row uses column $j$, columns $1,\ldots,j-1$ force rows $2,\ldots,j$ to use the subdiagonal in order. The remaining square has order $m-j$. Thus
$$P_m=\sum_{j=1}^m x_j b^{j-1}P_{m-j}.$$

With the proposed labels write $u_m=P_m$. Extending those labels indefinitely gives
$$\sum_{m\ge0}u_mz^m=\frac1{1-\sum_{j\ge1}(j+1)z^j}
=\frac{(1-z)^2}{1-4z+2z^2}.$$
Hence $u_0,u_1,u_2,u_3,u_4=1,2,7,24,82$, and $u_m=4u_{m-1}-2u_{m-2}$ for $m\ge3$. In particular $u_m/u_{m-1}\le7/2$ for $m\ge2$. The ratio starts at $7/2$, and the increasing map $r\mapsto4-2/r$ takes $7/2$ below itself.

## Sorting when the subdiagonal is 1

Suppose $x_i>x_{i+1}$. Interpolate from the swapped order back to the original by increasing the earlier label and decreasing the later one at unit speed. Put $X(z)=\sum_{j=1}^n x_jz^j$ along this path. The derivative of the permanent is
$$[z^{n-i}](1-z)(1-X(z))^{-2}.$$
Indeed the recurrence gives $P_n=[z^n](1-X(z))^{-1}$. The coefficients of $(1-X)^{-1}$ are nondecreasing, since each is at least $x_1$ times the preceding one and $x_1\ge2$. Thus $(1-z)(1-X)^{-1}$ has nonnegative coefficients, and multiplying by $(1-X)^{-1}$ preserves that property. Swapping out an inversion cannot increase the permanent. Sorting gives the proposed order.

## Ruling out larger subdiagonals

For $b\ge2$ only the first few terms of the recurrence are needed. The following rows give lower bounds for the weights $x_j b^{j-1}$, using only columns that exist.

| Diagonal | First weights | Lower bounds for $P_2,P_3,P_4$ |
|---|---|---|
| $x_1=1$ | $1,6,12,8$ | $7,25,87$ |
| $x_1=2$ | $2,3,9$ | $7,29,97$ |
| $x_1\ge3$ | $3,2$ | $11,39,139$ |

For the first row, $b,x_2$ are distinct integers at least 2. If $b=2$ then $x_3\ge3$, and otherwise $b^2x_3\ge18$. For the second row $b\ge3$. The last row uses $x_2\ge1$. Substitution gives the bounds in the table.

Now let $m\ge5$ and assume $P_j\ge u_j$ for $2\le j<m$. Write $r=2/7$. Keeping at most three terms gives
$$\frac{P_m}{u_{m-1}}\ge
\begin{cases}
1+6r+12r^2 & (x_1=1),\\
2+3r+9r^2 & (x_1=2),\\
3+2r & (x_1\ge3).
\end{cases}$$
Each bound exceeds $7/2$, while $u_m/u_{m-1}\le7/2$. This proves the induction and the theorem. At order 1 the minimum is 1, so the recurrence for the actual minima starts at order 4.

## Sources and status

The [entry](https://oeis.org/A403329) records a check through order 16 and links to [Sik's computations](https://github.com/FatihSik/oeis/tree/main/A403325-hessenberg-toeplitz). The search on 14 December 2026 covered the identifier, the author and the minimum-permanent problem under both matrix names. The argument is a research draft. No priority or external review is claimed.
