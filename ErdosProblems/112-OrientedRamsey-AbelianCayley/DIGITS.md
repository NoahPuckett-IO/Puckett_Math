# Arguments for some digit conjectures in the OEIS

*Noah Puckett · December 2026 · digit conjectures from linked OEIS entries*

**In one sentence.** Short independent arguments for several digit statements in the OEIS, with a script that checks them.

These are independent arguments for statements in the linked OEIS entries.
The labels describe mathematical coverage. Priority and Lean verification
are separate questions. Run **python digits.py** in this directory for the
finite parts. No external packages are needed.

## Batch 1. Two palindrome bounds

**[A084189](https://oeis.org/A084189) and [A084352](https://oeis.org/A084352).**
In both problems a decimal palindrome is a product of two primes.
In the first the primes are palindromes, in the second they have equal
lengths. In either case at least one prime contains a digit at most 3.
The first definition uses [A046376](https://oeis.org/A046376).

Suppose all digits of both primes are at least 4. Neither prime is 11.
Every even-length decimal palindrome is divisible by 11 because
the terms at mirrored positions cancel modulo 11. Thus in the first
problem both prime lengths are odd. In the second they are equal.
Either way their sum $r+s$ is even. But the product satisfies

$$16\cdot 10^{r+s-2}\le pq<10^{r+s}.$$

It has exactly $r+s$ digits, so 11 divides it. This contradicts primality
of the two factors and their exclusion of 11. The bound is sharp in both
problems since $3\cdot3=9$.

## Batch 2. Fixed points of the digit product of the divisor sum

**[A277216](https://oeis.org/A277216).** The positive solutions of
$n=P(\sigma(n))$, with $P$ the decimal digit product, are 1 and 210.

All prime divisors of a solution belong to $\{2,3,5,7\}$. The geometric
series for each prime gives

$$\frac{\sigma(n)}n < 2\cdot\frac32\cdot\frac54\cdot\frac76=\frac{35}8.$$

If $\sigma(n)$ has $L$ digits and leading digit $h$, then
$n\le h9^{L-1}$ while $\sigma(n)\ge h10^{L-1}$. Thus
$(10/9)^{L-1}<35/8$. Since $8\cdot10^{15}>35\cdot9^{15}$,
$L\le15$ and $n\le9^{15}$. This bound reduces the entire question
to 28,075 integers.

The function **fixed_points** starts with $(1,1)$ and for each allowed
prime extends the current list by all positive powers within the bound.
It retains the old entries for exponent zero. Unique factorization gives
complete coverage without duplicates. Each extension multiplies the
second coordinate by $(p^{e+1}-1)/(p-1)$. Filtering produces exactly
$(1,1)$ and $(210,576)$, and $5\cdot7\cdot6=210$.

## Batch 3. Reversal products

**[A401895](https://oeis.org/A401895), partial in decimal.** Write $R(n)$
for digit reversal in base $b$. Call a positive product a repdigit if
every digit equals the same $d$. A trailing zero in $n$ is impossible.
Thus both factors have length $m$ and the product length is $2m-1$ or $2m$.

### Odd product length, every base

Write the uncarried product coefficients from the units end as $c_i$.
They are symmetric since the factor digit strings are reversals.
We prove $c_i=d$ through the middle. If all lower coefficients equal $d$,
there is no incoming carry, so $c_i\equiv d\pmod b$. By symmetry the
same known coefficients occur at the high end. Subtract those high
terms from the repdigit and divide by $b^{2m-2-i}$. Nonnegativity gives

$$c_i\le d(1+b^{-1}+\cdots+b^{-(2m-2-i)})<db/(b-1)\le d+1.$$

This proves the induction. For $m>1$ the middle coefficient is the
sum of squares of all digits, at least twice the product of the two
end digits, hence at least $2c_0=2d$, a contradiction.
For $m=1$ the odd-length solutions are precisely $1\le n<\sqrt b$.

### Even product length, exact prefix certificate

Let $A,C$ be the first $i$ digits of the factors as integers, ordered
by swapping factors if necessary. Put $M=b^i$, $T=b^{m-i}$. Their
suffixes modulo $M$ are $R(C),R(A)$. From
$(b-1)nR(n)=d(M^2T^2-1)$ we get two necessary tests

$$ (b-1)AC<dM^2<(b-1)(A+1)(C+1),\qquad
(b-1)R(A)R(C)+d\equiv0\pmod M.$$

For the strict upper bound the factors are at most $(A+1)T-1$ and
$(C+1)T-1$. The gap from the product of the two upper endpoints,
multiplied by $b-1$, exceeds $d$. This also covers $i=m$.

The function **prefixes** starts with all ordered nonzero digit pairs,
where $d=AC\bmod b$, and tries every next pair of digits. Every solution
survives at each level up to its length. At each level we check for a
completed reversal pair and exact equality before extending. Consequently
an empty level excludes all longer solutions too.

| Base | First empty level | All positive solutions |
| --- | --- | --- |
| 2 | 1 | 1 |
| 4 | 7 | 1 |
| 16 | 32 | 1, 2, 3 |

In decimal the first level leaves only $(5,9,5)$ and $(7,8,6)$
in the order $(A,C,d)$. The digit 5 branch dies by level 14.
The other branch forces prefixes 777000 and 858000 up to swapping
for $m\ge6$. A surviving prefix need not yield a solution.

For digit 6 the checker also joins prefixes to their reversed counterparts.
At level $i$ the only possible first factor of length $2i$ is
$AM+R(C)$. For length $2i-1$ the last prefix digits must agree, and
the factor is $A(M/b)+\lfloor R(C)/b\rfloor$. Swap $A,C$ for the other
factor. These tests cover all lengths through twice the search depth.

There is a further restriction. Modulo 11 reversal preserves divisibility,
so both factors are divisible by 11 since the product is an even-length
palindrome. Modulo 121, $100^m=(1+99)^m\equiv1+99m$.
Thus $121\mid6(100^m-1)$ forces $11\mid m$.
Modulo 3 the factors agree, so both are divisible by 3.
Since the digit sum of the product is $12m$, divisibility by 9
forces $3\mid m$. Together these imply $33\mid m$.

At depth 150 there are 942 decimal prefix pairs and no completed
solutions of length 2 through 300. The next possible multiple of 33,
namely 330, also fails. Indeed, write $m=3u$. Modulo 27 the product
is $6\sum_{j=0}^{2m-1}10^j\equiv12m=36u$ since $10^j\equiv1+9j$
modulo 27. Both factors are multiples of 3 and agree modulo 9.
After division by 9 the product must therefore be a square modulo 3.
This requires $u\equiv0,1\pmod3$, excluding $u=110$.
Any decimal counterexample thus has at least **363 digits**.
The unbounded decimal sixes case remains unresolved here.

### Prior work

The catalogue can lag the proof records. In particular, [the activity
record for A277216](https://lefttosolve.com/a/liuriloami) reports a
merged contribution (#13256), and [A084352](https://lefttosolve.com/p/oeis-a084352)
has an existing project record. No originality claim is made here.
