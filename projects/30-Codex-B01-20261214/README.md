# Hand proofs for five published questions

Research drafts developed with OpenAI Codex on 14 December 2026. Each of the five notes below gives a full argument for the stated question. The proofs have been checked internally. Prior work may overlap, and no priority or peer review is claimed.

| Question | Result |
|---|---|
| [Fixed-size sum-dominant sets](01-fixed-size.md) | Every size at least 32 admits infinitely many affine classes. |
| [Phase transitions on the integers](02-word-metrics.md) | Both decision problems are undecidable, even with computable membership. The type problem remains undecidable at diameter three. |
| [Complex forests](03-complex-forests.md) | Explicit free generators at every rank, their roots and an algorithm for finding components. |
| [Thin sets with prescribed sumset density](06-thin-sumsets.md) | Optimal growth order with one set working for all nonempty finite shift sets. |
| [An infinite summand obstruction](07-sparse-obstruction.md) | A zero-density set forces any sumset of positive lower density to have upper density one. Its counting function can be bounded by a logarithm times any prescribed factor tending to infinity. |

The last two notes address different questions. The first constructs a thin set for a prescribed density. The second constructs one infinite set that rules out every intermediate density, regardless of the other summand.

## Partial results

[Dope matrices](04-dope-pell.md) treats the positive-rational square-root case. [Terminal sphere density](05-density.md) determines the growth exponent and the optimum in small radii. Neither resolves the full conjecture.

## Review notes

Each note links to its problem statement and discusses scope. Check the signed-residue argument in the second note, the binary carry bound in the fourth full proof and the modular lifting step in the fifth. The optional [PowerShell check](check.ps1) covers 24 small examples in the first note.
