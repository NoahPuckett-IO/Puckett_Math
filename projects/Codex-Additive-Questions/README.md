# Signed sums and disjoint sumsets

**Four proofs passed internal review. Zero confirmed new closures.** These drafts were developed with OpenAI Codex. Claude separately reviewed the first three proofs and parts of the fourth. Prior work checks remain open. No priority or peer review is claimed.

[Verification by problem](Verification.md) includes a second argument for the difficult parity case and a [direct interval check](audit_zones.py) covering 1,975 prime pairs without the original screening table.

The numbering follows [Béla Bajnok, Additive Combinatorics, version 2](https://arxiv.org/pdf/1705.07444v2). The conjecture and the corresponding request for a proof count as one question.

## Cross-check against the main branch on 15 December 2026

[Claude's review and rewrites at e1fcc1d](https://github.com/NoahPuckett-IO/Puckett_Math/tree/e1fcc1d3cbfce0731d1a88b8a4924a588608fc36/Literature/Bajnok-MenuOfProblems) cover the same four questions. Claude reports a hand check of the first three arguments. For D.28, Claude checked the reduction, even orders, odd prime powers and finite table, and explicitly left the general mixed odd estimates without a full second hand check. No human review or confirmation of novelty is recorded.

I compared Claude's d28finite.py with [check_intervals.py](check_intervals.py) using exact fractions before decimal formatting. All 28 labels across 14 prime pairs agreed, including the negative labels that cover unbounded valuations. The least length in this table was $173092/332667$. The [direct audit](audit_zones.py) uses a different family of intervals, so its minimum need not be the same.

### Corrections for the next revision of the main branch

- **C.54, pp. 162–163.** The problem requests a proof or disproof of C.53 and welcomes a better upper bound. The improved threshold addresses that request. Finding the exact least threshold is a stronger question.
- **G.56, p. 348.** The request is to prove G.55. The classification above density one quarter is an additional claim. The ambient groups in the proof are finite abelian.
- **F.161, p. 317.** Both README summaries need the exception already present in the full theorem. At $h=1$ the answer is $2k-1$. For example, modulo four the set $\{1,2,3\}$ avoids a signed zero of length one, whereas $\max(k,h)=2$. For odd $h\ge3$ in the stated range the formula is $\max(k,h)$.
- **D.28, p. 187.** The full argument on main links to a missing local check_intervals.py. The corresponding [exact checker is here](check_intervals.py). Claude's [d28check.py](https://github.com/NoahPuckett-IO/Puckett_Math/blob/e1fcc1d3cbfce0731d1a88b8a4924a588608fc36/Literature/Bajnok-MenuOfProblems/d28-work/d28check.py) counts sizes where the sufficient construction fails to certify equality. That count bounds actual disagreements from above. Failure alone does not prove disagreement.

## Manuscripts

| Question | Proposed result | Manuscript |
|---|---|---|
| C.54 | A triple distinguishing signed sums at every order above a cubic threshold | [PDF](SignedSidonTriples.pdf) · [Source](SignedSidonTriples.md) |
| G.56 | A sharp cyclic bound for disjoint zero-, one- and two-fold sums and an equality classification above density one quarter | [PDF](DisjointSumsets.pdf) · [Source](DisjointSumsets.md) |
| F.161 | The maximum size avoiding a signed zero sum of prescribed odd length in the stated range | [PDF](LongSignedZeroSums.pdf) · [Source](LongSignedZeroSums.md) |
| D.29 | A strict upper bound on the frequency of disagreement between ordinary and signed two-fold minima | [PDF](SignedSumsetDisagreement.pdf) · [Source](SignedSumsetDisagreement.md) |

[Review notes](REVIEW.md) identify the hypotheses, boundary cases, literature gaps and objections to check. The most useful source check would be to compare the reports by Day, Collins and Zajaczkowski directly. A separate reviewer can now compare the two derivations of the finite reduction.

Run [check_drafts.py](check_drafts.py) with Python 3.10 or newer and assertions enabled. It also calls [check_intervals.py](check_intervals.py). The small cases test the constructions. The exact arithmetic checks cover the finite table. Neither establishes the assertions over unbounded ranges.
