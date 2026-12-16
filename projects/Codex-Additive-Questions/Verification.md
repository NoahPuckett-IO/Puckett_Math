# Verification of four additive combinatorics arguments

15 December 2026. This is a separate adversarial pass by the same Codex session on [the four drafts at 53a9193](https://github.com/NoahPuckett-IO/Puckett_Math/tree/53a919301b4d5958ad6061311fad0b0ca93efd91/projects/Codex-Additive-Questions). The statements are from [Bajnok, version 2](https://arxiv.org/pdf/1705.07444v2). I found no remaining mathematical objection in this pass. Each verdict below concerns the stated mathematical claim. This was a self-review. No independent referee participated. I cannot certify any of the four as a previously open closure.

## Three residues distinguish all signed sums of a fixed length

**C.53 and C.54, pp. 162–163. Internal proof check passed.** The requested bound is universal in the order. It suffices to supply a triple for every order from the new cutoff onward. Day's particular triple is a different claim.

Try to force a modular collision. The difference of the two integer values has absolute value at most $2hc<n$, so it must vanish as an integer. Write $(x,y,z)$ for the coefficient difference, orient it so its coordinate sum is $2k\ge0$, and note that both original coefficient sums have the parity of $h$. The positive mass of the difference is at most $h+k$ by the norm bound $2h$. A collision requires
$$
2kc=(h+1)x+hy\le(h+1)(h+k).
$$
For $k\ge1$, $h+k\le k(h+1)$ contradicts $2c>(h+1)^2$. At zero the primitive relation is $(h,-h-1,1)$ by coprimality, already too long by two. This test does not depend on the manuscript's interval separation. The residues are positive, distinct and below the modulus even for $h=1$. The polynomial upper bound saves $h^3+5h$ over the conjectured one.

## The largest set disjoint from its sums and its negatives

**G.55 and G.56, pp. 347–348. Internal proof check passed.** With $D=A-A$, the exclusions give three disjoint sets $A,-A,D$. Conversely these disjointness conditions rule out zero in $A$, zero in $A+A$, and any Schur triple, including repeated summands. The empty case is separate.

A check avoiding the rounding table starts from [Kneser's theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf) for $A,-A$ with stabilizer of $D$. Put $x=|A|/|H|$, $d=[G:H]$, and let $c$ count occupied cosets. Then $x\le c$ and $2x+2c\le d+1$. If $x>d/4$ these imply $d/4<c<d/4+1/2$. The only integer possibility is $d=4u+3$, $c=u+1$. Hence $x/d\le(1+1/d)/4$, and $d$ has a prime factor $p'\equiv3\bmod4$. The least such prime $p$ of the order satisfies $p\le p'\le d$. Equality above one quarter forces $d=p$ and $x=c$. This forces full cosets before taking any quotient.

In the prime quotient all inequalities are tight. For $u\ge1$ both sets in [Vosper's theorem, Theorem 4.1](https://arxiv.org/pdf/1501.06419#page=10) have size $u+1\ge2$ and their sum has size $2u+1\le p-2$. After scaling, the two opposite progressions must tile the complement of $[-u,u]$ without wrapping through zero. The prime three gives a nonzero singleton. The stated intervals attain both bounds, including the empty examples for orders one and two. G.54 already contains the cyclic lower bound.

## Long signed zero sums in even cyclic groups

**F.161, p. 317. Internal proof check passed.** Length one excludes only zero. For the remaining odd lengths, the odd-residue example obstructs size $k$ and a set with odd total obstructs size $h$. Reserving both parities works even when $h=2k-1$.

Test the upper bound by assuming a chosen even-total set fails. Flipping signs is equivalent to subtracting twice a subset sum, since each position can be flipped independently, including positions with the same reduction modulo $k$. See also [Lemma 3.4](https://arxiv.org/pdf/1308.3315#page=5). Thus the subset sums modulo $k$ must be proper. Modulo their stabilizer, every nonzero term creates at least one new sum because an intermediate translation symmetry persists under all later additions. At index $d$ the final size is at most $d-1$. At most $d-2$ terms are active. With $z$ special elements among $0,k$, this leaves at most
$$
d-2+2k/d-(2-z)=k-(d-2)(k/d-1)-(2-z)
$$
terms in total. For $h>k$ this is impossible. For $h=k$ delete the required parity, choosing a special element if both occur. Then $z\le1$. In both ranges both parities occur in the starting set of $h+1$ elements.

At $h=k-1$ the integer $k$ is even and at least four. With an odd member and at most one special element a failure requires $z=1,d=k$. Here is another check of the difficult branch with both special elements available and an odd count $o$ of odds between 3 and $k-1$. Omit one odd and both specials initially. The remaining $k-2$ terms have even sum. If adding zero fails, their subset sums already occupy at least $k-1$ residues modulo $k$ by the growth argument, since all terms are active. The two target subset sums for adding zero or adding $k$ differ by $k/2$ modulo $k$. They cannot both be missed. This verifies that branch without assuming equality structure.

For one odd, the even residues except $k$ sum to $k(k-2)$. For even $o<k$ there are at least $k-1-o$ nonspecial evens. For odd $3\le o<k$ and at most one special, at least $k-o$ nonspecial evens remain. These choices exclude failure. For all $k$ odds and one special, start the subset sums with 1 and 3 when $k\ge6$. They give four residues, and the $k-4$ other active terms then force coverage under the failure hypothesis. For $k=4$ the triples in the draft sum to eight. This exhausts the counts. Larger sets inherit a witness from a subset.

## Signed and ordinary minimum sumsets

**D.28 and D.29, p. 187. Internal proof check passed with finite exact arithmetic.** The finite reduction has a second verification below. It shares the divisor criterion with the draft. It does not assume the printed list of exceptions, the screening inequalities or the boundary selection rule.

[Theorems 2 and 5](https://arxiv.org/pdf/1412.1608#page=8) give the ordinary minimum and a sufficient signed construction. For $s\mid n$ remove $\gcd(s,E)$ from the exponent factor and distribute the rest over the other factors. For every prime the required remaining valuation is $\max(0,v(s)-v(E))\le v(n)-v(E)$. The final-factor condition is exactly $sx\le2\gcd(s,E)$ at $x=2m/n$. All jumps and cutoffs are right endpoints of grid cells since $s\mid n$. Thus length strictly above $1/2$ on $(0,1]$, together with $(1,2]$, proves strictly fewer than $n/4$ possible disagreements. No necessity of the signed construction is assumed.

### Direct certificate for the finite range

Run [audit_zones.py](audit_zones.py) with Python 3. For each of the two smallest distinct odd primes $p<q$ in the finite ranges of the paper, write $a=v_p(n)$. At trial depth $c$ test the whole tail $a\ge c$ first. If it fails, prove $a=c$ alone and continue to $c+1$. The script raises an exception on a failed individual case or if it cannot close the tail by $p^c\ge16q$ at the first such depth.

Use integer units $1/M$ for $M=p^{c+1}q^2$. In the zones of the manuscript, level $i$ has $T=p^i$ and $x\le2p/T$. The divisors $d=p^j$ and $p^jq$ for $0\le j\le i$ are available. An unavailable divisor either has a squared prime factor other than $p$ or is divisible by $pT$. In the latter case it cannot improve a pure-power odd interval there, since it is a multiple of that pure power. In the last zone of an individual case $pT$ is impossible. This proves precisely the trimming rule in the first loop. Skipping $d\ge S$ discards intervals with no positive length after trimming.

The second loop tests **every** $R=p^i$ through the trial depth and every $u=j/R$ for $1\le j<p$. Write $b=F_q(u)$. Since $qu$ is nonintegral, $b=(2\lfloor qu/2\rfloor+1)/q$. Only use points on that plateau with $x\ge b+1/q^2$. Throughout the chosen pieces $x\le p/R$, so any unavailable nonmultiple of $R$ is at least $q^2$ and has value at least $b$.

* For even $j$, take $b\le u$ and $u<x\le\min(u+1/R,b+1/q)$. For every multiple $s$ of $R$, $su$ is integral and $sx>su$, so $F_s(x)\ge u$.
* For odd $j$, take $x\le u$ and $x\ge(u+b)/2$, with the extra restrictions in the script only shortening the interval. If a multiple $s$ of $R$ has $F_s(x)<u$, then $su$ is odd and its numerator is at most $su-2$. Hence $s(u-x)\ge1$, giving $F_s(x)\ge x-1/s\ge2x-u\ge b$. The midpoint is rounded upward in integer units. Endpoints do not affect length.

Both loops therefore supply good points regardless of all further prime factors. Merging intervals counts overlaps once. There were 1,975 pairs, 1,255 individual exponents and 1,975 infinite tails. The smallest certified length was $20499831/40998409$ for $p=19,q=337,a\ge1$. Twice the numerator exceeds the denominator by 1,253. This verifies the entire finite range without using the original table to choose cases.

### Remaining ranges

For even order the only possible loss on the upper half comes from an odd unavailable $s\ge9$ with numerator $(s-1)/2$, restricting $x$ to at most $1/2+1/(2s)$. The lower gains for 4, 3 and the smallest odd prime in the three branches exceed the losses. For odd prime powers the disjoint basic intervals plus the initial piece have length $(1+p^{-a})/2$.

For $p\ge53$ and $q\le p^2/3$, the product-overlap calculation follows by pairing the two halves of $(0,2)$ by reflection and counting residue pairs modulo $p,q$. The left side of (1) exceeds $1/4$ and its right side is below $1/p+1/6$. For the remaining rows I checked the large-prime inverse argument and the final-level gains as detailed in [the prior review](REVIEW.md). In particular the tiny-ratio row implies $R>p^2$ and $q\ge2p^2+1$. The bounds for $L$ past the listed cutoffs decrease because the ratio of consecutive bounds is $(B+1)/(Bp)<1$.

For $b=B$, $R\le P$ since otherwise $q\ge2P+1$, and each displayed lower bound on $g$ exceeds its upper bound on $L$ plus $1/32$. For $b=a<B$ and $r<6/5$, the four upper bounds in (5) are at most $0.166,0.219,0.237,0.167$ respectively, using $q\ge600,330,937,5619$ respectively and rounding upward. Each is strictly below its row's gain. For $r\ge6/5$ division by $r$ reduces (4) to comparing $1/6$ with at most $0.085/(6/5)+3.5/330$. These comparisons allow arbitrary additional factors and all valuations.

## Prior work verdict

The [author's later survey](https://arxiv.org/pdf/2211.01893#page=7) treats equality of signed and ordinary minima in elementary abelian groups. Its Theorem 16 and Conjecture 17 do not by themselves handle arbitrary mixed orders. The [cyclic two-sumset problem](https://arxiv.org/pdf/1809.01767) concerns a pair of iterates. Its pairwise bound alone does not settle simultaneous exclusion of all three intersections. The [weighted Harborth paper](https://arxiv.org/pdf/1308.3315) supplies the sign identity, which is credited. These distinctions do not prove novelty.

I did not obtain the full Gettysburg reports [57], [60] and [203] in Bajnok's bibliography. The original book explicitly credits prior constructions and special cases. The remaining question for each manuscript is whether the claimed full result or a stronger equivalent theorem already exists. The [source log](REVIEW.md) records the searches. No claim of a new closure follows from this internal check.
