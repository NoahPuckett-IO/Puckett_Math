# Lean 4 proofs merged on lefttosolve

*Noah Puckett · November–December 2026 · formal checks merged into open-math-agents*

**In one sentence.** Lean 4 formalizations of known arguments, mostly sub-steps of Erdős problems, merged upstream; they are formal checks, not new mathematics.

Each folder PRN holds the file(s) exactly as merged into
[GuillaumeBAUD-coder/open-math-agents](https://github.com/GuillaumeBAUD-coder/open-math-agents) in pull request
#N, submitted from the fork NoahPuckett-IO. They build against that repository's Mathlib setup (the statements
they prove live in its statements/ and reductions/ folders), not on their own.

These are formalizations of known arguments, mostly variants or sub-steps of Erdős problems, and not new
mathematics.

| PR | File | Item |
|---|---|---|
| [#380](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/380) | Erdos340.erdos_340.variants.third.lean | Erdős #340, variant "third" |
| [#691](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/691) | Erdos1028.erdos_1028.variants.lower_bound.lean | Erdős #1028, lower bound |
| [#809](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/809) | Erdos917.erdos_917.variants.erdos_three_dvd.lean | Erdős #917, variant erdos_three_dvd |
| [#1729](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/1729) | Erdos1213.erdos_1213.variants.hegyvari.lean | Erdős #1213, Hegyvári variant |
| [#2264](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/2264) | Erdos542.erdos_542.variants.log_power.lean | Erdős #542, log-power variant |
| [#2351](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/2351) | Erdos445.erdos_445.variants.heilbronn.lean | Erdős #445, Heilbronn variant |
| [#2396](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/2396) | Erdos488.erdos_488.lean | Erdős #488 |
| [#7453](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/7453) | …erdos_470.variants.odd_weird_prime_div.R2.lean | Odd weird numbers: bound reduced to multiples of 9 or 15 |
| [#7884](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/7884) | oeis-a266982.lean | Statement of Hurt's Rule 81 divisor-sum conjecture (A266982) |
| [#8396](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8396) | Erdos317.erdos_317.variants.claim2.R1.H1.lean | Erdős #317, claim 2, step R1.H1 |
| [#8687](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8687) | Erdos727.erdos_727.variants.k_2.R1.H1.lean | Erdős #727, k = 2, step R1.H1 |
| [#8690](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8690) | Erdos936.erdos_936.variants.factorial_add_one.R1.H1.lean | Erdős #936, factorial + 1, step R1.H1 |
| [#8692](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8692) | Erdos936.erdos_936.variants.factorial_add_one.R1.H2.lean | Erdős #936, factorial + 1, step R1.H2 |
