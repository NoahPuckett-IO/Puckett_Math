import sys
def Pi(A,h): return sum(1 for w in set(4*a-b for a in A for b in A) if w>-h)
def D(A,h): return 4*len(A)+sum(a<h for a in A)-Pi(A,h)
for A in ([0,4,8,12,16,17,18],[0,3,7,11,15,16,17,18],[0,2,5,8,10,13,14,15,16,17,18],[0,3,6,10,14,15,16,17,18],[0,1,2,4,5,6,8,9,10,11,12,13,14,15,16,17,18]):
    for h in (0,3,8):
        dA=D(A,h); row=[]
        for i in range(1,len(A)):
            L=A[:i]; row.append(dA-D(L,h))
        print(h,'D=',dA,'delta per cut i=1..:',row, A)
