import sympy as sp
import hashlib
from pathlib import Path

u = sp.symbols("u")

Q = (
    1234454371292160*u**4
    - 1882806196121856*u**3
    + 945266978639088*u**2
    - 223767241888680*u
    + 19005907933145
)

intervalles = [
    (
        sp.Rational(1715712679, 10**10),
        sp.Rational(1715712680, 10**10)
    ),
    (
        sp.Rational(8503768248, 10**10),
        sp.Rational(8503768249, 10**10)
    )
]

assert sp.Poly(Q, u).count_roots(0, sp.oo) == 2

for a, b in intervalles:
    assert a < b
    assert sp.Poly(Q, u).count_roots(a, b) == 1

print("CERTIFICAT : EXACT")
print("Racines positives :", 2)

for i, (a, b) in enumerate(intervalles, 1):
    print("\nRACINE", i)
    print("Intervalle u :", a, b)
    print("Nombre exact :", sp.Poly(Q, u).count_roots(a, b))
    print("Intervalle R :", sp.sqrt(a), sp.sqrt(b))

print("\nPOLYNOME :", Q)
print("STATUT : EXACT_ROOT_ISOLATION_PASS")