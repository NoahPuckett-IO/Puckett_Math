# Puckett_Math

Noah Puckett's research on open problems in mathematics, 26 November – 7 December 2026: proofs, partial results,
formal Lean proofs, verification scripts and negative results.

> **Provenance.** All of this was done with **Claude (Anthropic)**, which did a large share of the mathematics and
> essentially all of the code. **None of it is peer reviewed.** The two solved results were sent to the authors of the
> original papers on 2 December 2026 and have not been submitted anywhere. Status labels are deliberately
> conservative: *solved*, *partial*, *searched*, *audited*, *dropped*.

## The write-up

| Document | What it is |
|---|---|
| [`paper/main/puckett_math.pdf`](paper/main/) | **Main report.** Everything in one paper-style document: solved results, partial progress, Lean work, searches, audits, dropped problems, caveats. |
| [`paper/star-decomposition/`](paper/star-decomposition/) | Full proof: answer to Lee's Question (i) on star decompositions. |
| [`paper/lattice-traffic/`](paper/lattice-traffic/) | Full proof: Conjecture 7.4 of Gil–Liang–Odetola–Weiner for n ≥ 496. |
| [`paper/one-sided-shakan/`](paper/one-sided-shakan/) | Partial results: one-sided Shakan inequality (Hegarty–Ognissanti, Remark 5.2). |
| [`paper/three-sum-free/`](paper/three-sum-free/) | Partial results: 3-sum-free subsets of [−1, 1] (Hegarty–Ognissanti, Conjecture 8.8). |

Each folder has the LaTeX source. The PDFs are built by the GitHub Action in `.github/workflows/pdf.yml`
(Tectonic) and committed next to the sources.

## Results at a glance

| Problem | Status | Result | Folder |
|---|---|---|---|
| J. Lee, Question (i), [arXiv:2611.24973](https://arxiv.org/abs/2611.24973) | **solved** | σ(G) ≥ k² ⇒ every complete multipartite G splits into K₁,ₖ and K₁,ₖ₊₁, for all k ≥ 3; sharp | [`projects/01-StarDecomposition`](projects/01-StarDecomposition) |
| Gil–Liang–Odetola–Weiner, Conj. 7.4, [arXiv:2609.01562](https://arxiv.org/abs/2609.01562) | **solved** | Max traffic at (1,1), (n−1,n−1) for every n ≥ 496; ρ(n) < 1 | [`projects/02-LatticeTraffic`](projects/02-LatticeTraffic) |
| Hegarty–Ognissanti, Rem. 5.2, [arXiv:2611.41617](https://arxiv.org/abs/2611.41617) | partial | Sharp constant 8; proved identities and cut inequalities; runs invariant; all sets with max ≤ 38 checked | [`projects/03-OneSidedShakan`](projects/03-OneSidedShakan) |
| Hegarty–Ognissanti, Conj. 8.8 | partial | Proved when outer blocks are full, when a + b ≥ 1/2, and with no low elements; reduction recovering B₂; small-element case open | [`projects/04-ThreeSumFree`](projects/04-ThreeSumFree) |
| Five arXiv conjectures, 7 Dec | 1 claimed, 4 open | DOW Conj. 6.1 ([arXiv:2612.00880](https://arxiv.org/abs/2612.00880)) proof written same day, **not yet re-checked** | [`projects/05-Cram-2026-12-07`](projects/05-Cram-2026-12-07) |
| 13 Lean proofs on lefttosolve | merged | Formalizations of known arguments (table below) | [`lean/`](lean/) |
| Erdős #7, odd covering systems | searched | Dai–Li–Li–Yi method falls short for 7∣Q (≈1.19), least odd modulus ≤ 7 (1.10), least squarefree ≤ 6 (1.10), 25∣Q (≈1.54) | [`projects/06-Erdos7-OddCovers`](projects/06-Erdos7-OddCovers) |
| Erdős #1094 | audited | Static audit of 12,347-line Lean PR #117860; independent fixed-k bound; error found in arXiv:2609.25042v1 | [`projects/07-Erdos1094-Audit`](projects/07-Erdos1094-Audit) |
| Erdős #647 | searched | No candidate in windows above 10²⁴, 10²⁵, 10²⁶ (proves nothing) | [`projects/08-Erdos647-Search`](projects/08-Erdos647-Search) |
| Lonely runner, 14 runners (k = 13) | searched, stopped | Independent re-check of Allikvere 2026: 45 prime gates, mass 256.4 of 328.2 | [`projects/09-LonelyRunner-k13`](projects/09-LonelyRunner-k13) |
| Khovanova–Knop sages, Question 12 | parked | 5R3E CP-SAT undecided after 6 h | [`projects/10-Sages-5R3E`](projects/10-Sages-5R3E) |
| Erdős #686, A067720, iterated harmonic numbers, Euler zigzag, Fibonacci-squared words, EvenQuads, #708, #506 | dropped | Reasons in the main report, §9 | `projects/11`–`16`, [`notes/`](notes/) |

## Lean proofs merged on lefttosolve

Merged into [GuillaumeBAUD-coder/open-math-agents](https://github.com/GuillaumeBAUD-coder/open-math-agents) from
GitHub user NoahPuckett-IO. Most formalize variants or steps of Erdős problems. They are formal checks of known
arguments, not new mathematics. The merged files are copied in [`lean/`](lean/).

| Merged | Item | PR |
|---|---|---|
| 26 Nov | Erdős #340, variant "third" | [#380](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/380) |
| 26 Nov | Erdős #1028, lower bound | [#691](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/691) |
| 26 Nov | Erdős #917, variant erdos_three_dvd | [#809](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/809) |
| 26 Nov | Erdős #1213, Hegyvári variant | [#1729](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/1729) |
| 26 Nov | Erdős #542, log-power variant | [#2264](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/2264) |
| 26 Nov | Erdős #445, Heilbronn variant | [#2351](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/2351) |
| 27 Nov | Erdős #488 | [#2396](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/2396) |
| 27 Nov | Odd weird numbers: bound reduced to multiples of 9 or 15 | [#7453](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/7453) |
| 27 Nov | Statement of Hurt's Rule 81 divisor-sum conjecture (OEIS A266982) | [#7884](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/7884) |
| 27 Nov | Erdős #317, claim 2, step R1.H1 | [#8396](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8396) |
| 27 Nov | Erdős #727, k = 2, step R1.H1 | [#8687](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8687) |
| 27 Nov | Erdős #936, factorial + 1, step R1.H1 | [#8690](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8690) |
| 27 Nov | Erdős #936, factorial + 1, step R1.H2 | [#8692](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8692) |

Also posted: lefttosolve note 600815 on Erdős #7.

## Repository layout

```
paper/        LaTeX sources (and built PDFs) of the main report and four companion papers
projects/     one folder per problem: working notes (PROOF.md / NOTES.md / WRITEUP.md) and the scripts beside them
lean/         Lean 4 files of the 13 merged lefttosolve PRs, one folder per PR
notes/        problem-hunt logs and screening notes (how problems were chosen, what was ruled out)
```

The working notes in `projects/` are the primary record; the papers were compiled from them, and every claim in
the papers can be traced to a note. Notes were written as the work happened, so later sections sometimes supersede
earlier ones (this is marked where it matters).

## Reproducing the computations

Scripts are Python 3 (some need `ortools`, `numpy`, `numba`, `mpmath`, `networkx`). Many were run on a 16-thread PC
for minutes to hours; the expensive ones are the star-decomposition residual checks (`cpsat_all_v3.py`), the
Shakan exhaustive search (`deficit_enum.py`) and the lonely-runner gates (`gate.py`). Paths inside some scripts
assume the original `~/math/<Project>` layout.

## What is not here

- Copies of other people's papers, forum threads and agent briefs that were downloaded for reading (cited by arXiv
  number or URL instead).
- Large raw outputs: search checkpoints (`*.jsonl`), logs, and bulk scraped problem lists.
- Another contributor's 12,347-line Lean file audited for Erdős #1094 (it is lefttosolve PR #117860).
- Two projects, on Chowla and on Leech, whose records are on another machine.
- Email drafts and anything personal.

## License

No license has been chosen yet; until one is added, all rights are reserved by the author.
