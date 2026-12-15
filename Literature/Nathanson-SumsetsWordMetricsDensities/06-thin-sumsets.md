# Thin sets whose sumsets have any density you like

*Noah Puckett · December 2026 · an answer to Question 1 of §5 in Faisant, Grekos, Pandey and Somu, “Additive complements and sumsets with prescribed density” (arXiv:1809.07584)*

**In one sentence.** For every $k\ge 2$ and every $0<\alpha\le 1$ there is a set $A$ that is as thin as a $k$-fold basis can be, about $x^{1/k}$ elements below $x$, and yet $kA+B$ has density exactly $\alpha$ for *every* finite nonempty set $B$.

## The question

Write $kA=\{a_1+\dots+a_k : a_i\in A\}$, with repeats allowed, and let $d$ denote natural density. Since $kA$ has at most $|A\cap[0,x)|^k$ elements below $x$, a set $A$ with $d(kA)>0$ must contain at least about $x^{1/k}$ elements below $x$. The question asks whether this growth rate can be attained while $kA+B$ has a prescribed density $\alpha$.

## The answer

**Theorem.** Fix $k\ge2$ and $0<\alpha\le1$. There is a set $A\subseteq\{0,1,2,\dots\}$ with
$$|A\cap[0,x)| \asymp x^{1/k}$$
such that $d(kA+B)=\alpha$ for every finite nonempty $B\subseteq\{0,1,2,\dots\}$.

One set $A$ works for all $B$ simultaneously. The reason is that $kA$ is, up to a set of density zero, unchanged by any fixed shift.

## The idea

Start from the classical thin basis of order $k$ (Raikov and Stöhr): split the binary digits of every integer into $k$ interleaved groups. Every integer is then *uniquely* a sum of one number from each group, and each group is thin.

To get density $\alpha$ rather than $1$, we throw away part of one group. The part we keep is chosen so that the resulting sumset is a union of long runs of consecutive integers. A union of long runs barely changes under a small shift, so adding a finite $B$ does not change its density.

## The construction

**Step 1: the $k$ digit classes.** For $i=0,1,\dots,k-1$, let $D_i$ be the set of integers whose binary 1s sit only at positions $\equiv i \pmod k$ (positions are counted from $0$ at the right). For example, with $k=2$, $D_0$ uses bits $0,2,4,\dots$ and $D_1$ uses bits $1,3,5,\dots$.

Every $n\ge0$ splits uniquely as $n=d_0+d_1+\dots+d_{k-1}$ with $d_i\in D_i$: just sort its 1-bits by position mod $k$. Also $D_i$ has exactly $2^m$ elements below $2^{km}$, so each class has about $x^{1/k}$ elements below $x$.

**Step 2: the projection.** For an integer $n$, let $\pi(n)$ be the integer formed by bits $0,k,2k,\dots$ of $n$, read as an ordinary binary number. So $\pi(n)$ records the $D_0$-part of $n$.

**Step 3: a density-$\alpha$ set with few “switches.”** Cut the nonnegative integers into the blocks $[t^2,(t+1)^2)$. From each block keep the first $\lfloor \alpha(2t+1)\rfloor$ integers, and call the kept set $E$. Then $E$ has density $\alpha$. More importantly, $E$ switches between “in” and “out” only about $2\sqrt{y}$ times below $y$, so it consists of long runs.

**Step 4: the set $A$.** Keep only the part of $D_0$ whose projection lands in $E$, and keep the other classes whole:
$$A=\{a\in D_0:\ \pi(a)\in E\}\ \cup\ D_1\cup\dots\cup D_{k-1}.$$
Since $A\supseteq D_1$ and $A\subseteq D_0\cup\dots\cup D_{k-1}$, we get $|A\cap[0,x)|\asymp x^{1/k}$.

## Why it works

### 1. The main part of $kA$ is $S=\{n : \pi(n)\in E\}$

If we take exactly one summand from each class, the 1-bits of the summands never overlap, so there are no carries. The sum is then any integer whose $D_0$-part lies in $E$. That is precisely $S$.

### 2. $S$ has density $\alpha$

Look at an aligned binary block $[u2^\ell,(u+1)2^\ell)$. Inside it, the high bits are fixed and the low $\ell$ bits run over every pattern. So $\pi$ sweeps a block of consecutive values evenly, each value hit equally often. Since $E$ has density $\alpha$ on long intervals, a fraction close to $\alpha$ of any long aligned block lies in $S$.

Now cut $[0,x)$ into aligned blocks using the binary expansion of $x$: at most one block of each length. The short blocks are negligible in total, and each long block is close to proportion $\alpha$. Hence $d(S)=\alpha$.

### 3. $S$ is almost shift-invariant

Fix a shift $b\ge0$ and pick $r$ with $2^r>b$. For most $n$, adding $b$ only changes the lowest $r$ bits, so $\pi(n)$ moves by at most $2^{\lceil r/k\rceil}$. Because $E$ consists of long runs, moving $\pi(n)$ a bounded amount almost never moves it across a switch. The remaining $n$, those near the top of their residue class mod $2^r$, make up a fraction at most $b/2^r$.

So $S$ and $S+b$ differ in density at most $b/2^r$, and letting $r\to\infty$ shows they differ by a density-zero set.

### 4. The other sums are negligible

A sum in $kA$ might use some class twice and skip another. Say it uses class $i$ exactly $c_i$ times, with $c_0+\dots+c_{k-1}=k$. Before carrying, each bit position of class $i$ holds a count between $0$ and $c_i$. So below $2^{km}$ there are at most
$$\Big(\prod_{i}(c_i+1)\Big)^m$$
such sums. By the arithmetic–geometric mean inequality, $\prod(c_i+1)<2^k$ unless every $c_i=1$. So these sums form a set of density zero, and there are only finitely many profiles $(c_0,\dots,c_{k-1})$.

### 5. Putting it together

By steps 1 and 4, $kA$ equals $S$ up to density zero. By step 3, $kA+b$ also equals $S$ up to density zero for each fixed $b$. A finite union of such sets still equals $S$ up to density zero, so
$$d(kA+B)=d(S)=\alpha .$$
The growth of $A$ cannot be improved, since $|kA\cap[0,x)|\le|A\cap[0,x)|^k$. For $\alpha=0$ a single point suffices. $\blacksquare$

## What this does not do

Your paper also asks whether such an $A$ can be extracted from Cassels’ basis specifically. This note does not address that.

**Related work.** Grekos, Pandey and Somu (Theorem 1, *Unif. Distrib. Theory* 19, 2024) prescribe two limiting densities for shifts of bounded diameter. The result here gives the equal-density case with optimal thinness and no restriction on $B$.

*This argument was found with substantial help from an AI system (Claude). It has not been independently refereed, and corrections are very welcome.*
