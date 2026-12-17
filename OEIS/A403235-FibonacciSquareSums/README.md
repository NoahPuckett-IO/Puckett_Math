# OEIS A403235: the prime-power conjecture is equivalent to there being no Wall–Sun–Sun primes

*Noah Puckett · 13 December 2026 · a conjecture by C. O. Zizka*

**In one sentence.** Zizka's conjecture holds if and only if no Wall–Sun–Sun prime exists, so it is as hard as that famous open question.

- **Problem.** C. O. Zizka (Dec 2026) conjectured that A403235 contains no prime power p^n with n ≥ 2 and p ≠ 5.
  - A403235 lists the k for which some k consecutive Fibonacci squares have a sum divisible by k.
- **Result.** [THEOREM_A403235.md](THEOREM_A403235.md) proves the following.
  - **Closed forms.** For even k the sum is F_k·F_{2i+k−1}. For odd k, 5 times the sum is L_k·L_{2i+k−1} + 2(−1)^{i−1}.
  - **Powers of 2.** 2^n is never a term for n ≥ 2.
  - **Odd p ≠ 5.** If p^n is a term with n ≥ 2, then p is a Wall–Sun–Sun prime. Conversely, p² is a term iff p is a Wall–Sun–Sun prime.
  - **So the conjecture is equivalent to "there are no Wall–Sun–Sun primes".** That is a famous open problem, and the standard heuristics predict infinitely many such primes.
- **Unconditional.** The conjecture holds for every p below the current Wall–Sun–Sun search bound (> 9.7·10^14).
- **Script.** fibsq.py sanity-checks the identities, reproduces the OEIS data, and finds no p < 10^5 with L_p ≡ 1 (mod p²).
