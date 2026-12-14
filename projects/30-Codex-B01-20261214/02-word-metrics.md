# Deciding phase transitions on the integers

[Nathanson, Integers 11A (2011), Problems 21 and 22, p. 14](https://www.theoryofnumbers.com/melnathanson/pdfs/nath2011-139.pdf#page=14) asks whether one can detect a phase transition and distinguish finite from infinite transitions. We treat these as one research item.

**Model.** Fix the group $\mathbb Z$. Input is a program deciding membership in an infinite generating set of positive integers. Words allow both signs and repetitions. Write $B_h$ for the integers representable by at most $h$ letters. A transition exists exactly when some $B_h=\mathbb Z$, since every prefix of a shortest word is shortest. At the least such $h$ its type is the cardinality of $\mathbb Z\setminus B_{h-1}$.

**Theorem.** Neither decision is computable. Indeed existence is $\Sigma^0_3$-complete, as is having a finite transition, the latter even under a diameter-three promise. Hardness holds for primitive recursive membership. These are promise classifications, with algorithms required to work on valid inputs.

**Upper bounds.** Membership in $B_h$ is existential with a finite certificate including accepting computations. Existence has form $\exists h\,\forall x\,\exists w$ with $w$ such a certificate. Finiteness has form
$$\exists j,N,t\quad t\notin B_j,\qquad \forall |x|>N\quad x\in B_j.$$
Indeed a proper cofinite ball has next ball equal to the group by subtracting a sufficiently large generator. The negative membership condition is universal over alleged certificates. The conjunction fits the same three quantifier blocks.

**Source of hardness.** Use the classical cofinite index problem COF for computably enumerable sets. Here is a proof for completeness. Given a predicate $\exists i\ \forall x\ \exists y\ R(e,i,x,y)$ with computable $R$, monitor at stage $s$ the longest initial segment of length at most $s$ whose witnesses for each $i\le s$ have appeared in bounded simulation. For each $j$ start a marker at stage $j$. When progress occurs for any $i\le j$, enumerate the old marker for $j$ and replace it with a fresh one. Allocate all markers consecutively from zero, one distinct number per allocation. Every number is eventually allocated. A marker index $j$ leaves a permanent omission exactly if no $i\le j$ progresses infinitely often. Thus the enumerated set is cofinite exactly for true inputs. Membership in COF itself has the obvious three blocks, using a cutoff, a number and a stage.

### Existence via mixed radices

Let $W$ be the enumerated set with finite stage approximations $W_s$. Use place values $p_0=1$, $p_{i+1}=(i+4)p_i$. Accept a positive integer with highest occupied place $s$ precisely when its leading digit is 1 and every lower occupied index belongs to $W_s$. This test is bounded. In particular all $p_s$ are generators.

If $W$ is cofinite, split any positive integer into the part $u$ supported on $W$ and the part supported on its complement. The latter costs at most $\sum_{i\notin W}(i+3)$ letters. Take $s$ above the support of $u$ and late enough to have seen it all. Both $p_s+u$ and $p_s$ are generators, so the cost of $u$ is at most two. This proves bounded diameter even though there need be no uniform stage at which all of $W$ is known.

If $i\notin W$, every generator modulo $p_{i+1}$ has a representative in $[0,2p_i)$. A generator starting higher has zero digit at $i$, one starting there has leading digit 1, and lower generators are smaller than $p_i$. A signed word of length at most $h$ thus has a representative of absolute value below $2hp_i$ for $h>0$. Choose a missing $i$ with $i+4>4h$. The integer $2hp_i$ has no such representative. Infinitely many missing indices therefore imply unbounded diameter. This modular argument handles all carries and cancellations.

### Type with diameter fixed at three

Let $T=\{2^i:i\ge0\}$. We construct a decidable $S\subseteq\mathbb Z$ with
$$S+S=(\mathbb Z\setminus T)\cup\{2^{i+1}:i\in W\}=:U.$$
Enumerate $U$ one target at a time, allowing idle stages. At stage $s$ with target $x$, let $H$ exceed $s,|x|$ and every previous absolute value. Choose $2^b>8H$, put $y=3\cdot2^{b-1}$, and insert $y,x-y$. The intended sum is $x$. All sums of an old element with $y$ lie strictly between $2^b$ and $2^{b+1}$. Those with $x-y$ are negative. The doubles are a positive nonpower of two and a negative number. Hence no other sum hits $T$. Both new magnitudes exceed $s$, so on input $z$ simulation through stage $|z|$ decides membership. For primitive recursive bounds one may schedule target $x$ by a primitive recursive pairing of its signed code and a witness stage, choosing the least admissible $b$ at each insertion.

Take positive generators
$$A=5\mathbb N_{>0}\ \cup\ \{|1+5z|:z\in S\}.$$
Membership is decidable by testing both signs. The signed letters have residues $0,1,-1$. All multiples of 5 cost at most one and all integers of residue $\pm1$ cost at most two by adjusting a fixed letter by a multiple of 5. To reach residue 2 in at most two letters requires two residue-1 letters, exactly the numbers $1+5z$ before taking absolute values. Thus
$$\mathbb Z\setminus B_2=\{\pm(2+5t):t\in T\setminus U\}.$$
All these integers cost at most three by adjusting a fixed pair by a multiple of 5. The value $t=1$ is permanently omitted, so the diameter is exactly three. The last sphere has size $2(1+|\mathbb N_0\setminus W|)$ with the infinite convention. This proves the second reduction.

**Oracle check.** Even unrestricted membership queries do not give a terminating uniform test. Run a proposed existence test on the place values alone. Beyond all queried magnitudes one can add a complete tail, giving diameter at most two without changing any answer. For the type test start with $W$ empty in the second construction, then begin enumerating all indices only after every queried magnitude and the associated membership simulations. This preserves the transcript and changes the final sphere from infinite to finite.

**Scope.** The reduction rules out a general algorithm already on one fixed group. It imposes no conclusion on special input languages such as finite automata. The standard COF theorem is also discussed in [Computability Theory and Applications](https://citeseerx.ist.psu.edu/document?doi=d5d76f04613e58e535236b30a3d2b1b834569121&repid=rep1&type=pdf#page=127). The source paper defines the transition on p. 5 and states the two questions separately in the journal version.
