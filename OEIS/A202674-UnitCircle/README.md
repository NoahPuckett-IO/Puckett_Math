# Every zero of the odd-number self-fusion polynomials lies on the unit circle

*Noah Puckett · December 2026 · a conjecture by Peter Bala in OEIS A202674*

**In one sentence.** The substitution x = w² turns each row polynomial into Chebyshev polynomials in (w + 1/w)/2, which forces every zero onto |x| = 1.

[Peter Bala's conjecture in A202674](https://oeis.org/A202674/internal) says that every zero of every row polynomial lies on the unit circle. Number the rows from zero and write $P_n(x)$ for the polynomial in row $n$. The entry gives
$$\sum_{n\ge0}P_n(x)t^n=\frac{(1+xt)(1+t)}{(1-xt^2)(1-xt)^2(1-t)^2}.$$
Indeed, the matrix entry at zero-based indices $i,j$ is $\sum_{h=0}^{\min(i,j)}(2i-2h+1)(2j-2h+1)$. Summing with weights $(xt)^it^j$ gives two copies of the odd-number series and the geometric factor $1/(1-xt^2)$.

**Proof.** Put $x=w^2$, $t=z/w$ and $c=(w+w^{-1})/2$, where $w\ne0$. The transformed series is
$$\frac{1+2cz+z^2}{(1-z^2)(1-2cz+z^2)^2}
=\left(1+2c\frac{\partial}{\partial c}\right)
\frac{1}{(1-z^2)(1-2cz+z^2)}.$$

Let $U_j$ be the Chebyshev polynomials of the second kind, with generating function $1/(1-2cz+z^2)$. The coefficient inside the derivative is
$$B_n(c)=\sum_{j=0}^{\lfloor n/2\rfloor}U_{n-2j}(c)
=U_{\lfloor n/2\rfloor}(c)U_{\lceil n/2\rceil}(c).$$
For the last equality, put $c=\cos\theta$ and sum $\sin((n+1-2j)\theta)/\sin\theta$ by telescoping after multiplication by $2\sin^2\theta$. Thus $B_n$ has degree $n$, parity $n$, and all its roots in $(-1,1)$, since $U_j$ has roots $\cos(\ell\pi/(j+1))$ for $1\le\ell\le j$.

We have $w^{-n}P_n(w^2)=Q_n(c)$, where $Q_n=B_n+2cB_n'$. To locate the zeros of $Q_n$, consider
$$\frac{d}{dc}\bigl(\sqrt c\, B_n(c)\bigr)=\frac{Q_n(c)}{2\sqrt c}\qquad(c>0).$$
Between zero and the first positive root of $B_n$, and between consecutive distinct positive roots, Rolle's theorem gives a zero of $Q_n$. A positive root of multiplicity $h$ also contributes $h-1$ zeros there. Hence $Q_n$ has at least as many positive zeros as $B_n$, counted with multiplicity. This remains true if there are none. Parity gives the same count on the negative side. At zero each coefficient of $c^j$ is multiplied by $1+2j$, preserving both the order of vanishing and the degree. These zeros account for the full degree $n$.

Finally $P_n(0)=2n+1$. For any root $x$ choose $w^2=x$. Then $c$ is real and $|c|<1$, so $w=c\pm i\sqrt{1-c^2}$ has modulus one. Thus $|x|=1$.

## Status

The [entry](https://oeis.org/A202674) supplies the generating function and dates the conjecture 7 December 2026. Searches on 14 December by identifier, author, self-fusion and unit-circle terminology found no proof in the results checked. This draft makes no claim of priority or external review.
