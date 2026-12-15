# Delta-matroid test for a Boolean relation R subset of {0,1}^n:
# for all x,y in R and i with x_i != y_i there is j with x_i!=y_i... (symmetric exchange):
#   exists j with x_j != y_j such that x XOR e_i XOR e_j in R   (j may equal i, meaning x XOR e_i in R).
# Even: all tuples have the same parity.
import pickle, sys, itertools
def flip(x, *ks):
    x = list(x)
    for k in set(ks) if len(set(ks)) == len(ks) else ks:
        x[k] ^= 1
    return tuple(x)
def is_dmat(R):
    R = set(R)
    for x in R:
        for y in R:
            for i in range(len(x)):
                if x[i] == y[i]: continue
                ok = False
                for j in range(len(x)):
                    if x[j] == y[j]: continue
                    z = list(x); z[i] ^= 1
                    if j != i: z[j] ^= 1
                    if tuple(z) in R: ok = True; break
                if not ok: return False
    return True
def is_even(R): return len({sum(t) % 2 for t in R}) == 1
if __name__ == "__main__":
    menu = pickle.load(open(sys.argv[1], 'rb'))
    nd = [s for s in menu if not is_dmat(s)]
    ev = [s for s in menu if is_dmat(s) and is_even(s)]
    print("relations", len(menu), " NOT delta-matroid:", len(nd), " even delta-matroids:", len(ev))
    for s in nd[:6]: print("  non-dmat:", sorted(''.join(map(str, t)) for t in s), menu[s])
