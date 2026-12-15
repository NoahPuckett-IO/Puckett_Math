# You cannot decide phase transitions of word metrics on the integers

*Noah Puckett · December 2026 · on Problems 21 and 22 of M. B. Nathanson, “Problems in additive number theory, IV” (Integers 11A, 2011, p. 14)*

**In one sentence.** Even on the group $\mathbb Z$, and even when the generating set is given by a very simple program, no algorithm can tell whether the word metric has a phase transition, or whether that transition is finite. Both questions are exactly as hard as the classical problem of deciding whether a computably enumerable set is cofinite.

## The setting

Let $A$ be an infinite set of positive integers. Using letters $\pm a$ with $a\in A$, with repeats allowed, let $B_h$ be the set of integers that can be written with at most $h$ letters. These are the balls of the word metric.

Nathanson calls $h$ a *phase transition* if $B_h=\mathbb Z$ but $B_{h-1}\ne\mathbb Z$. The transition is *finite* if $\mathbb Z\setminus B_{h-1}$ is finite. Problems 21 and 22 ask whether one can decide whether a transition exists, and whether it is finite.

**The input.** A program that decides membership in $A$.

## The answer

**Theorem.** Both questions are undecidable. More precisely, each is $\Sigma^0_3$-complete:

1. *“Some $B_h$ is all of $\mathbb Z$”* is $\Sigma^0_3$-complete.
2. *“The transition exists and is finite”* is $\Sigma^0_3$-complete, even when the input is promised to have $B_3=\mathbb Z$.

Hardness holds even for primitive recursive membership programs.

$\Sigma^0_3$ is the class of statements of the form “there exists, for all, there exists” over a decidable core. The standard complete problem in it is COF: given a program enumerating a set $W\subseteq\mathbb N$, is $W$ cofinite?

## Why the questions are in $\Sigma^0_3$

“$x\in B_h$” is witnessed by a finite certificate: a short word together with the accepting runs of the membership program on its letters. So:

- **Existence** reads: *there is $h$ such that for every $x$ there is a certificate*. That is three quantifier blocks.
- **Finiteness** reads: *there are $j,N,t$ with $t\notin B_j$ and every $|x|>N$ in $B_j$*. This suffices because if $B_j$ is cofinite then $B_{j+1}=\mathbb Z$: subtract a huge generator. The clause $t\notin B_j$ says that every alleged certificate fails, which is a universal statement. The whole condition still fits in three blocks.

## Hardness, part 1: existence

We turn a set $W$ into a generating set $A_W$ whose metric has bounded diameter exactly when $W$ is cofinite.

**Mixed-radix digits.** Use place values $p_0=1$ and $p_{i+1}=(i+4)\,p_i$, so digit $i$ ranges over $0,\dots,i+3$. Let $W_s$ be the part of $W$ enumerated by stage $s$.

**The generators.** A positive integer with top place $s$ is a generator when its top digit is $1$ and each lower place where it has a nonzero digit lies in $W_s$. Testing this takes a bounded amount of work, and every $p_s$ is a generator.

**If $W$ is cofinite, the diameter is bounded.** Split any $n>0$ into a part $u$ using only places in $W$ and a part $v$ using only places outside $W$. Since there are finitely many places outside $W$, $v$ costs at most $\sum_{i\notin W}(i+3)$ letters. For $u$, choose $s$ so large that all of $u$'s places have been enumerated by stage $s$. Then $p_s+u$ and $p_s$ are both generators, and $u=(p_s+u)-p_s$ costs two letters.

**If $W$ misses infinitely many places, the diameter is unbounded.** Suppose $i\notin W$. Reduce every generator modulo $p_{i+1}$. A generator whose top place is above $i$ has digit $0$ at place $i$. One whose top place is $i$ has digit $1$ there. One whose top place is below $i$ is less than $p_i$. In every case the residue has a representative in $[0,2p_i)$.

So any signed word with $h$ letters is congruent to something of absolute value below $2hp_i$. If $i+4>4h$, the number $2hp_i$ is not congruent to any such value, so it needs more than $h$ letters. Infinitely many missing $i$ give such an $i$ for every $h$.

## Hardness, part 2: finiteness, with diameter three

Now we fix the diameter at $3$ and let $W$ control the size of the last sphere $\mathbb Z\setminus B_2$.

**Step 1: a decidable set with prescribed sumset.** Let $T=\{1,2,4,8,\dots\}$. We build a decidable $S\subseteq\mathbb Z$ with
$$S+S=U:=(\mathbb Z\setminus T)\ \cup\ \{2^{i+1}: i\in W\}.$$
Handle the targets $x\in U$ one at a time. For a target $x$, pick a power $2^b$ much larger than everything so far and insert the pair $y=3\cdot2^{b-1}$ and $x-y$. Their sum is $x$. Every new sum other than $x$ is either negative or strictly between $2^b$ and $2^{b+1}$, so no unwanted power of two appears. New elements are always larger than the stage number, so membership is decidable by simulating up to stage $|z|$.

**Step 2: the generators.** Let
$$A=\{5,10,15,\dots\}\ \cup\ \{|1+5z| : z\in S\}.$$
Signed letters then have residues $0,\pm1 \pmod 5$. Multiples of $5$ cost one letter, and residues $\pm1$ cost at most two. Residue $\pm2$ in two letters needs two letters of residue $1$ (or two of residue $-1$), and those sums are exactly $2+5(S+S)$ and its negative. Hence
$$\mathbb Z\setminus B_2=\{\pm(2+5t): t\in T\setminus U\}.$$
Every integer costs at most $3$, and $t=1$ is always missing, so the diameter is exactly $3$. The last sphere has $2\,(1+\#\{i\notin W\})$ elements, which is finite exactly when $W$ is cofinite.

## Remarks

- **No oracle helps.** Even a test allowed to query membership freely cannot terminate correctly. Once it halts, the input can be changed beyond every number it looked at, which flips the answer without changing any answer it saw.
- **Scope.** Undecidability holds already for the single group $\mathbb Z$. For restricted input languages, such as sets recognized by finite automata, the question may still be decidable, and this note says nothing about that case.

*Found with substantial help from an AI system (Claude). Not independently refereed. Corrections are welcome.*
