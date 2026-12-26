# Star decompositions of complete multipartite graphs: solved

*Noah Puckett · December 2026 · Question (i) of arXiv:2611.24973*

**In one sentence.** Yes, σ(G) ≥ k² suffices for every k ≥ 3, and k² is sharp.

**Problem.** J. Lee, Question (i) of [arXiv:2611.24973](https://arxiv.org/abs/2611.24973): does every complete multipartite graph G with σ(G) = min_{uv∈E}(d(u)+d(v)) ≥ k² decompose into copies of K₁,ₖ and K₁,ₖ₊₁?

**Result.** Yes, for every k ≥ 3, and k² is sharp. Lee proved k = 3, and K_{k²−k−1,k−2,1} shows sharpness.

**Proof.** [PROOF.md](PROOF.md), and the paper [papers/star-decomposition](../../papers/star-decomposition). The cases 4 ≤ k ≤ 8 leave 21,827 graphs, each checked by two independent CP-SAT runs (cpsat_all_v3.py). Sent to Lee on 2 Dec 2026; his corrections of 3 Dec are included.

**Independent proofs.**
- J. Lee proved the same theorem independently in [version 3 of the paper](https://arxiv.org/abs/2611.24973v3) (23 December 2026). That proof needs no enumeration for k ≥ 7.
- H. Ma and W. Zhang, [The sharp degree sum for star decompositions of complete multipartite graphs](https://doi.org/10.5281/zenodo.25496300) (21 December 2026), also prove it for k ≥ 4, and they classify every graph with σ(G) = k² − 1 that has no decomposition.
