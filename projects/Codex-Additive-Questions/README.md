# Signed sums and disjoint sumsets

**Four proofs passed internal review. Zero confirmed new closures.** These drafts were developed with OpenAI Codex. Independent review and prior work checks remain open. No priority or peer review is claimed.

[Verification by problem](Verification.md) includes a second argument for the difficult parity case and a [direct interval check](audit_zones.py) covering 1,975 prime pairs without the original screening table.

The numbering follows [Béla Bajnok, Additive Combinatorics, version 2](https://arxiv.org/pdf/1705.07444v2). The conjecture and the corresponding request for a proof count as one question.

| Question | Proposed result | Manuscript |
|---|---|---|
| C.54 | A triple distinguishing signed sums at every order above a cubic threshold | [PDF](SignedSidonTriples.pdf) · [Source](SignedSidonTriples.md) |
| G.56 | A sharp cyclic bound for disjoint zero-, one- and two-fold sums and an equality classification above density one quarter | [PDF](DisjointSumsets.pdf) · [Source](DisjointSumsets.md) |
| F.161 | The maximum size avoiding a signed zero sum of prescribed odd length in the stated range | [PDF](LongSignedZeroSums.pdf) · [Source](LongSignedZeroSums.md) |
| D.29 | A strict upper bound on the frequency of disagreement between ordinary and signed two-fold minima | [PDF](SignedSumsetDisagreement.pdf) · [Source](SignedSumsetDisagreement.md) |

[Review notes](REVIEW.md) identify the hypotheses, boundary cases, literature gaps and objections to check. The most useful source check would be to compare the reports by Day, Collins and Zajaczkowski directly. A separate reviewer can now compare the two derivations of the finite reduction.

Run [check_drafts.py](check_drafts.py) with Python 3.10 or newer and assertions enabled. It also calls [check_intervals.py](check_intervals.py). The small cases test the constructions. The exact arithmetic checks cover the finite table. Neither establishes the assertions over unbounded ranges.
