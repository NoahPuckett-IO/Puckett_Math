# Hand proofs on sumsets, word metrics, forests and density

Research drafts developed with OpenAI Codex on 14 December 2026. The following notes contain complete arguments for their stated claims. The proofs have been checked internally. Prior work may overlap, and no priority or peer review is claimed.

| Question | Result |
|---|---|
| [Fixed-size sum-dominant sets](01-fixed-size.md) | Every size at least 32 admits infinitely many affine classes. |
| [Phase transitions on the integers](02-word-metrics.md) | Both decision problems are undecidable, even with computable membership. The type problem remains undecidable at diameter three. |
| [Complex forests](03-complex-forests.md) | Explicit free generators at every rank, their roots and an algorithm for finding components. |
| [Thin sets with prescribed sumset density](06-thin-sumsets.md) | Optimal growth order with one set working for all nonempty finite shift sets. |
| [Generalized densities](08-density-questions.md) | A monotone upper density whose induced density cannot subdivide a set of value one half. Also a nonclosed, nonconvex spectrum and answers to related questions. |

## Prior result identified on 14 December

[An infinite summand obstruction](07-sparse-obstruction-known.md) gives two proofs of an obstruction. [Paolo Leonetti, Theorem 1.10](https://arxiv.org/abs/2609.29660) already answers the universal existence question negatively. Exclude that question from the closure count. The separate thin-set construction in note 06 concerns finite shifts.

## Partial results

[Dope matrices](04-dope-pell.md) treats the positive-rational square-root case. [Terminal sphere density](05-density.md) determines the growth exponent and the optimum in small radii. Neither resolves the full conjecture.

## Review notes

Each note links to its problem statement and discusses scope. Check the signed-residue argument in the second note, the binary carry bound in the fourth full proof and the modular lifting step in the fifth. The optional [PowerShell check](check.ps1) covers 24 small examples in the first note.
