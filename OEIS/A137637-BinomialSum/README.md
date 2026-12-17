# Mathar's order-5 recurrence for a binomial sum is true

*Noah Puckett · December 2026 · a conjecture by R. J. Mathar in OEIS A137637*

**In one sentence.** The sum of binomial(2k+2,k)·binomial(2k+2,n−k) satisfies Mathar's recurrence with polynomial coefficients for all n ≥ 5.

For $a_n=\sum_{k=0}^n\binom{2k+2}{k}\binom{2k+2}{n-k}$, [R. J. Mathar's conjecture](https://oeis.org/A137637/internal) is the identity $\sum_{j=0}^5 P_j(n)a_{n-j}=0$ for $n\ge5$, where
$$\begin{aligned}
P_0(n)&=-(n+2)(73n-24),\\
P_1(n)&=2(70n^2+184n+211),\\
P_2(n)&=1113n^2+126n+604,\\
P_3(n)&=4(456n^2-525n+122),\\
P_4(n)&=4(310n^2-696n+291),\\
P_5(n)&=2(79n-63)(2n-5).
\end{aligned}$$

**Proof.** Put $z=x(1+x)^2$, $D=1-4z$, $R=1/(2x^2(1+x)^2)$ and $H=(1+D)/(2\sqrt D)$, taking the square root with constant term one. Summing first over $n$ gives
$$A(x)=\sum_{n\ge0}a_nx^n=(1+x)^2\sum_{k\ge0}\binom{2k+2}{k}z^k=R(H-1).$$
For the last equality, write $H=(1-2z)/\sqrt{1-4z}$. The coefficient of $z^{k+2}$ is $\binom{2k+4}{k+2}-2\binom{2k+2}{k+1}=2\binom{2k+2}{k}$, and the constant and linear terms are 1 and 0.

Let $\theta=x\,d/dx$ and $L=\sum_{j=0}^5 x^jP_j(\theta+j)$. Then $[x^n]LA$ is exactly the proposed left side, with negative subscripts taken as zero.

We show that $L(RH)=0$ and $L(R)=-48(1+x)$. Here are the polynomial details. Since $\theta R/R=-2(1+2x)/(1+x)=b$, the product rule gives
$$R^{-1}L(Rf)=W\theta^2 f+V\theta f+Uf.$$
Writing $P_j(y)=c_jy^2+d_jy+e_j$ gives the coefficients below.
$$\begin{aligned}
W&=\sum x^jc_j=-(1+x)(79x+73)D,\\
V&=\sum x^j(2c_j(j+b)+d_j)\\
&=-2(205x^5+760x^4+1026x^3+363x^2-190x-85),\\
U&=\sum x^j(P_j(j+b)+c_j\theta b)=-96x^2(1+x)^3.
\end{aligned}$$
All sums run from 0 to 5 and $\theta b=-2x/(1+x)^2$. Taking $f=1$ gives the asserted value of $L(R)$.

For $f=H$, put $T=\theta D=-4x(1+x)(1+3x)$. Differentiation gives
$$\theta H=\frac{(D-1)T}{4D^{3/2}},\qquad
\frac{\theta^2 H}{\theta H}=\frac{T}{D-1}+\frac{\theta T}{T}-\frac{3T}{2D}.$$
To check cancellation, use the following rational identity, obtained by inserting the factored $D-1$ and $T$.
$$W\left(\frac{T}{D-1}+1+\frac{x}{1+x}+\frac{3x}{1+3x}-\frac{3T}{2D}\right)+V
=\frac{12D(1+D)}{1+3x}.$$
After multiplication by $1+3x$ both sides are polynomials. The middle three terms in parentheses equal $\theta T/T$. Multiplying the right side by $\theta H$ gives $96x^2(1+x)^3H=-UH$. This proves $L(RH)=0$.

Consequently $LA=48(1+x)$. Every coefficient from degree two onward vanishes, proving the recurrence throughout its stated range.

## Status

The [sequence entry](https://oeis.org/A137637) supplies the generating function and labels the recurrence a conjecture dated 11 December 2026. The generating function alone already implies D-finiteness. The argument verifies the specific coefficients proposed by Mathar. Searches by identifier and recurrence coefficients on 14 December 2026 found no earlier proof of this exact identity. No priority or external review is claimed.
