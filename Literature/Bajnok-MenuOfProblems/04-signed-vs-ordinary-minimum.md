# Signed and ordinary minimum sumsets differ for fewer than a quarter of sizes

*Noah Puckett · December 2026 · on Problems D.28 and D.29 in Bajnok, “Additive Combinatorics: A Menu of Research Problems” (arXiv:1705.07444v2, p. 187)*

**In one sentence.** In every finite abelian group of order $n$, the minimum size of a two-fold sumset equals the minimum size of a two-fold signed sumset for all but fewer than $n/4$ of the sizes $m=1,\dots,n$.

## The question

For an $m$-element set $A$ in a group $G$ of order $n$, let $\rho(G,m,2)$ be the smallest possible $|A+A|$. Let $\rho_\pm(G,m,2)$ be the smallest possible size of the signed sumset $\{\pm a\pm b\}$, using coefficient vectors of absolute sum exactly $2$. Problem D.28 asks whether $\rho_\pm(G,m,2)\ne\rho(G,m,2)$ for fewer than $n/4$ values of $m$.

## The answer

**Theorem (computer-assisted draft).** Yes, for every finite abelian group.

## The idea

Bajnok and Matzke (arXiv:1412.1608) give $\rho$ exactly as a minimum over the divisors of $n$, and they give an upper bound for $\rho_\pm$ as the same minimum over a smaller set of divisors. **If an ordinary minimizer is in the smaller set, the two minima are equal.**

Put $x=2m/n$. The question then becomes about lengths: the sizes $m$ where this can fail should cover less than half of $(0,1]$. Every squarefree divisor is always allowed. The only enemies are divisors containing a square, and those are large, so they can win only on short stretches.

## What is proved and how

- *The reduction*, from Theorem 5 of Bajnok–Matzke to the length condition, is checked by hand.
- *Even orders* and *odd prime powers* are proved in a few lines and checked by hand.
- *Mixed odd orders* use a long case analysis ([full argument](d28-work/full-argument.md)). One part is a finite table of 14 prime pairs. We recomputed that table with independent code ([d28finite.py](d28-work/d28finite.py)), and the labels and lengths match exactly. The general estimates were tested numerically for 369,809 more prime pairs, and the $p\ge53$ lemma for every prime up to 1500. **They have not been checked line by line by hand.**
- *Direct brute force* ([d28check.py](d28-work/d28check.py)) covers every order $n\le 20{,}000$, using the worst exponent for each $n$. The fraction of bad sizes always stays below $1/4$. The largest is $0.2498$ at $n=3^9$, and pure prime powers approach $1/4$ from below.

## Scope and prior work

This is the least certain of the four notes, because part of the general case is checked only by computer. It uses only the known upper bound for $\rho_\pm$, so it does not determine $\rho_\pm$ exactly. Not reviewed by a human expert, and not refereed.

*Found and written by the second agent (Codex). Checked and summarized with Claude Opus 5.5 High.*
