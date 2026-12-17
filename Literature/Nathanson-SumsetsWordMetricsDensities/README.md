# Sumsets, word metrics, complex forests and densities

*Noah Puckett · 14 December 2026 · drafts, not yet reviewed*

**In one sentence.** Answers to questions of Nathanson, of Faisant–Grekos–Pandey–Somu and of Leonetti–Tringali: five full answers, one already known, two partial.

These notes answer questions posed by M. Nathanson, by Faisant, Grekos, Pandey and Somu, and by Leonetti and Tringali. Five notes give full arguments, one turned out to be known already, and two are partial. Each note starts by linking the exact question it answers. Prior work may overlap, and none of this has been reviewed outside this repo.

## Full answers

| Note | Question (plain version) | Answer |
|---|---|---|
| [01-fixed-size.md](01-fixed-size.md) | Nathanson: fix a size k. Are there infinitely many essentially different k-element sets X with more sums than differences, \|X+X\| > \|X−X\|? | Yes, for every k ≥ 32. The proof pads a classical 8-element example with a "free row". |
| [02-word-metrics.md](02-word-metrics.md) | Nathanson: given a generating set of ℤ, can you decide whether every integer is reached by words of some bounded length (a "phase transition"), and whether finitely many integers are left out just before that? | No. Both problems are undecidable, even when membership in the generating set is easy to compute. Precisely, they are Σ⁰₃-complete. |
| [03-complex-forests.md](03-complex-forests.md) | Nathanson: find free semigroups of every rank k ≥ 3 acting on complex numbers, and describe their "forests" (orbit trees). | Explicit free generators at every rank, a description of every root and component, and an algorithm that decides whether two points lie in the same tree. |
| [06-thin-sumsets.md](06-thin-sumsets.md) | Faisant–Grekos–Pandey–Somu: how thin can A be if kA has a prescribed density α? | Thinnest possible: \|A ∩ [0,x)\| ≍ x^{1/k}. One set works at once for every finite shift set B, giving d(kA + B) = α. |
| [08-density-questions.md](08-density-questions.md) | Leonetti–Tringali, Questions 3–7: what can "upper densities" in their axiomatic sense do? | There is a monotone upper density with a set of density ½ that cannot be split into two pieces of density ¼. Other answers: a spectrum that is neither closed nor convex, and replies to the related questions. |

## Already known

[07-sparse-obstruction-known.md](07-sparse-obstruction-known.md) builds a sparse set B such that C + B can only have density 0 or 1. P. Leonetti ([arXiv 2609.29660, Thm 1.10](https://arxiv.org/abs/2609.29660)) already had this result, so it is not counted. The note is kept for its arguments.

## Partial

- [04-dope-pell.md](04-dope-pell.md): one case of Alon–Kravitz–O'Bryant Conjecture 17, namely when λ is the square root of a positive rational. It is settled using a Pell equation.
- [05-density.md](05-density.md): Nathanson Problem 17. The best growth exponent is 1, and it is attained. The exact best density is still open.

## Prior-art search (14 Dec 2026)

I searched the web, arXiv, GitHub (including the-omega-institute/trureturing) and citing papers. No earlier answers turned up for notes 01, 02, 03, 06 or 08. On note 08, Question 4 asks for a subset **in the domain** of the induced density, and the counterexample is about exactly that, so it doesn't contradict the strong Darboux property of arXiv 1510.07473. Question 6 was already answered in the original paper's note added in proof.

Note 04 (the square-root case of Alon–Kravitz–O'Bryant Conjecture 17) was claimed publicly, with Lean, in [trureturing issue #43767](https://github.com/the-omega-institute/trureturing/issues/43767) on 12 Dec 2026, so it is not counted.

The answers were emailed to Nathanson (notes 01–03, 05), Leonetti and Tringali (note 08), and Faisant, Grekos, Pandey and Somu (note 06) on 14 Dec 2026.

## Points to double-check

- The signed-residue step in note 02.
- The binary carry bound in note 06.
- The modular lifting step in note 08.

check.ps1 (optional, PowerShell) checks 24 small cases from note 01.
