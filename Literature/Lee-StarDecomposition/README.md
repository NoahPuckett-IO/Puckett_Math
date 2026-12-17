# Star decompositions of complete multipartite graphs: solved

*Noah Puckett · December 2026 · Question (i) of arXiv:2611.24973*

**In one sentence.** Yes, σ(G) ≥ k² suffices for every k ≥ 3, and k² is sharp.

**Problem.** J. Lee, Question (i) of [arXiv:2611.24973](https://arxiv.org/abs/2611.24973): does every complete multipartite graph G with σ(G) = min_{uv∈E}(d(u)+d(v)) ≥ k² decompose into copies of K₁,ₖ and K₁,ₖ₊₁?

**Result.** Yes, for every k ≥ 3, and k² is sharp. Lee proved k = 3, and K_{k²−k−1,k−2,1} shows sharpness.

**Proof.** [PROOF.md](PROOF.md), and the paper [papers/star-decomposition](../../papers/star-decomposition). The cases 4 ≤ k ≤ 8 leave 21,827 graphs, each checked by two independent CP-SAT runs (cpsat_all_v3.py). Sent to Lee on 2 Dec 2026; his corrections of 3 Dec are included.
