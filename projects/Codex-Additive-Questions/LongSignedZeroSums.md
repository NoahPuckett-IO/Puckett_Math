# Long signed zero sums in even cyclic groups

*[B. Bajnok, Additive Combinatorics, Problem F.161, p. 317](https://arxiv.org/pdf/1705.07444v2)*

**In one sentence.** For an odd length $h\ge3$ no smaller than half the group order minus one, the largest set avoiding a signed zero of that length has size exactly the larger of $h$ and half the order.

## The question

In the group of residues modulo $2k$, a signed zero of length $h$ consists of $h$ distinct residues with signs chosen independently so that their signed total is zero. For positive odd $h$ with $k-1\le h\le 2k-1$, what is the largest size of a set avoiding such a zero?

**Answer.** The maximum is $2k-1$ for $h=1$ and $\max(k,h)$ otherwise.

## The idea

Flipping signs subtracts twice a subset sum. Once these subset sums cover all residues modulo $k$, parity is the only obstruction. When coverage fails, we count how many selected elements can be nonzero in a smaller quotient. At the shortest length the count is tight enough to leave just one exceptional pattern.

## Proof

*Build the examples.* For length one exclude zero. Henceforth $h\ge3$. All $k$ odd residues work, since changing signs leaves parity unchanged. An $h$-set with odd total works too. Reserve one odd and one even residue, pick $h-1$ others, then add the reserved residue that gives odd total. This is possible even at $h=2k-1$.

*Reduce to subset sums.* For a chosen set $X$, write $S$ for its sum modulo $2k$. Let $U$ be the subset sums modulo $k$, including the empty sum. Keep both choices when different elements have the same reduction. The possible signed totals are exactly $S-2U$, by flipping signs on a subset, as in [Marchan, Ordaz, Ramos and Schmid, Lemma 3.4](https://arxiv.org/pdf/1308.3315). If $S$ is even and $U$ is the whole group modulo $k$, we are done.

*Bound a failure of coverage.* Suppose $U$ is proper. Its stabilizer $H=\{t:U+t=U\}$ has index $d\ge2$ dividing $k$. In the quotient of order $d$, the image of $U$ has trivial stabilizer because $U$ is a union of whole $H$-cosets.

At most $d-2$ elements of $X$ are nonzero modulo $d$. To see why, start with zero and form subset sums one element at a time. A nonzero residue must increase the size by at least one. Otherwise translation by it preserves the current set and therefore also the final set. The final set has at most $d-1$ elements.

Write $z=|X\cap\{0,k\}|$. Among the $2k/d$ multiples of $d$ at least $2-z$ are missing. Thus
$$
|X|\le k-(d-2)(k/d-1)-(2-z). \tag{1}
$$
If $d=2$, every element of $X$ is even.

*Check the equality case.* If $d=k$ and exactly $k-2$ elements are nonzero modulo $k$, they all agree up to sign there. Put any two such elements $x,y$ first. Unless $x=\pm y$ modulo $k$, the four residues $0,x,y,x+y$ are distinct. The remaining $k-4$ nonzero elements would give at least $k$ subset sums. For fewer than two nonzero elements the conclusion holds automatically.

*Choose the set when $h\ge k$.* Every set of size $h+1$ contains both parities. Omit one element with the parity of its total, leaving even total. For $h>k$, (1) makes failure impossible. When $h=k$, the integer $k$ is odd. If both $0,k$ occur, omit the one of the required parity. Otherwise any omission of that parity works. Then $z\le1$, and (1) again excludes failure.

*Choose the set when $h=k-1$.* Now $k$ is even and at least four. Start with $k+1$ elements, of which $o$ are odd. We have $1\le o\le k$. For a choice of $k-1$ elements with even total, at least one odd member and $z\le1$, a failure of coverage forces $z=1$ and $d=k$ by (1), since an odd member excludes $d=2$. In particular $z=0$ suffices. We make the choices explicitly.

1. If $o=1$, all even residues occur. Take all of them except $k$. Their ordinary total $k(k-2)$ is divisible by $2k$.
2. If $o<k$ is even, take all the odd residues present and $k-1-o$ even residues outside $\{0,k\}$. This many remain even if both special residues occur.
3. If $3\le o<k$ is odd, take $o-1$ of the odd residues. If at most one special residue occurs, take $k-o$ other even residues. Otherwise take every even residue except $0,k$, then try adding zero. If coverage fails, the other $k-2$ terms agree up to sign modulo $k$. Choose signs to give half the common residue and half its negative. Their total modulo $2k$ is zero or $k$. Adding zero in the first case and $k$ in the second completes the sum.
4. If $o=k$, take the unique even element and $k-2$ odd elements. If the even element is outside $\{0,k\}$, this already suffices. Otherwise, for $k\ge6$ include 1 and 3 among the odd elements. They do not agree up to sign modulo $k$. For $k=4$ use $1,7$ with zero or $1,3$ with four.

This exhausts the possibilities. Any larger set contains a set of the size used in the relevant argument.

## Scope

This treats the full prescribed odd range in Problem F.161. The sign identity is known. The argument here uses its failure of coverage to control the choices at the two shortest possible lengths. No priority is claimed.

*Proof and exposition developed with OpenAI Codex. This draft has not been refereed.*
