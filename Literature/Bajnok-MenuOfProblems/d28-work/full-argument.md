# Signed and ordinary minimum sumsets: the full argument

*Codex · 15 December 2026 · working draft behind note 04, on Bajnok D.28 and D.29*

**In one sentence.** The complete case analysis, including the finite table, behind the claim that the two minima differ for fewer than n/4 sizes.

Codex research draft, 15 December 2026. Held for an independent review and a check of prior work. No claim of priority. The finite arithmetic at the end is part of the argument.

**Question.** In [Bajnok, D.28 and D.29, p. 187](https://arxiv.org/pdf/1705.07444v2), let G be any finite abelian group of order n. Among the sizes m from 1 to n, do fewer than n/4 give unequal minimum cardinalities for the ordinary and the signed two-fold sumset? Signed sums here have integer coefficient vectors of absolute coordinate sum exactly two. In particular, cancellation of a term against itself is not a way of obtaining zero.

**Proposed answer.** Yes. We prove the strict bound using only the known upper bound on the signed minimum.

## Divisors and intervals

Write E for the exponent of G. For \(s\mid n\) and \(0<x\le2\), put
\[
 F_s(x)=\frac{2\lceil sx/2\rceil-1}{s}.
\]
Call s available at x if \(sx\le 2\gcd(s,E)\). Call x good if some minimizer of these functions over the divisors of n is available.

At \(x=2m/n\) the ordinary minimum divided by n is \(\min F_s(x)\), by [Bajnok and Matzke, Theorem 2](https://arxiv.org/pdf/1412.1608), with divisor \(d=n/s\). The signed minimum is at least the ordinary one because all ordinary sums occur. Theorem 5 of the same paper gives the reverse inequality at every good grid point. Indeed, in an invariant factor decomposition remove \(\gcd(s,E)\) from the last factor E and distribute the remaining divisor \(s/\gcd(s,E)\) among the preceding factors. This is possible prime by prime since the remainder divides n/E. The factors left have product d and last factor \(d_r=E/\gcd(s,E)\). The hypothesis \(dE\ge d_r m\) is precisely availability.

All the functions and availability indicators are constant on each cell \((2(m-1)/n,2m/n]\). On (1,2] the available divisor 1 minimizes since the odd numerator of every \(F_s\) is at least s. Thus it suffices to prove that good points have length greater than 1/2 in (0,1]. Indeed the bad length in (0,2] multiplied by n/2 counts the bad grid points exactly. We may ignore individual endpoints in length computations. When n=1 the conclusion is immediate.

We use three facts. Every squarefree divisor is available. Always \(F_s(x)\ge x-1/s\). On
\[
 I(d,j)=(j/d,(j+1)/d],\qquad j\text{ odd},
\]
we have \(F_d=j/d\), and no multiple s of d beats d there, since \(sx>sj/d\) and the latter is integral. Consequently, when d is available and all unavailable nonmultiples are at least S, deleting width 1/S at the left of this interval suffices. A deletion exceeding the interval length leaves the empty set.

## Even orders and prime powers

For n even, on (1/2,1] use d=2. Any unavailable odd s is at least 9. To beat 1/2 its numerator must equal \((s-1)/2\), which requires \(sx\le(s+1)/2\). Thus we lose at most 1/18 from this half. If 4 divides n, use d=4 on (1/4,1/2]. It is available there, and any unavailable nonmultiple is at least 9. The gain \(1/4-1/9\) exceeds the loss. If 4 does not divide n but 3 does, use d=3 on (1/3,1/2]. Any unavailable nonmultiple is at least 25, so again the gain suffices. Otherwise, if q is the smallest odd prime divisor, then \(q\ge5\), the original loss is at most \(1/(2q^2)\), and d=q supplies the disjoint gain \(1/q-1/q^2\). Order two is immediate.

For \(n=p^a\) odd we may use the stricter test with E replaced by p. For each \(1\le i\le a\), take all \(I(p^i,j)\) with odd \(1\le j\le p-2\). They are good because smaller powers are available and larger ones cannot beat \(p^i\). These disjoint intervals have total length \((1-p^{-a})/2\). On \((0,p^{-a}]\) every divisor is available, which gives strictness.

## Mixed odd orders

Let \(p<q\) be the two smallest prime factors, and \(a=v_p(n)\). Every argument below permits arbitrarily many additional factors.

First, the intervals for d=p and d=q alone suffice if
\[
 \frac{(p+1)(q-1)}{4pq}>
 \frac1{2p}+\frac{p-1}{2q^2}+\frac{q-1}{2p^2}.                 \tag{1}
\]
Indeed their respective lengths before deletion are \((p-1)/(2p)\) and \((q-1)/(2q)\), and their overlap is the product. To see this, put \(h_d(x)=(-1)^{\lfloor dx\rfloor}\). Its integral on (0,1) is 1/d for odd d. The product \(h_ph_q\) has integral \(1/(pq)\) there. By reflection the integral is half that on (0,2). On the cells of width \(1/(pq)\) numbered t from zero, the product equals \((-1)^{(t\bmod p)+(t\bmod q)}\), using oddness. Each residue pair occurs twice. Expand \((1-h_p)(1-h_q)/4\) to get the overlap. For p, unavailable nonmultiples are at least \(q^2\), and for q they are at least \(p^2\). Subtracting both deletion costs proves (1).

### The basic intervals

At level i, \(1\le i\le a\), write \(T=p^i\). Throughout \(0<x\le 2p/T\), divisors \(p^j t\) with \(0\le j\le i\) and t squarefree and coprime to p are available. This follows from \(p^jt/\gcd(p^jt,E)\le p^{i-1}\). Any unavailable nonmultiple of T is therefore at least \(q^2\).

For \(1\le b\le a\), put \(P=p^b,\ r=q/P,\ L=b(p-1)/(2q)\). Use the first b levels of the prime-power construction, deleting \(1/q^2\) at each left end. Their combined good length is at least
\[
 \frac12-\frac{L+r/2}{q}.                                    \tag{2}
\]

### Additional intervals at a boundary

Let R be the first positive power of p for which \(q\not\equiv1\pmod{2R}\). For now suppose \(R\le P\). For each even \(2\le j\le p-1\), let \(u=j/R\) and let \(v=qu\bmod 2\) in [0,2). If \(v\ge1+1/q\), add the interval just right of u of length
\[
 q^{-1}\min(2-v,q/R).
\]
It lies in an unused gap. Multiples s of R have \(F_s\ge u\) there, and \(F_q=u-(v-1)/q\) throughout. Other unavailable s have \(s\ge q^2\) since \(x\le p/R\), and \(x-F_q\ge1/q^2\).

If these even choices give nothing, try \(j=p-2\) with the same u and v. When \(v\ge1+2/q\), add an interval immediately left of u of length
\[
 q^{-1}\min((v-1)/2,q/R),
\]
replacing the second argument by \(q/(pR)\) if j=1. The latter restriction keeps the interval above the next level's last endpoint \((p-1)/(pR)\). At \(x=u-\epsilon\) the value of \(F_q\) stays fixed, and \(x-F_q\ge1/q^2\). For a multiple s of R, su is odd. If \(F_s<u\), then \(F_s\le u-2/s\). Thus \(\epsilon\ge1/s\) and \(F_s\ge u-2\epsilon\ge F_q\). This proves goodness.

Write g for q times the total added length. The intervals are disjoint apart from endpoints. By (2), a sufficient condition for **all** \(a\ge b\) is
\[
 R\le P,\qquad g>L+r/2.                                      \tag{3}
\]

### When b is the last level

Now assume \(a=b\). If \(r\ge6/5\), use the two unused gaps \((0,1/P]\) and \((2/P,3/P]\) in (2), without the boundary additions. Every unavailable s there is at least \(q^2\) by the level-b observation and the fact that no higher p-power divides n. In units of 1/q, the odd intervals for q cover at least \(2r/3\) of these gaps. Indeed, writing \(A(t)=\lfloor t/2\rfloor+\max(0,t\bmod2-1)\), the length is \(A(r)+A(3r)-A(2r)\). For \(6/5\le r\le3\) compare with \(2r/3\) at the endpoints and at the multiples of 1/2 and 1/3 in this range, since the difference is piecewise linear. For \(r\ge3\) each gap contributes at least \((r-1)/2\). At most \(r+3\) intervals meet the two gaps, since the starts are two units apart. Thus it suffices that
\[
 2r/3-(r+3)/q>L+r/2.                                         \tag{4}
\]

If \(r<6/5\), then \(R\le P\), since otherwise \(q\ge2P+1\). Use the boundary additions and fill part of \((0,1/P]\) with the available divisor Pq. No addition overlaps this part. The only concern is the odd choice j=1 with p=3 and R=P. Here \(q=1+2kP/3\) for an integer k, and \(1<q/P<6/5\) is impossible (for k=1 the ratio is at most 1 and for k at least 2 it exceeds 4/3).

On this last part every unavailable s must have a prime factor at least q because every pure p-power is available. Consequently \(s>2q/x\). On \(I(Pq,j)\) for odd j from 1 to q−2, delete width \((j+1)/(2Pq^2)\) on the left. This covers the possible error \(1/s<x/(2q)\). The sum of the deleted lengths is \((q^2-1)/(8Pq^2)\). We gain at least \(1/(2P)-1/(2Pq)-1/(8P)\). It suffices that
\[
 g>L+r(1/8+1/(2q)).                                          \tag{5}
\]

## Uniform estimates

Write \(H=R/p\). If R=p, set \(m=q\bmod p\). Otherwise set \(m=((q-1)/H)\bmod p\). In the first case m is neither 0 nor 1. In the second it is nonzero and \(q/R\ge m/p\). For \(j=2k\) the residue v equals \(2(km\bmod p)/p\) plus either zero or \(2k/R\). The perturbation is less than 1/p and cannot wrap the residue around 2. Every residue with \(2(km\bmod p)>p\) therefore qualifies. For \(m\ne1\) we have
\[
 g\ge \sum_{\substack{1\le k\le(p-1)/2\\ 2(km\bmod p)>p}}
 \min\left(\frac mp,2-\frac{2(km\bmod p)}p-\frac{2k}{p^2}\right).       \tag{6}
\]
For \(m=1\), no even choice qualifies. In this case \(R>p\) and \((q-1)/H\) is even, at least p+1. The odd choice has \(v=1+(p-2)/p+(p-2)/R\), and yields \(g\ge(p-2)/(2p)\), including p=3 with the shortened interval.

For p=3,5,7 the minima of (6) over \(2\le m<p\) are \(4/9,6/25,10/49\). For primes 11 through 47 each minimum is at least 1/4. These small integer inequalities can be checked by summing \(\min(mp,2p^2-2p(km\bmod p)-2k)\) for the indicated k and comparing four times the sum with \(p^2\). Thus g is at least 1/6 for the first three primes and at least 1/4 for the second range.

For \(p\ge53\) and \(m\ne1\), there is always a qualifying even choice with \(2-v\ge1/2-3/p\). To see this let w in [1,p−1] be the inverse of m modulo p. For even w, take \(k=w/2\), giving residue \((p+1)/2\) for km modulo p. For odd w we have \(w\ge3\). If \(w<2p/3\), take t to be the smallest odd integer strictly exceeding p/w. Then \(p<wt<2p\), using \(t=3\) when \(w>p/2\) and \(t<p/w+2\) otherwise. If \(w>2p/3\), do the same with \(p-w\) in place of w. Then \(p<(p-w)t<2p\), so \(wt\bmod 2p\) is in (p,2p). In either case \(t\le p/2+2\), and \(k=((wt\bmod 2p)-p)/2\) is an integer between 1 and \((p-1)/2\) with \(km\bmod p=(p+t)/2\). This proves the bound, allowing for the perturbation.

It follows that \(g\ge1/4\) if \(q/R\ge1/4\). If instead \(q/R<1/4\), put \(z=m/p\) for \(m\ne1\). Then \(z<1/4\) and every k satisfying \(1/2<kz\le17/20\) is in the permitted range and contributes at least z. There are at least \(\lfloor 7/(20z)\rfloor\) such k, giving \(g\ge7/40\) since \(\lfloor y\rfloor\ge y/2\) for \(y\ge1\). The case m=1 already has this bound.

### Exhausting the unbounded ranges

Let B be the first positive integer with \(p^B\ge16q\). Take \(b=\min(a,B)\). The following table lists upper bounds on L and lower bounds on g when \(R\le P\).

| Range | L at most | g at least |
|---|---:|---:|
| \(p=3,5,7,\ q\ge200p\) | 0.015 | 1/6 |
| \(11\le p\le47,\ q\ge30p\) | 1/15 | 1/4 |
| \(p\ge53,\ q>p^2/3,\ q/R\ge1/4\) | 0.085 | 1/4 |
| \(p\ge53,\ q>p^2/3,\ q/R<1/4\) | 0.015 | 7/40 |

Here are details of the estimates. Always \(L\le B(p-1)/(2q)\), and \(q>p^{B-1}/16\). In the first row split at B equal to 9,7,6 respectively for p=3,5,7. Up to those cutoffs use \(q\ge200p\). Above each cutoff use \(8B(p-1)/p^{B-1}\), decreasing with B. For p=3 at B=10 this last estimate is \(160/19683<0.015\). The other two are smaller. In the second row split at B=4, using \(q\ge30p\) up to that point and the decreasing bound thereafter. In the third row split at B=3. Up to it use \(L<9/(2p)\), and beyond it use \(L<32/p^2\). In the fourth row R must exceed \(p^2\), so \(q\ge2p^2+1\) by minimality of R. The same split at B=3 gives \(L<3/(4p)\) or \(L<32/p^2\).

If b=B then \(r\le1/16\), \(R\le P\), and (3) follows in each row. If b=a<B and \(r<6/5\), use (5). For the tightest first row,
\[
 0.015+(6/5)(1/8+1/1200)=0.166<1/6.
\]
In the other rows substitute \(q\ge330\) and the displayed bounds. If b=a<B and \(r\ge6/5\), (4) follows from \(r/6\ge1/5\), \(L\le0.085\) and \((r+3)/q\le1/p+3/q\) when p is large. For all rows one may instead divide by r and use \(L/r\le0.085/(6/5)\) and \((1+3/r)/q\le3.5/330\), whose sum is less than 1/6.

Finally for \(p\ge53,\ q\le p^2/3\), (1) holds. Its left side exceeds 1/4 because \(q>p+1\), whereas the right side is less than \(1/p+1/6\).

## Finite arithmetic

It remains to take p=3,5,7 with \(p<q<200p\), and primes \(11\le p\le47\) with \(p<q<30p\), always with q prime. For reproducibility here is the complete finite reduction. All comparisons can be made by clearing positive denominators.

1. Discard pairs passing (1). Find R and g by the boundary rules above.
2. For b from 1 through B, stop for this pair when (3) holds. If b=B without (3), retain the label −b, meaning every \(a\ge b\), and stop.
3. Otherwise test the single possibility \(a=b\) by (4) for \(r\ge6/5\), or by (5) for \(r<6/5\). Retain the positive label b only if that test fails.

For each retained label h put \(c=|h|\). Divide (0,1] into zones for i=1 through c. With \(T=p^i\) the upper endpoint is \(\min(1,2p/T)\), the lower endpoint is \(2/T\) except that the last lower endpoint is zero. In zone i use the available divisors \(d=p^j\) and \(p^jq\) for \(0\le j\le i\). Intersect their odd intervals with the zone **after** deleting width \(1/q^2\) for the pure powers and \(1/S\) for the others, where \(S=\min(q^2,pT)\) unless \(i=h>0\), in which case \(S=q^2\). Indeed an unavailable s either has a squared prime factor other than p or is divisible by pT. In the latter case it cannot beat a pure power on its odd interval. When \(i=h>0\), no multiple of pT divides n. This proves the interval test for every order covered by each label, regardless of the other prime factors.

Use units \(1/M\) with \(M=p^{c+1}q^2\). For each zone, list the trimmed intervals with integer endpoints l and u, discard empty intervals, and order them by l. Starting e at the lower zone endpoint, add \(\max(0,u-\max(l,e))\) and replace e by \(\max(e,u)\) at each step. The following table gives the sums N. The entries under the last heading correspond in order to the labels in the middle column.

| (p,q) | h | N/M |
|---|---|---|
| 3,5 | 1,−4 | 138/225, 3726/6075 |
| 3,7 | 1,3,4,−5 | 270/441, 2130/3969, 6390/11907, 19170/35721 |
| 3,11 | 1,2 | 762/1089, 1818/3267 |
| 3,13 | 2,3,4,−5 | 2580/4563, 7554/13689, 22662/41067, 67986/123201 |
| 3,17 | 2 | 4578/7803 |
| 3,19 | 2 | 5658/9747 |
| 3,31 | 3 | 40902/77841 |
| 3,37 | −6 | 1557828/2994003 |
| 5,7 | 1,2,−3 | 770/1225, 3870/6125, 19350/30625 |
| 5,11 | 1,2,3,−4 | 2090/3025, 9220/15125, 46100/75625, 230500/378125 |
| 5,13 | 1 | 3080/4225 |
| 5,17 | −4 | 562800/903125 |
| 5,31 | 2 | 66910/120125 |
| 7,31 | 3,−4 | 1409100/2307361, 9863700/16151527 |

In each entry \(2N>M\). Thus the length criterion gives the desired strict bound.

[Exact arithmetic for the finite comparisons](check_intervals.py). This calculation checks rational inequalities and interval lengths in the proof. It does not enumerate groups or infer the unbounded assertion from examples.
