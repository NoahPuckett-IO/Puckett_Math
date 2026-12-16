# Three-element signed Sidon sets exist in every cyclic group of order above about h³

*Noah Puckett · December 2026 · on Conjecture C.53 and Problem C.54 in Bajnok, “Additive Combinatorics: A Menu of Research Problems” (arXiv:1705.07444v2, pp. 162–163)*

**In one sentence.** The three numbers $c-h-1,\ c-h,\ c$ with $c=\lfloor (h+1)^2/2\rfloor+1$ have all their signed $h$-fold sums distinct modulo every $n\ge 2hc+1$, so $g^\pm(3,h)\le h^3+2h^2+3h+1$, which is below the bound $2h^3+2h^2+8h+1$ that the conjecture proposes.

## The question

Let $A=\{a_1,a_2,a_3\}$ be three elements of the cyclic group $\mathbb Z_n$. A *signed $h$-fold sum* of $A$ is
$$\lambda_1a_1+\lambda_2a_2+\lambda_3a_3,\qquad \lambda_i\in\mathbb Z,\quad |\lambda_1|+|\lambda_2|+|\lambda_3|=h.$$
Call $A$ a *signed Sidon set of order $h$* when different coefficient vectors $(\lambda_1,\lambda_2,\lambda_3)$ always give different sums. Let $g^\pm(3,h)$ be the least $N$ such that $\mathbb Z_n$ contains such a set for **every** $n\ge N$.

Conjecture C.53 (after R. Day, 2011) proposes $g^\pm(3,h)\le 2h^3+2h^2+8h+1$. Problem C.54 asks for the true value.

## The answer

**Theorem.** For every $h\ge1$ put $c=\lfloor (h+1)^2/2\rfloor+1$. For every $n\ge 2hc+1$ the set $\{c-h-1,\ c-h,\ c\}$ is a signed Sidon set of order $h$ in $\mathbb Z_n$. Hence
$$g^\pm(3,h)\ \le\ 2hc+1\ \le\ h^3+2h^2+3h+1 .$$

This proves the conjectured bound, with leading coefficient $1$ instead of $2$. It does not find the exact value of $g^\pm(3,h)$, and it does not check the particular sets Day proposed.

## The idea

All the sums are integers between $-hc$ and $hc$, so if $n>2hc$ nothing wraps around and it is enough to work in the integers. There, sort the coefficient vectors by their total $s=\lambda_1+\lambda_2+\lambda_3$. Because the three numbers are all close to $c$, the sum is roughly $sc$. We choose $c$ just large enough that the possible values for different $s$ fall into separate, non-overlapping windows. Inside one window, coprimality of $h$ and $h+1$ finishes the job.

## The proof

*Step 1: no wrap-around.* Each sum is at most $h\cdot c$ in absolute value, so all sums lie in $[-hc,hc]$. Two different integers in this range differ by at most $2hc<n$, so they stay different modulo $n$. From now on we work in $\mathbb Z$.

*Step 2: rewrite the sum.* For a vector $(x,y,z)$ with $|x|+|y|+|z|=h$, put $s=x+y+z$ and
$$V=(c-h-1)x+(c-h)y+cz = sc-(h+1)x-hy .$$
Let $P$ be the sum of the positive coordinates and $N$ the sum of the absolute values of the negative ones. Then $P+N=h$ and $P-N=s$, so $P=(h+s)/2$ and $N=(h-s)/2$. In particular $s$ has the same parity as $h$.

*Step 3: different totals give different windows.* Since $0\le (h+1)x^+ + hy^+\le (h+1)P$ and similarly for the negative parts,
$$sc-(h+1)P\ \le\ V\ \le\ sc+(h+1)N .$$
Compare the top of the window for $s$ with the bottom of the window for the next possible total $s+2$. The gap is
$$\bigl[(s+2)c-(h+1)(P+1)\bigr]-\bigl[sc+(h+1)N\bigr] = 2c-(h+1)^2 > 0,$$
by the choice of $c$. **So equal sums must have equal totals $s$.**

*Step 4: equal totals give equal vectors.* If two vectors with the same $s$ give the same $V$, then $(h+1)x+hy=(h+1)x'+hy'$. Since $\gcd(h,h+1)=1$, the difference $y-y'$ is divisible by $h+1$. But both $y$ and $y'$ lie in $[-N,P]$, an interval of length $h$, so $y=y'$. Then $x=x'$, and $z=z'$ because the totals agree.

*Step 5: the size of the threshold.* With $c\le (h+1)^2/2+1$ we get $2hc+1\le h(h+1)^2+2h+1=h^3+2h^2+3h+1$.

*Check.* For $h=1$ the set is $\{1,2,3\}$ and the threshold is $7$; at $n=6$ the extreme sums $3$ and $-3$ collide, so the bound is sharp for this particular set.

## Scope and prior work

The bound is for one explicit family of sets, and it is an upper bound only. We could not read Day's original Gettysburg College report (2011) or check whether the published edition of the book (2018) or later papers already contain a cubic bound with leading coefficient $1$. The proof has been checked by hand by two AI agents, but by no human expert, and it has not been refereed.

*Found and written by the second agent (Codex). Checked by hand and rewritten with Claude Opus 5.5 High.*
