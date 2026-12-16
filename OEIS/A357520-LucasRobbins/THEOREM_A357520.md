# The Lucas product has coefficients in {−2, …, 2}

*Noah Puckett · December 2026 · a proof of Ira Gessel's conjecture in OEIS A357520*

**In one sentence.** Once the out-of-order factor for $L_0=2$ is removed, the product $\prod_{k\ge1}(1-x^{L_k})$ over the Lucas numbers has every coefficient in $\{-1,0,1\}$, so the full product has every coefficient in $\{-2,\dots,2\}$.

## The question

The Lucas numbers are $L_0=2,\ L_1=1,\ L_2=3,\ L_3=4,\ L_4=7,\dots$, with $L_{k}=L_{k-1}+L_{k-2}$. OEIS A357520 lists the coefficients of
$$\prod_{k\ge0}\bigl(1-x^{L_k}\bigr).$$
Gessel conjectured (March 2026) that **all of them lie in $\{-2,-1,0,1,2\}$.**

## The answer

**Theorem.** Let
$$B(x)=\prod_{k\ge1}\bigl(1-x^{L_k}\bigr)=\sum_{m\ge0} b(m)\,x^m .$$
Then $b(m)\in\{-1,0,1\}$ for every $m$.

Since A357520 is $(1-x^2)B(x)$, its coefficients are $b(m)-b(m-2)\in\{-2,\dots,2\}$. This proves the conjecture, and the bound is sharp, since the coefficient of $x^5$ is $2$.

This is the Lucas analogue of the Fibonacci theorem that $\prod_{k\ge2}(1-x^{F_k})$ has coefficients in $\{-1,0,1\}$. That theorem is usually credited to Robbins (1996), but it was first proved by Beresin, Levine and Lubell (1971). The factor for $L_0=2$ breaks the pattern only because $2$ sits out of order, between $L_1=1$ and $L_2=3$.

## The idea

Cut the infinite product off after $n$ factors. The finite product is *anti-palindromic*: reading its coefficients backwards gives the same list up to a sign. Each new coefficient of $B$ can therefore be written as a difference of two older coefficients. The proof then shows that **whenever both of these older coefficients are nonzero, they are equal and cancel.** So at most one nonzero term survives, and the coefficient stays in $\{-1,0,1\}$.

## Notation and three facts

Write $A_n(x)=\prod_{k=1}^{n}(1-x^{L_k})$ (with $A_0=1$) and $a_n(m)$ for its coefficient of $x^m$. Put $R_n=L_n-3$, and let $b(m)=0$ for $m<0$.

**(F1) Degree.** $L_1+\dots+L_n=L_{n+2}-3$, so $\deg A_n=R_{n+2}$.

**(F2) Anti-palindromy.** $x^{R_{n+2}}A_n(1/x)=\prod_{k=1}^n(x^{L_k}-1)=(-1)^nA_n(x)$, so
$$a_n(m)=(-1)^n\,a_n(R_{n+2}-m).$$

**(F3) Stabilization.** For $k\ge1$ the $L_k$ increase, so later factors do not affect low powers of $x$:
$$b(m)=a_n(m)\qquad\text{whenever } m<L_{n+1}.$$

## The proof

*Step 1: a reflection formula.* For $n\ge2$ and $0\le j<L_{n-1}$ with $j\le R_n$,
$$b(R_n-j)=(-1)^n\,b(j)-b(R_{n-2}-j).$$

*Why:* put $r=R_n-j<L_n$. By (F3), $b(r)=a_{n-1}(r)$. Splitting off the last factor of $A_{n-1}$ gives $a_{n-1}(r)=a_{n-2}(r)-a_{n-2}(r-L_{n-1})$.
- In the first term, (F2) with $\deg A_{n-2}=R_n$ gives $(-1)^n a_{n-2}(j)$, which equals $(-1)^n b(j)$ by (F3), since $j<L_{n-1}$.
- In the second term, $r-L_{n-1}=R_{n-2}-j<L_{n-1}$, so it equals $b(R_{n-2}-j)$ by (F3).

*Step 2: the sign rule.* **For $0\le j\le R_n$, if $b(j)$ and $b(R_n-j)$ are both nonzero, then $b(R_n-j)=(-1)^n b(j)$.**

*Why:* by induction on $n$. For $n=0,1$ there is nothing to prove, since $R_n<0$. For $n\ge2$, by symmetry we may take $j\le R_n/2$, and then $j<L_{n-1}$ because $L_n-3<2L_{n-1}$. So Step 1 applies.
- If $j>R_{n-2}$, or $b(R_{n-2}-j)=0$, Step 1 gives $b(R_n-j)=(-1)^nb(j)$ directly.
- Otherwise $b(j)$ and $b(R_{n-2}-j)$ are both nonzero. By the rule for $n-2$ they satisfy $b(R_{n-2}-j)=(-1)^nb(j)$, and then Step 1 gives $b(R_n-j)=0$, contrary to the assumption.

*Step 3: the main recursion.* Directly, $b(0),b(1),b(2)=1,-1,0$. For $m\ge3$ choose $n\ge2$ with $L_n\le m<L_{n+1}$ and write $m=L_n+j$ with $0\le j<L_{n-1}$. By (F3), $b(m)=a_n(m)=a_{n-1}(m)-a_{n-1}(j)$.
- The second term is $b(j)$ by (F3).
- For the first term, (F2) gives $(-1)^{n-1}a_{n-1}(R_{n-1}-j)$. That index is below $L_n$, so by (F3) the term is $(-1)^{n-1}b(R_{n-1}-j)$.

Hence
$$b(L_n+j)=(-1)^{n-1}\,b(R_{n-1}-j)-b(j). \tag{$\star$}$$

*Step 4: cancellation.* If both terms on the right of $(\star)$ are nonzero, Step 2 (for $n-1$) says they are equal, so $b(m)=0$. Otherwise at most one term is nonzero, and by strong induction on $m$ it lies in $\{-1,0,1\}$. $\square$

## Scope and prior work

- **Prior work.** The Fibonacci version is due to M. Beresin, E. Levine and D. Lubell, *Fibonacci Quart.* 9 (1971), 467–476, 511. See also T. White, *Fibonacci Quart.* 24 (1986), 133–137. Ira Gessel told us that, as far as he knows, the Lucas result is new.
- **A second route (Gessel).** For any Fibonacci-type sequence with distinct positive starting values $a$ and $b$, other than multiples of the Lucas numbers, the nonzero coefficients of $\prod_k(1+tx^{G_k})$ do not depend on $a$ and $b$. When $a<b$ they even appear in the same order as for the Fibonacci numbers. The Lucas numbers from $L_1$ on are such a sequence, so the theorem also follows from the Fibonacci case.
- **Not proved here.** Every finite product $A_n$ also seems to have coefficients in $\{-1,0,1\}$. We checked this for $n\le25$ (degree up to $439{,}201$), but it is not needed above.
- **Numerical check.** $b(m)\in\{-1,0,1\}$ for all $m<L_{26}$, and the sign rule of Step 2 holds for $n\le24$.

*Worked out with a lot of help from an AI agent (Claude Opus 5.5 High). Not refereed.*
