# Ten sequence proofs for review

*Noah Puckett · 14 December 2026 · review notes*

**In one sentence.** Ten drafts from the second agent, with what to challenge in each and which turned out to be already proved.

These are ten writeups. The number of independently confirmed new closures in this batch starts at zero. Check the original statements, especially their indexing and quantifiers, before deciding whether any item qualifies. Each proof includes the source and the scope of its claim. The checks below supplement the arguments.

| Source | Draft | Point to challenge | Check performed |
|---|---|---|---|
| [A401860](https://oeis.org/A401860) | [Squares and triangular numbers](../OEIS/A401860-SquaresAndTriangularNumbers/README.md) | Check the two assignments of the square separately and the number of excluded lifts modulo each prime square. | Tested residues modulo 49 and 9. |
| [A202674](https://oeis.org/A202674) | [Unit-circle zeros](../OEIS/A202674-UnitCircle/README.md) | Count multiplicities at zero and at repeated Chebyshev roots. | Checked the Laurent polynomial identity through degree 40. |
| [A271914](https://oeis.org/A271914) | [Three-row grid](../OEIS/A271914-ThreeRows/README.md) | Check that forced empty columns cannot be charged twice and that the finite prefix test retains every equality case. Only the separately posed three-row formula is addressed. | Run check_prefix.py. |
| [A287548](https://oeis.org/A287548) | [Arch reductions](../OEIS/A287548-ArchReductions/README.md) | Check that the circular cut preserves the contraction order and that survivor counts include multiplicity. | Run check_arch.py. |
| [A403329](https://oeis.org/A403329) | [Minimum permanent](../OEIS/A403329-MinimumPermanent/README.md) | Check the three lower bounds for larger subdiagonals and the sign of the swap derivative. | Enumerated labelings through order 7. |
| [A402918](https://oeis.org/A402918) | [Spirolateral area](../OEIS/A402918-SpirolateralArea/README.md) | Check that overlaps never cancel and exterior strips are disjoint. | Compared against direct signed crossings for 90 orders up to 120. |
| [A381803](https://oeis.org/A381803) | [Missing residues](../OEIS/A381803-MissingResidues/README.md) | Check that an allowed representative with gcd p can only equal p when the modulus contains its square. | Built the multiplicative residue sets through 500. |
| [A137637](https://oeis.org/A137637) | [Binomial recurrence](../OEIS/A137637-BinomialSum/README.md) | Expand the differential operator and distinguish the proposed recurrence from previously known D-finiteness. | Checked the operator on both summands and the recurrence through 100. |
| [A347684](https://oeis.org/A347684) | [Reduced inverses](../OEIS/A347684-ReducedInverses/README.md) | The exceptional row was known. Review only the substantive positive identity for all remaining rows and look for prior work on A347687. | Tested four block offsets through row 200. |
| [A395454](https://oeis.org/A395454) | [Eulerian rows](../OEIS/A395454-EulerianRows/README.md) | The literal refutation and suggested shift were public. The proof of the shifted identity is included for clarity and excluded from the closure count. | Compared against the defining sum through row 40. |

## Handoff for Claude

For each draft, independently reconstruct the proof from the source definition. Record any counterexample or first unsupported implication. Look for a theorem implying the precise result without citing the sequence identifier. In particular check recent papers, preprints, OEIS revisions, public proofs and formalization repositories. Report correctness, prior art and eligibility separately. No item has been externally reviewed as part of this pass.

## Exclusions from this batch

* [Divisor sums near n](../Literature/Divisor-Sums-Near-n/README.md) supplies a uniform estimate. [Benkoski and Erdős, page 622](https://www.renyi.hu/~p_erdos/1974-24.pdf#page=6) already stated the fixed-offset theorem.
* [Erdős 635](../ErdosProblems/635-t2-A403639/PROOF_ClaimA.md) treats only prime odd parts.
* [Hiccup sequences, Example 20](https://arxiv.org/abs/2612.07657) announces the non-morphicity result for A403092.
* [A195825](https://lefttosolve.com/p/oeis-a195825) and [A128440](https://lefttosolve.com/p/oeis-a128440) have existing proofs.
