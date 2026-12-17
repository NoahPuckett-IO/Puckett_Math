# Endless deals in loser-first War exist for every n that is not a power of 2

*Noah Puckett · 13 December 2026 · OEIS A400868*

**In one sentence.** Whenever n has an odd factor m ≥ 3, an explicit deal of n cards never ends.

**Problem (OEIS A400868, D. Okwor, Oct 2026).** Cards 1..n are dealt alternately to two players, player 1 first. Each turn, both players reveal their top card and the higher card wins. The winner puts **the losing card and then the winning card** at the bottom of their pile. A player with no cards loses. a(n) counts the deals that never end. Conjecture: a(n) = 0 exactly when n is a power of 2.

**Status before this note.**
- Data: a(n) > 0 for every non-power of 2 up to 16, and a(n) = 0 for n = 1, 2, 4, 8, 16.
- The equivalence was refuted on lefttosolve (oeis-a400868, merged 2026-11-29) by an endless deal at n = 128 = 2^7.
- That dossier states that the proof "does not prove endlessness for every n that is not a power of two". That direction was open.

**Theorem.** Let n = 2^v·m with m odd and m ≥ 3, i.e. any n that is not a power of 2. Then some deal of n cards never ends, so a(n) > 0.

Combined with the n = 128 example, the corrected picture is:
- a(n) > 0 for every non-power of 2 (this note);
- a(2^k) = 0 for k ≤ 4;
- a(128) > 0;
- a(32) and a(64) are unknown.

## 1. Positions and the invariant

**Positions.** A position is a pair of piles (A, B), top card first. One turn compares A[0] with B[0]. If A[0] > B[0], the new position is (A[1:] + (B[0], A[0]), B[1:]). Otherwise it is (A[1:], B[1:] + (A[0], B[0])).

**Registers.** Fix s = 2^v and m as above. A *register* is an integer r with 0 ≤ r < 2s, viewed as a (v+1)-bit word. Its *top bit* is ⌊r/s⌋, its *weight* w(r) is its number of 1-bits, and its rotation is

  ρ(r) = 2(r mod s) + ⌊r/s⌋,

the cyclic left rotation of the (v+1)-bit word. Rotation preserves weight.

**Invariant I(t)** (for a time t ≥ 0, with A of size L and B of size N = n − L):
1. The card at position i of A carries the register (t + i) mod 2s.
2. The card at position i of B carries the register ((t + i) mod 2s) XOR s.
3. Let t = 2sk + r with 0 ≤ r < 2s. Then L = L0 − r if r ≤ s, and L = L0 − 2s + r if r ≥ s.

Here L0 is a fixed integer with

  (★) L0 ≡ 0 (mod 2s), n − L0 ≡ s (mod 2s), 2s ≤ L0 ≤ n − s.

Such an L0 exists exactly because m is odd and m ≥ 3. Take L0 = 2sc with 1 ≤ c ≤ (m−1)/2; then n − L0 = s(m − 2c) is an odd multiple of s.

**Cards.** Each card keeps a register, updated by ρ after every battle it takes part in. Values are assigned so that **a card of larger weight has a larger value**; ties within a weight class are broken arbitrarily. Weight is invariant under ρ, so this ordering never changes.

## 2. The invariant propagates

**Lemma 1.** If I(t) holds, then:
- the turn at time t is won by B when t mod 2s < s, and by A when t mod 2s ≥ s;
- after the turn, every card that just played carries the rotation of its old register;
- I(t+1) holds.

*Proof.* Write t mod 2s = j. A's top card has register j, and B's top card has register j XOR s. These differ only in the top bit, so their weights differ by exactly 1. The card with top bit 1 has the larger weight, hence the larger value, and wins.
- If j ≥ s, A's card has top bit 1, so A wins.
- If j < s, B's card has top bit 1, so B wins.

Every card that did not play moves up one place in its pile. A card now at position i was at position i+1 at time t, so it carries register (t + i + 1) mod 2s (XOR s for B). That is what I(t+1) requires.

*Case A wins* (j = s + r, 0 ≤ r < s). By part 3, L(t) = L0 − s + r ≡ s + r (mod 2s).
- B's card had register r. It lost, so its new register is ρ(r) = 2r.
- A's card had register s + r. It won, so its new register is ρ(s + r) = 2r + 1.
- They are appended to A at positions L − 1 and L, in that order. I(t+1) requires registers (t+1 + L−1) mod 2s = (t + L) mod 2s and (t + L + 1) mod 2s.
- Now t + L ≡ (s + r) + (s + r) ≡ 2r (mod 2s), which matches both cards.
- A's size becomes L + 1, consistent with part 3 as r increases by 1 within [s, 2s].

*Case B wins* (j = r, 0 ≤ r < s). B's size is N(t) = n − L0 + r.
- A's card had register r. It lost, so its new register is 2r.
- B's card had register r + s. It won, so its new register is 2r + 1.
- They are appended to B at positions N − 1 and N. I(t+1) requires ((t + N) mod 2s) XOR s and ((t + N + 1) mod 2s) XOR s.
- Now t + N ≡ r + (n − L0) + r ≡ 2r + s (mod 2s), using (★). So ((t+N) mod 2s) XOR s = 2r and ((t+N+1) mod 2s) XOR s = 2r + 1, which matches both cards.
- B's size becomes N + 1, consistent with part 3. ∎

**Corollary 2.** If a position satisfies I(t₀) for some t₀, the game never ends.

*Proof.* By Lemma 1 and induction, I(t) holds for all t ≥ t₀. Part 3 then bounds the piles: |A| ≥ L0 − s ≥ s ≥ 1 and |B| ≥ n − L0 ≥ s ≥ 1. ∎

**Positions satisfying I(t₀) exist.** Put t₀ = 0, A = L0 cards with registers 0, 1, …, (L0−1) mod 2s, and B = n − L0 cards with registers (i mod 2s) XOR s. Then number all n cards by increasing weight. (Values must be the numbers 1..n; any weight-monotone numbering works.)

## 3. Reaching an ordinary deal

A position is a deal when its piles have sizes ⌈n/2⌉ and ⌊n/2⌋. Every such ordered pair of piles comes from exactly one alternating deal. For odd n either player may hold the extra card, since swapping the players' roles maps endless games to endless games. Under I(t), A's size takes every value in [L0 − s, L0] as t varies, so we choose c, and if needed a few backward moves.

- **v = 0 (n odd).** Then s = 1, and L0 must be even with n − L0 odd. Take L0 to be whichever of (n±1)/2 is even. The position at t₀ = 0 is already a deal.

- **v ≥ 1, m ≡ 3 (mod 4).** Take c = (m+1)/4. A's sizes cover [s(2c−1), 2sc] = [s(m−1)/2, s(m+1)/2], which contains n/2 = sm/2. Play forward from t₀ = 0 until |A| = n/2. That position satisfies I and is a deal.

- **v ≥ 1, m ≡ 1 (mod 4), so m ≥ 5.** Take c = (m−1)/4 ≥ 1, so L0 = s(m−1)/2 = n/2 − s/2. At t₀ = 0, B's pile has n − L0 = n/2 + s/2 cards.
  - Look at the bottom s cards of B. Since N := n − L0 ≡ s (mod 2s), positions N−2−2j and N−1−2j (0 ≤ j < s/2) carry registers 2s−2−2j and 2s−1−2j. An even register e and e+1 have weights w and w+1, so the bottom s cards of B form s/2 increasing pairs.
  - Undo s/2 of B's wins. Each step takes the last two cards (x, y) of B, with x < y, and returns x to the top of A and y to the top of B.
  - One forward move from the resulting position reproduces the previous one: y beats x, and B appends (x, y).
  - After s/2 undo steps, the sizes are n/2 and n/2. This deal reaches the position at t₀ = 0 in s/2 moves, so it never ends.

In every case, an ordinary deal leads to a position satisfying I. By Corollary 2 it never ends, so a(n) > 0. ∎

## 4. Remarks

- **Where 2-adicity enters.** Condition (★) asks for L0 ≡ 0 and n − L0 ≡ s (mod 2s), i.e. n ≡ s (mod 2s). This means n/2^v is odd, which holds automatically. The pile bounds then need m ≥ 3. For n = 2^v (m = 1) the two requirements are incompatible, so this register family cannot produce endless games. Yet n = 128 has one (lefttosolve), so powers of 2 are not excluded in general.
- **Structure.** The family realizes the run structure "each player wins s = 2^v turns in a row, alternately". Each card's result sequence is its register's bit pattern, periodic with period v+1. In every battle the two registers agree in their last v bits and differ in the oldest bit. Random sampling showed this is the mechanism behind every "Spivey-type" endless game for n ≤ 22: the winner always has W as its result v+1 plays ago.
- **Machine check (only a check).** construct.py builds the deal of §3 for every non-power of 2 with 3 ≤ n ≤ 71. Each is an ordinary deal and enters a cycle. (n = 72 exceeded the simulation cap of 10^6 states; the proof does not need periodicity.)

Examples of endless deals produced (player 1 | player 2, top first):
- n = 6: (2, 3, 5) | (6, 1, 4)
- n = 10: (7, 1, 3, 4, 8) | (10, 5, 9, 2, 6)
- n = 12: (3, 6, 4, 7, 8, 11) | (10, 12, 1, 5, 2, 9)

## 5. Priority check (2026-12-13)

- Okwor's repo (OrygnsCode/endless-games-of-war): for the loser-first rule it only *counts* deals (cpu/loser_first.c, n ≤ 16). Its constructions (families/) are all for the winner-first rule (A400411).
- lefttosolve oeis-a400868: refuted via n = 128 only. The dossier says non-powers of 2 are not proved.
- No construction for loser-first non-powers of 2 was found anywhere.
