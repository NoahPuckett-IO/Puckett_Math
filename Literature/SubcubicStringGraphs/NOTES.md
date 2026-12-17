# Working notes on recognizing subcubic string graphs

*Noah Puckett · started 13 December 2026 · on an open question of Chudnovsky–Eppstein–Fischer (arXiv:2509.00278) and Mustață–Pergel (arXiv:2201.08498)*

**In one sentence.** Notes toward the complexity of recognizing string graphs of maximum degree 3, which is still open.

CEF Thm 7: G subcubic is a string graph <=> G has a matching M with G/M planar ("planarizing matching").
Known: NP-hard at degree 5 for planarizing matching (Eppstein blog sketch, NCL); string recognition NP-hard at degree 4 (per CEF).
Also related: bipartizing matching / (2,1)-colouring is NP-complete (Lima–Rautenbach–Souza–Szwarcfiter, arXiv 1710.07741).

## Observations (mine)
1. Rigid-frame decomposition. Let the frame R be a subdivision of a 3-connected planar graph. Make every frame vertex
   carry at most 1 extra edge, and attach the bridges at subdivision vertices. Then contracting a matching keeps R a
   subdivision of a 3-connected graph. A bridge whose attachments are not cofacial can never be fixed. A bridge can
   flip faces only if all its attachments lie on one frame path. Frame merges help only between consecutive attachment
   points of the same face. => the problem splits into independent single-path problems
   ("cycle + bridges, inside/outside, merges of consecutive attachment points").
2. CHORD-MERGE (cycle + path-chords of length >= 2): G/M planar <=> merge a matching of consecutive endpoints so that the
   overlap graph becomes bipartite (merged chords share an endpoint, so they no longer cross).
   Transitivity obstruction: three consecutive endpoints e,e+1,e+2 with c2 crossing c1 and c3 force c1 to cross c3.
   So two merges at one position are never both needed, and a naive NAE gadget fails.
   Suspect CHORD-MERGE (chords only) is polynomial. Hardness, if true, needs bridges with >= 3 attachments (claws).
3. CORRECTION to 2: chord-only instances DO give non-2SAT constraints (gadgets.py search).
   Minimal example: positions 0..7, chords A=(0,3), B=(1,4), C=(2,6) (+ D=(5,7), irrelevant). A, B, C pairwise cross.
   B–C can only merge via (1,2); A–C only via (2,3). Both use position 2, so A=B=C is impossible; A–B merges via
   (0,1)/(3,4) => the relation on (A,B,C) is exactly NAE. Claws also give NAE and other non-majority relations.
   (The transitivity argument in 2 only covered the case where the other endpoints all lie outside the block.)
4. Free crossing (one endpoint): chord a with endpoint p placed between the endpoints of consecutive chain chords
   (…2:b2, p:a, 3:b1…). a crosses both, and b1 != b2, so exactly one private merge is needed. Always possible.
5. OPEN STEP: wiring. Overlap structures behave "planarly" (bipartite circle graphs = fundamental graphs of planar
   graphs). Planar NAE-3SAT is in P, so hardness needs either a crossover gadget or 3-SAT-style clauses with constants.
   The cell under a chain junction has no room for the crossing wire to continue. Next: design a junction with
   room, or a crossover built from NAE plus merge-sharing; then compose and verify on random formulas.
6. Hand analysis, 2026-12-13 evening (no compute):
   - Tunnel (free crossing) works in general: at an endpoint e of chord b, put two consecutive wire chords
     a=[x',p] and a'=[w,z] with w,e,p consecutive (x',w in the cell left of e; p,z in the cell right of e). Both cross
     b and each other; a != a', so exactly one merge at e is needed, and one is always available.
     => wires can pass any chord endpoint for free (each endpoint once), so the WIRING is not the obstacle.
   - The real obstacle is the CLAUSE. Every merge conflict is a consecutive triple X,P,Y at p-1,p,p+1, and X x Y is
     forced to cross (transitivity). Allowing X=Y needs an X-Y merge, which forces F_X=p+2 or F_Y=p-2. Then X (or Y)
     is ENCLOSED: it crosses only the other two. Projecting the enclosed chord out leaves no constraint. So the NAE
     triangles found by search are not usable as clauses (their third terminal is unreachable).
   - Conjecture: CHORD-MERGE (cycle + chords) is polynomial (perhaps 2-SAT plus local matching). If so, hardness for
     subcubic string graphs needs claws (3-attachment bridges, whose centre can be "split" into an attachment) or
     non-rigid frames. Next idea: test whether claw splits escape the enclosure obstruction.
7. Claws (2026-12-13 late):
   - LEMMA (holds for any tree bridges, so chords and claws): consecutive positions p-1,p,p+1 hold bridges X,P,Y; X crosses P,
     resolvable by merge (p-1,p), and Y crosses P, resolvable by merge (p,p+1). Then X and Y cross.
     Proof: after moving p-1 to p, X lies in the closed region of P after p (if it lay in the region before p, it never
     crossed). So X's other points lie in the boundary arc (p, q] where q is P's next attachment, or at q+1 (merged
     into q). Likewise Y's other points lie in [q', p) or at q'-1. Then p+1 lies in the arc of X between p-1 and X's
     first point, while Y's other points lie in X's arc back to p-1. Different arcs, so X and Y cross.
   - So a merge conflict is a triangle, and the triangle needs X-Y resolvable too. With a single X-Y merge, one of X,Y
     is the chord (p-1,p+2) or (p-2,p+1): enclosed, crossing only the other two, and it projects away. (Claw X or Y
     fails the region check in route A/B.)
   - Consequence for chords only: feasible iff (overlap graph minus all consecutive-endpoint crossing pairs) is
     bipartite with fixed chords as constants. Each run constraint NAE(Ci,Ci+1,Ci+2) is implied by Ci != Ci+2, apart
     from enclosure triangles, whose enclosed chord is isolated. => POLYNOMIAL.
   - Claws (pairs needing 2 merges or one of several routes): probe.py + port2.py, 740 instances with 3 probe-accessible
     chord terminals, 0 relations that are non-2SAT and non-affine. Evidence the rigid-frame model stays polynomial.
   VERDICT: the rigid-frame, tree-bridge reduction route is provably blocked for chords and empirically blocked for claws.
   Hardness (if true) must come from non-rigid frames or bridges with cycles, whose internal contractions compete with
   attachment merges. Parked.
8. Non-tree bridges, twisted cycles (2026-12-13 evening), files twist.py, twist2.py, twistsearch.py, hex.py, hex2.py:
   - BUG NOTE: the gadgets.py conflict rule is wrong for trees sharing 2 points. The correct rule: trees A,B can share a
     page iff B lies in a closed gap of A. Example: claws {s1,s2,s3} and {s1,s4,s3} with order s1,s2,s4,s3 conflict.
     So the old claw "hits" may be partly spurious. The chord results are unaffected.
   - Twisted 4-cycle B (legs in order 1,2,4,3; cycle edges subdivided). networkx check (twist2.py): with legs
     subdivided, the only repairs are frame merges of consecutive legs (s1,s2)/(s4,s3). With legs unsubdivided, the
     repairs are two leg contractions, one of {s1,s2} and one of {s3,s4}.
   - Self-merge repairs cannot block a neighbour's merge: resolving X at slot s needs X to have points in BOTH gaps next
     to s, but a self-merge (s,s') needs the gap (s,s') to be empty.
   - A leg-contraction repair splits B into arc-pieces that are forced onto opposite pages. A chord straddling a
     contracted leg crosses both pieces and dies. Chords therefore only FORBID repairs, or read pi_k = the page of the
     piece holding leg k.
   - Exhaustive: k-cycle bridges, k = 5, 6, 7, every choice of 3 read legs, every boundary order. 11,368 feasible cases,
     0 relations that are both non-majority and non-affine (hex2.py). Twisted cycles give only 2-SAT/affine relations.
   CONJECTURE (now with real support): on a single-cycle frame (2 pages), planarizing-matching is polynomial for
   subcubic graphs with tree or cycle bridges. Hardness, if any, needs nested or non-rigid frames (3-connected
   components with flips). It is possible the true answer to the CEF question is POLYNOMIAL.
9. PROVED (2026-12-13): THEOREM_cycle_chords.md. G = cycle + chords of length >= 2 (Hamiltonian subcubic graph with
   non-cycle edges subdivided) is a string graph iff H = crossing graph minus adjacent crossing pairs is bipartite.
   Machine-checked with full matching enumeration (hamthm.py, hamthm2.py, hamthm3.py). Next frontier: unsubdivided
   chords (pinch and flip), e.g. cubic Moebius ladders r=5,6 are string but subdivided ones are not.
10. CUBIC CASE (chords = single edges), 2026-12-13 night. Files: pinch\*.py, pinchgad\*.py, verify_nae.py, pinchlook.py.
   - Cubic Moebius ladders r=5,6 are planarized by ONE chord contraction (a "pinch").
   - PINCH = FLIP (hand derivation, single pinch e=uv): C/e is a figure-8. Chords crossing e (S_e) must lie in the
     shared face O, where one lobe can be mirrored. This toggles cross/non-cross for exactly the pairs inside S_e.
     All other pairs are unchanged, and the pinched e acts like a virtual chord on the other page.
   - Laminar criterion (pinched chords pairwise non-crossing): Eff = crossing graph XOR (cliques on S_e, e in K),
     minus merged pairs, must be bipartite. The permissive version (any K) is UNSOUND. Counterexample N=20, chords
     (0,12),(8,16),(3,6),(2,10),(5,13),(4,15),(1,17),(9,11): it uses 3 pairwise-crossing pinches (theta frames);
     brute force says NOT planarizable.
   - Crossing pinches make theta frames (2 vertices, 4 paths): a 3-way rotation choice, which faces chords can use,
     etc. This is NOT modelled yet, and it is where hardness or extra freedom lives.
   - Gadget searches. Apparent NAE hits all used crossing pinches or probe-adjacent merges, which padding destroys
     (verify_nae.py: after padding, gadget+probes is no longer planarizable). With isolated probes and the laminar rule:
     98 gadgets, 0 hits.
   STATUS: cubic case open. Next: derive the exact theta-frame rule (2 crossing pinches), then redo the search with
   brute-force ground truth.
11. THETA RULE (two crossing pinches e=(u1,v1), f=(u2,v2), u1<u2<v1<v2), derived by hand:
   - C/{e,f} = vertices A,B joined by 4 paths P1..P4 (the C-arcs in order). An embedding is a rotation at A, given by
     which pair of paths is opposite: R13 / R12 / R14.
   - Face Fij exists iff i,j are rotation-adjacent. It is "toggled" (one path reversed) iff i,j are opposite in C's
     order (13 or 24).
   - Parity pages: R13 = {F12,F34 | F23,F41}; R12 = {F13,F24 | F32,F41}; R14 = {F12,F43 | F24,F31}.
   - R13 is exactly the unpinched situation (e,f as chords on opposite pages).
   - R12: chords of type 13 and 24 go on one page with ALL their mutual pairs toggled (13-13, 24-24, 13-24); types 12
     and 34 are forbidden; types 23 and 41 go on the other page, untoggled. R14 is symmetric (types 14 and 23 forbidden).
   - The laminar XOR formula predicts no toggle on pairs inside S_e and S_f; the truth is toggled. That explains why the
     permissive criterion is unsound.
   NEXT: general pinch frames C/K are 4-regular planar multigraphs with Eulerian walk C; the open problem reduces to
   choosing K, an embedding of C/K, and faces for chords. Find the exact rule for theta frames plus laminar pinches.
12. EDGE-TWIST REFORMULATION + PORT-BIT FRAMEWORK AT DEGREE 2 (2026-12-13 evening).
   - Whitehead form: contracting uv in a subcubic graph and re-embedding = re-pairing u's and v's outer neighbours
     (identity or one of 2 swaps). So G is string <=> some Whitehead moves on pairwise disjoint edges make G planar.
     On cycle edges this is a merge; on chord edges it is a pinch.
   - arXiv 2612.15782 framework (planar support, degree 4): gadgets with 3 two-terminal ports; bit = order of a port's
     two terminals on the disc boundary; planar 3-connected Q (Whitney) glues them, with negation available.
     Restricted to degree 2 (= subcubic string), the global problem is a planar Boolean CSP over port bits with the
     gadget state relations. With negation + constants + EQ3, Schaefer says: hardness via this route <=> some gadget
     relation is NOT majority-closed (OR2-type relations exist, so one non-bijunctive relation would suffice).
   - deg2gadgets.py / checkpaper.py: the state computation exactly reproduces the paper's EQ {000,111} and OR3 (7 states).
   - Degree-2 gadget menus (deg2menu\*.py, all 3-port gadgets with h hyperedges, minimal supports = path per hyperedge):
       h<=5: 33 relations, ALL are products of unary/binary constraints (2SAT and affine); no non-delta-matroid.
       h=6: 61 relations, all majority-closed (new: OR2 x free, size 6). The HEXAGON (6-cycle of hyperedges, one
            terminal each, ports = antipodal pairs) realizes EQ3 = {010,101}: the terminals pair up at shared vertices
            in one of two phases (= the two perfect matchings of C6). linkcheck.py certifies every forbidden state by
            a crossing linkage (Lemma 5.13 argument), so it is a genuine fan-out gadget.
     So, at degree 2, fan-out (EQ3) and OR2 exist; the missing piece is one ternary non-bijunctive relation
     (OR3, NAE3, 1-in-3, parity). None with h<=6.
13. KERNEL METHOD for degree-2 gadget relations (kernel.py).
   - A 3-port degree-2 gadget = subcubic F with 6 dangling terminal ends. Realizable orders = union over matchings M of
     disc-embeddability of F/M. Degree-2 vertices only make their edge non-contractible, so gadget = KERNEL (every node
     degree 3 counting terminal ends; cyclomatic c => h = 4 + 2c kernel nodes) + a set of contractible kernel edges.
   - Validated: the kernel method reproduces the brute-force menus exactly (c=0: 33 relations; c<=1: 61 relations, which
     also covers every h=7 gadget, since h=7 forces c<=1).
   - c=2 (h=8): 132 kernels (WL-hash classes; sampling saturated by sample 6k of 300k), 85 relations, ALL
     majority-closed. New relations have size 3 (e.g. x3=0 & not(x1&x2)): still conjunctions of 2-clauses.
   - Majority failure for 3 bits <=> some s is forbidden while all 3 single flips s^e_i are realizable ("OR3 pattern").
     Conjecture B: for degree-2 gadgets this never happens (flips of different ports can be realized together).
   - c=3 (h=10): 357 kernels within a 40-min budget (partial sample), 0 new relations: the menu stays at the SAME 85
     relations, all majority-closed. The menu appears saturated at 85.
   STATUS (2026-12-13): the subcubic problem is still open. Evidence: at degree 2, 3-port gadgets of cyclomatic <= 3
   give only bijunctive relations (plus EQ3 fan-out), so the 2612.15782 port-bit method cannot reach degree 2 without
   (i) gadgets with >= 4 independent cycles, or (ii) a genuinely different encoding. If Conjecture B holds for all
   gadgets, the port-bit route is dead at degree 2. That would point to a polynomial algorithm via a 2-SAT / planar-CSP
   structure, consistent with the proved cycle+subdivided-chord theorem (bipartite criterion).
   NEXT: prove Conjecture B (flip-combination lemma), or sweep 4-port gadgets (arity-4 relations).
14. SET ASIDE (2026-12-13, user call: "sunk cost"). Conjecture B is unproved. Partial tools: or3search.py (minimal-realizer
   OR3-pattern search using monotonicity of O(M) under contraction; Lemma P = a fixed contraction gives a subcube of
   states, checked as it runs). Observed: the 85-relation menu = all products of unary/binary relations plus EQ3 types.
