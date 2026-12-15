# deficit of digit sets A_t = {sum e_i 4^i : e_i in E}, for several digit sets E ⊆ {0,1,2,3}
import itertools
def D(A,h=0):
    W=set(4*a-b for a in A for b in A)
    return 4*len(A)+sum(a<h for a in A)-sum(w>-h for w in W)
for E in [(0,1),(0,3),(0,1,2),(0,1,3),(0,2,3),(0,1,2,3)]:
    row=[]
    for t in range(1,8):
        A=sorted(set(sum(e*4**i for i,e in enumerate(es)) for es in itertools.product(E,repeat=t)))
        if len(A)>5000: break
        row.append(D(A))
    print(E,row)
