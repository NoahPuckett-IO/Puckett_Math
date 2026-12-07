# Exact generator of DOWs (as matchings on 2n points) with PI <= 2: insert a bundle X (size k, parallel or nested,
# two contiguous blocks) into a single bundle Y (size m = n-k, parallel or nested) at gaps g1 <= g2 of Y's 2m-word.
import sys
def bundle(m,shape):   # word of length 2m, chords labelled 0..m-1
    L=list(range(m)); R=list(range(m)) if shape=='p' else list(range(m-1,-1,-1)); return L+R
def canon(word):       # relabel by first occurrence -> canonical matching representative
    mp={}; out=[]
    for c in word:
        if c not in mp: mp[c]=len(mp)
        out.append(mp[c])
    return tuple(out)
def pi_le2(n):
    one={canon(bundle(n,'p')),canon(bundle(n,'n'))}
    S=set()
    for k in range(1,n):
        m=n-k
        for ys in ('p','n'):
            Y=bundle(m,ys)
            for xs in ('p','n'):
                X=[c+m for c in bundle(k,xs)]; X1,X2=X[:k],X[k:]
                for g1 in range(2*m+1):
                    for g2 in range(g1,2*m+1):
                        w=Y[:g1]+X1+Y[g1:g2]+X2+Y[g2:]
                        S.add(canon(w))
    return S-one, one
if __name__=='__main__':
    for n in range(2,int(sys.argv[1])+1):
        S,one=pi_le2(n)
        f=(7*n**3-18*n**2-7*n+30)/3
        print(n,len(S),f)
