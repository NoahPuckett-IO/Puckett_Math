# Missing residues of integers supported on the primes of n

*Noah Puckett · December 2026 · a conjecture of Michael De Vlieger in OEIS A381803*

**In one sentence.** Some nonunit residue is always missing when n is neither squarefree nor a prime power.

[Michael De Vlieger's conjecture](https://oeis.org/A381803/internal) asks whether $a(n)>0$ whenever $n$ is neither squarefree nor a prime power. Here $a(n)$ counts the nonunits modulo $n$ missing from [A381801](https://oeis.org/A381801), the residues of positive integers whose prime factors all divide $n$.

**Theorem.** For every $n>1$,
$$a(n)\ge \sum_{p^2\mid n,\ p\text{ prime}}\bigl(\varphi(n/p)-1\bigr).$$

**Proof.** Fix a prime $p$ with $p^2\mid n$. Exactly $\varphi(n/p)$ residues have gcd $p$ with $n$. They are the multiples $pu$ as $u$ runs through the units modulo $n/p$.

Suppose an allowed integer $k$ represents one of these residues. Every prime divisor of $k$ divides $n$, so it divides $\gcd(k,n)=p$. Thus $k$ is a positive power of $p$. Since $p^2\mid n$, every power from $p^2$ onward has gcd at least $p^2$ with $n$. Only $k=p$ remains.

This leaves exactly $\varphi(n/p)-1$ missing residues in that class. The classes for different primes are disjoint. Summing proves the bound.

Under the conjecture's hypotheses, some $p^2q$ divides $n$ for distinct primes $p,q$. Then $n/p\ge6$, so $1$ and $-1$ are distinct units modulo $n/p$. In particular **$n-p$ is a missing residue**. This proves the conjecture.

For example, modulo 12 the only allowed integer with gcd 2 is 2. The residue 10 is missing.

## Status

Full argument for the conjecture dated 13 December 2026. The check on 14 December covered the defining entries, [A395900](https://oeis.org/A395900), [A395984](https://oeis.org/A395984) and searches for the conjecture by identifier and description. No priority or external review is claimed.
