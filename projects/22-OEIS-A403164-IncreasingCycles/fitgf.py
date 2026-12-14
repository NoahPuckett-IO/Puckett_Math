import sympy as sp
x = sp.symbols('x')
c1 = [0,0,0,1,2,6,12,28,54,115,218,447,844,1703,3222,6457]
c2 = [0,0,0,0,0,0,1,2,8,14,41,68,179,290,731,1172]
N = 16
s = sp.series(1/sp.sqrt(1-4*x**2), x, 0, N).removeO()
def fit(c, dP, dQ, pre):
    ps = sp.symbols('p0:%d' % (dP+1)); qs = sp.symbols('q0:%d' % (dQ+1))
    P = sum(ps[i]*x**i for i in range(dP+1)); Q = sum(qs[i]*x**i for i in range(dQ+1))
    lhs = sp.expand(pre * sum(c[i]*x**i for i in range(N)))
    rhs = sp.expand(P + Q*s)
    eqs = [sp.Eq(lhs.coeff(x, k), rhs.coeff(x, k)) for k in range(N - 0)]
    # only first N - deg(pre) coefficients of lhs are reliable
    sol = sp.solve(eqs[:N - sp.degree(pre, x)], ps + qs, dict=True)
    return sol
for name, c in (('c1', c1), ('c2', c2)):
    for pre in [(1-x)**2, (1-x)**2*(1+x), (1-x)**2*(1+x)**2, (1-x**2)**2, (1-x)**3]:
        sol = fit(c, 4, 4, pre)
        if sol:
            print(name, pre, sol[0]); break
    else: print(name, 'no fit')
