# Is Conjecture (Akbari et al.) true on small graphs?  |F(v)| = floor((d(v)-1)/2) at every vertex (adversarial lists).
# For a graph G: compute the set R of achievable out-degree vectors; the adversary wins iff it can choose F(v) of the
# allowed size hitting every vector in R.  Solved exactly by CP-SAT.
import itertools, random, sys
import networkx as nx
from ortools.sat.python import cp_model
def outvecs(G):
    E=list(G.edges()); n=G.number_of_nodes(); R=set()
    for bits in range(1<<len(E)):
        d=[0]*n
        for k,(u,v) in enumerate(E):
            if bits>>k&1: d[u]+=1
            else: d[v]+=1
        R.add(tuple(d))
    return R
def adversary_wins(G):
    n=G.number_of_nodes(); deg=[G.degree(v) for v in range(n)]; R=outvecs(G)
    m=cp_model.CpModel(); X={(v,a):m.NewBoolVar('') for v in range(n) for a in range(deg[v]+1)}
    for v in range(n): m.Add(sum(X[v,a] for a in range(deg[v]+1))==(deg[v]-1)//2)
    for r in R: m.AddBoolOr([X[v,r[v]] for v in range(n)])
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=60; st=s.Solve(m)
    if st==cp_model.OPTIMAL or st==cp_model.FEASIBLE:
        return {v:[a for a in range(deg[v]+1) if s.Value(X[v,a])] for v in range(n)}
    return None if st==cp_model.INFEASIBLE else 'UNKNOWN'
cnt=0; bad=0
graphs=[]
for n in range(4,11,2):
    for _ in range(12):
        try: graphs.append(('cubic',nx.random_regular_graph(3,n)))
        except: pass
graphs+= [('K4',nx.complete_graph(4)),('K6',nx.complete_graph(6)),('Petersen',nx.petersen_graph()),('K33',nx.complete_bipartite_graph(3,3)),('K35',nx.complete_bipartite_graph(3,5))]
random.seed(1)
for _ in range(120):
    n=random.randint(4,9); G=nx.gnp_random_graph(n,random.uniform(0.3,0.8))
    if nx.is_connected(G) and G.number_of_edges()<=17: graphs.append(('rand',G))
for name,G in graphs:
    G=nx.convert_node_labels_to_integers(G)
    if G.number_of_edges()>17: continue
    r=adversary_wins(G); cnt+=1
    if r: bad+=1; print('COUNTEREXAMPLE?',name,list(G.edges()),r)
print('graphs checked',cnt,'adversary wins',bad)
