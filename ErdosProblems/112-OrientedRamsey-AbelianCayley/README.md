# Abelian Cayley graphs for Erdős Problem #112, plus digit notes

*Noah Puckett · 13 December 2026 · computer-assisted results, not independently checked*

**In one sentence.** Searching only symmetric (Cayley) graphs gives exact extremal values for oriented Ramsey and additive problems over abelian groups, but the k(9,3) ≥ 61 bound was already public.

Work from 13 December. Erdős Problem #112 asks for oriented Ramsey numbers k(n,3): the least N such that every oriented graph on N vertices has a transitive triangle or n independent vertices. The idea here is to search only *symmetric* graphs, i.e. Cayley graphs on abelian groups, where complete searches are feasible. Most results are exact values found by complete computer searches over finite abelian groups. A search that finds nothing proves something only if the search program is right, and no second implementation has checked these yet. I haven't confirmed that any of it is new. The unrestricted problems behind it are still open.

**Prior art (found 14 Dec).** The bound k(9,3) ≥ 61 was already public on 11 Nov 2026 in [rsvaultpudgy-create/erdos-112-lower-bounds](https://github.com/rsvaultpudgy-create/erdos-112-lower-bounds), using a circulant on ℤ/60 with connection set {5,12,14,18,21,25,27,34}. Our graph is a different, valid witness for the same bound, so it is not a new result. The classifications of abelian Cayley maxima have not been found elsewhere.

## What's here

- [RAMSEY.md](RAMSEY.md): oriented Ramsey numbers (Erdős–Rado, Erdős Problem #112).
  - An explicit 60-vertex oriented graph on ℤ/60 with connection set {2, 3, 21, 22, 35, 36, 54, 55}. It has no transitive triangle and no independent set of size 9, so **k(9,3) ≥ 61**. You can check this by hand or with witness.py, without trusting any search.
  - The largest oriented abelian Cayley graphs avoiding a transitive triangle and an independent k-set, for k = 6, 7, 8, 9, have orders **28, 36, 45 and 60**. The numbers of maximizers up to isomorphism are 1, 5, 3 and 1. This took 416,800,702 candidate checks.
- [ADDITIVE.md](ADDITIVE.md): the same approach applied to other problems.
  - Triangle Ramsey numbers R(3,t) for t = 10–13 restricted to abelian groups. These match the known cyclic values 39, 46, 49 and 58.
  - Translation-invariant 3-colourings of K₁₆ across the five abelian groups of order 16.
  - Several finite-group values for Sidon, maximal Sidon, weak Sidon, difference-basis and additive-basis problems.
  - A stability theorem for progression-free sets in two infinite families of product groups, with examples showing the threshold is sharp.
- [DIGITS.md](DIGITS.md): short arguments for several OEIS digit conjectures, most of them rediscoveries.
  - New here: a counterexample to the decimal digit-reversal conjecture would need at least 363 digits. The conjecture itself is still open.

## Checking it

The Python checks use Python 3.10 or later and no extra packages. Run them from this folder:

- python witness.py checks the 60-vertex graph, plus three altered versions that should fail.
- python verify.py checks the directed witnesses, that every group was covered, and the isomorphism classes, against results.txt.
- python audit.py checks the additive examples, the stability lemma, the 3-colouring count and the undirected witnesses.
- python digits.py reruns the digit computations.

The complete searches need PowerShell 7.6 and .NET 10:
- pwsh -File abelian.ps1 regenerates results.txt.
- pwsh -File triangle.ps1 regenerates triangle.txt.
- pwsh -File survey.ps1 should reproduce survey.txt followed by survey45.txt, up to line endings.

The claims that no larger graph exists rest on these searches, not on the short Python checks. run.ps1 with Cyclic112.cs is a separate cross-check for cyclic groups. search.py is an exploratory random search and isn't needed for any claim.

## What still needs doing

See [REVIEW.md](REVIEW.md). In short: rewrite the abelian exclusion search independently, look for the 60-vertex graph and the classifications in existing datasets, and check the stability theorem against the literature on progression-free sets.
