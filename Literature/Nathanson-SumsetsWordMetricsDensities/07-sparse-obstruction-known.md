# A zero-density summand that forbids every intermediate density

*Noah Puckett · December 2026 · on §5, Questions 3 and 6 of Faisant, Grekos, Pandey and Somu (arXiv:1809.07584)*

**In one sentence.** A zero-density summand can forbid every intermediate density, but Leonetti had already shown this, so the note is kept only for its estimates.

**Prior result.** [Paolo Leonetti, On the density of A+B when B has few elements, Theorem 1.10](https://arxiv.org/abs/2609.29660) already gives a zero-density counterexample to the universal existence question. This note is retained for the arguments and estimates. No closure or priority claim is attached to it.

[Faisant, Grekos, Pandey and Somu, §5, Q3 and Q6](https://arxiv.org/pdf/1809.07584#page=11) ask whether zero asymptotic density of a prescribed summand suffices. The answer is negative even with an arbitrarily slowly growing factor above logarithmic size.

**Theorem.** Given any nondecreasing $f(x)\to\infty$, there is an infinite $B\subseteq\mathbb N_0$ containing zero, with
$$|B\cap[0,x)|=O(f(x)\log x),\qquad d(B)=0,$$
such that for every $C\subseteq\mathbb N_0$,
$$\underline d(C+B)>0\quad\Longrightarrow\quad\overline d(C+B)=1.$$
In particular the attainable natural densities are precisely 0 and 1, including when $C=kA$ for any fixed positive integer $k$. A singleton and the full set give the two endpoints.

### A mixing lemma

For $M\ge 2$ and $0<\eta<1$ there is a probability measure $\nu$ on the cyclic group of order $M$ supported on at most $\lceil 8\eta^{-2}\log(8M)\rceil$ points with every nontrivial Fourier coefficient of modulus at most $\eta$.

Indeed sample that many independent uniform points, say $s$ of them, and give them equal mass with multiplicity. For a nontrivial character each real or imaginary part has mean zero and lies in $[-1,1]$. For such a random variable $X$, convexity gives $\mathbb E e^{tX}\le\cosh t\le e^{t^2/2}$. Exponential Markov with $t=\eta/\sqrt2$ bounds either tail of the sample average beyond $\eta/\sqrt2$ by $e^{-s\eta^2/4}$. A union bound over the two parts, both signs and all nontrivial characters gives probability less than one of any violation.

Put $D=\operatorname{supp}\nu$. For any set $F$ of group density $\rho>0$, average $1_F(x-d)$ against $\nu(d)$. The average has mean $\rho$ and variance at most $\eta^2\rho(1-\rho)$ by orthogonality of characters, since the nonconstant Fourier coefficients are multiplied by numbers of modulus at most $\eta$. The average vanishes outside $F+D$, so
$$1-\frac{|F+D|}{M}\le\frac{\eta^2}{\rho}.$$
This single choice of $D$ works for every $F$.

### Construction and verification

Begin with $B=\{0\}$. At stage $j\ge2$ let $K$ be the current cardinality and set $\eta=1/(j\sqrt K)$. Choose an integer $M$ above all previous elements and all previous stage endpoints, so large that
$$K+j\lceil8\eta^{-2}\log(8M)\rceil\le \min\{M/j,\ f(M)\log M\}.$$
This is possible since $j,K$ are fixed at this step. Take the support $D$ from the lemma, represented in $[0,M)$, and insert the $j$ translates
$$D+M,\ D+2M,\ \ldots,\ D+jM.$$
Set the stage endpoint to $(j+1)M$. For every cutoff from this $M$ up to the next stage start, the count is at most $M/j$ and at most $f(M)\log M$. Both asserted sparsity conclusions follow, including inside a block.

Now fix any $C$ with $\underline d(C+B)>\delta>0$. At every sufficiently late stage, sums below $M$ must use one of the $K$ old elements because both summands are nonnegative. Hence
$$K|C\cap[0,M)|\ge |(C+B)\cap[0,M)|\ge\delta M.$$
View this initial piece of $C$ as $F$ modulo $M$. The mixing lemma gives $|F+D|/M\ge1-1/(\delta j^2)$ in the cyclic group.

Every covered residue $r$ has an integer representation $c+d=r$ or $r+M$ with $c,d\in[0,M)$. For each $2\le t\le j$, either representation yields $r+tM\in C+B$ by using translate $t$ or $t-1$, respectively. Thus at cutoff $(j+1)M$ the occupied fraction is at least
$$\frac{j-1}{j+1}\left(1-\frac1{\delta j^2}\right)\longrightarrow1.$$
This proves the implication. In particular $B$ is chosen before $C$, $k$ or the desired density.

### Deterministic alternative for the zero-density conclusion

One can avoid probability and Fourier analysis if the near-logarithmic bound is dropped. For a large prime $p$ let $M=p(p-1)$ and identify the cyclic group with $\mathbb Z/(p-1)\times\mathbb F_p$ by CRT. Take the classical Ruzsa Sidon set $D=\{(i,g^i):i\bmod(p-1)\}$ for a primitive root $g$. Each nonzero difference occurs at most once since its first coordinate $a$ fixes the nonzero multiplier $g^a-1$ in the second-coordinate equation $(g^a-1)g^i=b$ whenever $a\ne0$. First coordinate zero gives only the zero difference.

For $F$ of size $u$, the sum representation counts have second moment at most $u(p-1)+u(u-1)$ by this uniqueness. Cauchy–Schwarz gives
$$\frac{|F+D|}{M}\ge\frac{p-1}{p}\frac{u}{u+p-2}.$$
Choose $p>j^2(K+1)$ sufficiently large that the starting and density bounds $M$ above the last endpoint and $K+j(p-1)\le M/j$ hold. Since $u\ge\delta M/K$, the displayed fraction tends to one. The same lifting argument finishes the proof.

**Distinction from known positive results.** [Leonetti and Tringali, Theorem 2.3](https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/on-the-density-of-sumsets-ii/1383536D1B9DD7DE84F396A53E04847E) assume zero Buck density. Our $B$ meets every residue class modulo every fixed modulus. Otherwise taking $C$ to be the multiples of such a modulus would give a positive intermediate density. Thus its upper Buck density is one. [Grekos, Pandey and Somu](https://pcwww.liv.ac.uk/~karpenk/JournalUDT/vol19/no1/07_10-2478-udt-2024-0007.pdf) treat finite shifts. The counterexample resolves the universal existence question for zero natural density and gives no classification of all infinite summands.
