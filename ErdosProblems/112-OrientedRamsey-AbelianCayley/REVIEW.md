# What a reviewer should check in the Problem #112 folder

*Noah Puckett · December 2026 · review checklist*

**In one sentence.** A list of the claims in this folder that still need an independent check before anyone relies on them.

None of this has been reviewed or published, and I haven't confirmed that it's new. Erdős–Rado Problem #112 itself (the unrestricted k(m,3)) is still open, and any summary should say so.

1. **The 60-vertex graph** (RAMSEY.md, witness.py). Check independently that it has no transitive triangle and no independent set of size 9. Compare its connection set with earlier circulant constructions, up to multiplication by units.
2. **The abelian exclusion search** (Abelian112.cs). Audit the first-orbit reduction and the bound on the size of the connection set. Then reproduce the exclusions with a separately written program before relying on the classification.
3. **The stability theorem** (ADDITIVE.md). Try to break the midpoint argument, check the boundary examples at density 1/3, and compare the tables with existing finite-group data.
4. **The digit notes** (DIGITS.md). These are separate from the rest. The decimal reversal question is still open. Look for earlier proofs before calling any of the other entries new.

The commands for every computation are in README.md.
