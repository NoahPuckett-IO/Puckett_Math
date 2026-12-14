import sympy as sp
x = sp.symbols('x', positive=True)
r = sp.sqrt(1 - 4 * x**2)
s = 1 / r
C = (1 - r) / (2 * x**2)                      # Catalan gf at y = x^2
I = s + (s - 1) / (2 * x)                     # 123-avoiding involutions (Simion-Schmidt)
S1 = x**3 / (1 - x)**2 * (2 * C / (1 - x**2 * C / (1 - x)) - C)
S2 = x**6 * C**3 / ((1 - x)**2 * r)
G = I + S1 + S2
conj = ((1 + 3*x - 2*x**2 - 7*x**3) / r - (1 + x + 2*x**2 - 3*x**3)) / (2 * x * (1 - x)**2)
d = sp.simplify(sp.radsimp(sp.together(G - conj)))
print('G - conj simplifies to:', d)
# independent numeric check at several points and series check
for t in [sp.Rational(1, 7), sp.Rational(1, 5), sp.Rational(3, 10)]:
    print(t, sp.N((G - conj).subs(x, t), 30))
print(sp.series(G, x, 0, 16))
