# Three residues distinguish all signed sums of a fixed length

*[R. Day's bound in B. Bajnok, Additive Combinatorics, Conjecture C.53 and Problem C.54, pp. 162–163](https://arxiv.org/pdf/1705.07444v2)*

**In one sentence.** We give a triple that works in every cyclic group above a threshold with leading term $h^3$, improving the proposed threshold with leading term $2h^3$.

## The question

Fix a positive integer $h$. For three residues $a,b,c$ modulo $n$, consider the sums
$$
ax+by+cz,\qquad x,y,z\in\mathbb Z,\quad |x|+|y|+|z|=h.
$$
Let $g^\pm(3,h)$ be the least threshold such that every order $n$ at or above it admits three distinct residues giving different sums for different coefficient triples. Does $g^\pm(3,h)\le 2h^3+2h^2+8h+1$?

**Answer.** Put $c=\lfloor(h+1)^2/2\rfloor+1$. Then
$$
g^\pm(3,h)\le 2hc+1\le h^3+2h^2+3h+1.
$$

## The idea

Choose three nearby positive integers. The sum of the coefficients determines a short interval containing the answer. These intervals are disjoint because the coefficient sum changes in steps of two. Inside one interval, two consecutive integer offsets distinguish the coefficients.

## Proof

*Choose the residues.* Use $a=c-h-1$ and $b=c-h$. Since $(h+1)^2/2\ge h+1$, we have $0<a<b<c$. Work first in the integers and write $V=ax+by+cz$.

*Separate the intervals.* Write $s=x+y+z$. The sum of the positive coordinates is $P=(h+s)/2$, and the sum of the absolute values of the negative coordinates is $N=(h-s)/2$. The identity $V=sc-(h+1)x-hy$ gives
$$
sc-(h+1)P\le V\le sc+(h+1)N.
$$
The possible values of $s$ run from $-h$ to $h$ in steps of two. At $s+2$ the positive sum is $P+1$. Its interval begins above the end of the preceding interval by
$$
2c-(h+1)(P+1+N)=2c-(h+1)^2>0.
$$
Therefore $V$ determines $s$.

*Recover the coordinates.* At fixed $s$, two equal values of $V$ force the difference of the two $y$ coordinates to be divisible by $h+1$, because $h$ and $h+1$ are coprime. Both coordinates lie in $[-N,P]$, of length $h$. They coincide. The formula for $V$ then determines $x$, and the sum determines $z$.

*Reduce modulo the group order.* All values lie in $[-hc,hc]$. If $n\ge2hc+1$, distinct integers there remain distinct modulo $n$. The claimed polynomial bound follows from $2c\le(h+1)^2+2$.

## Scope

At $h=1$ this gives $1,2,3$ starting at order seven. At order $2hc$ the two extreme values collide for this construction. Other triples might improve the threshold. This argument answers the inequality using a different triple from the one attributed to Day. It makes no claim about the least threshold or priority.

*Proof and exposition developed with OpenAI Codex. This draft has not been refereed.*
