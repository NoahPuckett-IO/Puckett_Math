# Ramsey and additive research | 13 December 2026

**Working drafts for independent review.** These results were developed with OpenAI Codex. Priority remains unconfirmed. The original unrestricted problems remain open in this work.

Start with [the oriented Ramsey draft](RAMSEY.md). It gives a 60-vertex witness for k(9,3) ≥ 61 and computes the abelian Cayley maxima for k = 6 through 9. The second paper, [finite additive problems](ADDITIVE.md), covers triangle Ramsey numbers, three-colorings, nine packing and covering questions, and a sharp stability theorem for progression-free sets. [The digit notes](DIGITS.md) distinguish earlier rediscoveries from a partial reversal bound.

## Reproduction

Run from this folder with Python 3.10 or later and assertions enabled. No third-party Python packages are needed.

- `python witness.py` checks the 60-vertex example and three mutations.
- `python verify.py` checks directed witnesses, group coverage and extremal isomorphism classes against results.txt.
- `python audit.py` checks the additive examples, the stability lemma, the three-color count and undirected witnesses.
- `python digits.py` replays the digit computations.

For complete searches use PowerShell 7.6 and .NET 10 in fresh processes. Run `pwsh -File abelian.ps1` and `pwsh -File triangle.ps1` to regenerate results.txt and triangle.txt. Run `pwsh -File survey.ps1` and compare the output to survey.txt followed by survey45.txt. Line endings and trailing whitespace can vary. The exclusion claims require the searches, beyond the short Python checks. The auxiliary run.ps1 and Cyclic112.cs cross-check cyclic cases. The optional search.py records exploratory randomized searches and is not needed for proof.

## Review priorities

1. Rebuild the abelian exclusion search independently and compare canonical winners. Audit the orbit reduction and lower degree limits.
2. Search non-indexed repositories for the 60-vertex graph and the four classification results. Compare up to automorphism and directed graph isomorphism.
3. Check the stability result against literature on progression-free product groups. The paper includes counterexamples exactly at the threshold.
4. Treat the tables as computational data until the bounds are independently reproduced and priority established. No submission or peer review is implied.
