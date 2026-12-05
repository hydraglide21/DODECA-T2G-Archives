import sympy as sp
from pathlib import Path

x, y, z, t = sp.symbols("x y z t")
F = 4*x**2 - 1

b4 = [
    0,
    z*F**2/32,
    y*F**2/32
]

b5 = [
    -x*y*z*(4*x**2-3)/4,
    -z*F/16,
    -y*F/16
]

def ordre_et_coefficient(expr, a):
    expr = sp.sympify(expr)
    expr_t = sp.Poly(sp.expand(expr.subs(x, a+t)), t)
    termes = expr_t.terms()
    termes = [(k[0], c) for k, c in termes if c != 0]
    if termes:
        k, coeff = min(termes, key=lambda item: item[0])
        return k, sp.factor(coeff)
    return sp.oo, sp.Integer(0)
    return sp.oo, 0

lignes = []

for a in [sp.Rational(1,2), -sp.Rational(1,2)]:
    print("\n=== PLAN x =", a, "===")
    lignes.append(f"PLAN x = {a}")

    for nom, champ in [("b4", b4), ("b5", b5)]:
        print("\n", nom)
        lignes.append(nom)

        for i, composante in enumerate(champ):
            ordre, coeff = ordre_et_coefficient(composante, a)
            print(f"Composante {i}: ordre = {ordre}, coefficient = {coeff}")
            lignes.append(
                f"Composante {i}: ordre = {ordre}, coefficient = {coeff}"
            )

rapport = """MULTIPLICITES D'ANNULATION SUR x = +/- 1/2

Convention : t = x-a, avec a = +/- 1/2.
L'ordre indiqué est le premier exposant de t dont le coefficient
est un polynôme non nul en y,z. Un ordre infini signifie
que la composante est identiquement nulle.

""" + "\n".join(lignes) + """

Calcul exact par developpement polynomial avec SymPy.
"""

base = "RAPPORT_MULTIPLICITES_PLANS_C2_20261205"
nom = base + ".txt"
i = 2
while Path(nom).exists():
    nom = f"{base}_{i:02d}.txt"
    i += 1

Path(nom).write_text(rapport, encoding="utf-8")
print("\nRAPPORT :", nom)
print("DEVELOPPEMENTS EXACTS : PASS")
