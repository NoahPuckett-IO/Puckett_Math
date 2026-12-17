# Loser-first War: endless deals exist for every n that is not a power of 2

*Noah Puckett · 13 December 2026 · on D. Okwor's conjecture in OEIS A400868*

**In one sentence.** Every deck size that is not a power of 2 has a deal that never ends.

- **Problem.** D. Okwor (Oct 2026) conjectured that a(n) = 0 exactly when n is a power of 2. Here a(n) counts the deals of n cards in single-suit War, with the losing card placed first, that never end.
  - lefttosolve (oeis-a400868) refuted the "if" direction with an endless deal at n = 128.
  - Its dossier says the other direction, that every non-power of 2 has an endless deal, was not proved.
- **Result.** [THEOREM_war_nonpowers.md](THEOREM_war_nonpowers.md) gives an explicit endless deal for every n = 2^v·m with m odd and m ≥ 3, with a complete proof.
  - Every card carries a (v+1)-bit register that rotates each time the card plays. Cards with more 1-bits rank higher.
  - Every battle pits two registers that differ in one bit, so play settles into runs of 2^v wins for each side in turn.
- **Priority check.** Okwor's repo only counts loser-first deals; its constructions are all for the winner-first rule (A400411).
- **Open.** a(32) and a(64). Evidence for the anchor-gap identity g_A + g_B = n + 2^{v₂(n)} is in anchors\*.py and gaptest.py, but it is not proved.
- **Scripts.**
  - war.py: simulator and exhaustive cycle finder.
  - construct.py: builds the deal of the theorem and checks it for 3 ≤ n ≤ 71.
  - The others are exploration.
