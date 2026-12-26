# Periodic integer continued fractions of √m: Question 4.1 is answered

*Noah Puckett · December 2026 · Question 4.1 of [arXiv:2612.09467](https://arxiv.org/abs/2612.09467) by H. Yoshizaki*

**In one sentence.** Every period length that √m allows with integer partial quotients can also be reached with no zero in the period.

- **Question.** If √m has a periodic expansion with integer partial quotients and period length ℓ, zeros allowed, does it have one with one pre-period term, period length ℓ and no zero in the period?
- **Result.** Yes, for every ℓ. Yoshizaki had proved ℓ ≤ 3.
- **Proof.** [PROOF.md](PROOF.md). A zero entry is a backtrack in the Farey graph, so a shortest walk, lengthened along the integers, avoids them. The last entry is handled by comparing denominators.
- **Independent proof.** Jonathan Nadeau found a [different proof](https://github.com/nadeaujonny/partitions-parity-bias/tree/main/picf-nondegenerate) at almost the same time.
- **Check.** verify.py builds the expansion in 4,536 cases with m ≤ 400.
- **Status.** Sent to Yoshizaki on 10 December 2026. Not refereed.
