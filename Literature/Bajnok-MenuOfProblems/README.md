# Problems from Bajnok's *Menu of Research Problems*

*Noah Puckett · December 2026 · Béla Bajnok, “Additive Combinatorics: A Menu of Research Problems” (arXiv:1705.07444v2)*

**In one sentence.** Three problems from Bajnok's collection on sums in finite abelian groups, each with a short proof (the fourth is computer-assisted).

| Note | Problem | Result | Status |
|---|---|---|---|
| [Signed Sidon triples](01-signed-sidon-triples.md) | C.53, C.54 | $g^\pm(3,h)\le h^3+2h^2+3h+1$, which proves the conjectured bound $2h^3+2h^2+8h+1$. | draft, appears new |
| [Disjoint $\{0\}$, $A$, $A+A$](02-disjoint-sumsets.md) | G.55, G.56 | The maximum is $(p+1)n/(4p)$ for the least prime $p\equiv3 \pmod 4$ dividing $n$, and $\lfloor n/4\rfloor$ in cyclic groups otherwise. The extremal sets are classified above density $1/4$. | draft, appears new |
| [Long signed zero sums](03-long-signed-zero-sums.md) | F.161 | In $\mathbb Z_{2k}$, for odd $k-1\le h\le 2k-1$, the maximum is $\max(k,h)$. | draft, appears new |
| [Signed vs. ordinary minimum](04-signed-vs-ordinary-minimum.md) | D.28, D.29 | The two minimum sumset sizes differ for fewer than $n/4$ of the sizes $m$, in every abelian group. | draft, computer-assisted |

**How these were checked.** The second agent (Codex) found and wrote all three. Claude then checked every step by hand and ran small cases by computer:

- signed Sidon triples for $h\le12$;
- the exact maximum for cyclic $n\le40$;
- every odd length for $k\le7$.

All of these checks agree with the theorems. No human expert has reviewed the proofs yet.

**Prior work.** The risk is the unpublished Gettysburg College reports cited in the book, by Day (2011), Collins (2014) and Zajaczkowski (2013), and the 2018 published edition. We could not read either. Bajnok supervised those reports, so he is the right person to ask.

*Found by Codex; checked and rewritten with Claude Opus 5.5 High.*
