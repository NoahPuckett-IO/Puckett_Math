# Row numbering in the second-order Eulerian transform

*Noah Puckett · December 2026 · on Per Alexandersson's recurrence in OEIS A395454 (already proved elsewhere)*

**In one sentence.** The recurrence holds once the rows are numbered from 1; we give it in both numbering conventions.

[Per Alexandersson's recurrence in A395454](https://oeis.org/A395454/internal) works if the first row is numbered 1. The displayed examples number it 0. We prove the intended recurrence and give the formula in both conventions.

Let $P_n(t)$ be the polynomial in the row labeled $[n]$ in the examples, so $P_0=1$, $P_1=0$, $P_2=2t$. Then
$$P_n=(n-1)(1+t)P_{n-1}+t(1-t)P'_{n-1}+2(n-1)tP_{n-2}\qquad(n\ge2).$$
Consequently $Q_n=P_{n-1}$ satisfies the printed recurrence for $n\ge3$,
$$Q_n=(n-2)(1+t)Q_{n-1}+t(1-t)Q'_{n-1}+2(n-2)tQ_{n-2}.$$
Using the latter formula on zero-based rows instead gives $4t$ at index 3, whereas the table has $6t+2t^2$.

## Proof

Let $E_j(u)$ be the [second-order Eulerian polynomial](https://oeis.org/A201637) in ascending powers, starting with $E_0=1$. Its recurrence is
$$E_j=(1+(2j-2)u)E_{j-1}+u(1-u)E'_{j-1}.$$
Indeed, insert the adjacent pair of new largest symbols into a Stirling permutation of order $j-1$ with $d$ descents. The $d$ descent gaps and the final gap preserve the count. The remaining $2j-2-d$ gaps add one descent.

Reversing via $R_j(t)=t^jE_j(1/t)$ gives
$$R_j=(jt+j-1)R_{j-1}+t(1-t)R'_{j-1}.$$
The binomial convention of the array is $\binom{-j-1}{-n-1}=(-1)^{n-j}\binom nj$ for $0\le j\le n$ (use the complementary lower index $n-j$). The power $t^k$ corresponds to the Eulerian index $n-k$. Thus
$$P_n=\sum_{j=0}^n\binom nj(-t)^{n-j}R_j.$$

Write $R(z,t)$ and $P(z,t)$ for the exponential generating functions in the row index. We have $P=e^{-tz}R$. Multiplying the recurrence for $R_j$ by $z^{j-1}/(j-1)!$ and summing yields
$$R_z=(1+t)zR_z+tR+t(1-t)R_t.$$
Substitute $R=e^{tz}P$ and cancel $tP$ on both sides. The two terms in $zP$ combine to give
$$P_z=(1+t)zP_z+t(1-t)P_t+2tzP.$$
Comparing coefficients of $z^{n-1}/(n-1)!$ proves the formula.

## Status

[Left to Solve](https://lefttosolve.com/p/oeis-a395454) records an earlier refutation at index 2. Its statement review also identifies the index shift and checks the corrected recurrence through index 8. The argument here establishes the positive identity under one-based numbering. Because of the indexing ambiguity and prior refutation, this note is excluded from the closure count.
