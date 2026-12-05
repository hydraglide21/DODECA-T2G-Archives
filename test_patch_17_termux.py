from pathlib import Path
from datetime import datetime, timezone
from urllib.request import urlopen
import hashlib
import sympy as sp

BASE = (
    "https://raw.githubusercontent.com/"
    "hydraglide21/DODECA-T2G-Archives./main/"
)
BASIS_FILE = Path("bases_cubiques_Eg_T2g_exactes.txt")

# Lecture ou téléchargement en mémoire : aucun écrasement.
if BASIS_FILE.exists():
    BASIS = BASIS_FILE.read_text(encoding="utf-8")
else:
    BASIS = urlopen(BASE + BASIS_FILE.name, timeout=30).read().decode("utf-8")

print("Python/SymPy :", sp.__version__)
print("SHA256 base :", hashlib.sha256(BASIS.encode()).hexdigest())

x, y, z = sp.symbols("x y z")
xyz = (x, y, z)
r2 = x*x + y*y + z*z
q = sp.Rational

def parse_basis(label):
    import re
    m = re.search(
        r"=== " + re.escape(label) + r" ===\n(.*?)(?=\n=== |\Z)",
        BASIS, re.S
    )
    if not m:
        raise ValueError("Base absente : " + label)
    out = []
    for line in m.group(1).splitlines():
        a = re.match(r"\d+\. \((.*)\)$", line.strip())
        if a:
            out.append(tuple(
                sp.sympify(v, locals={"x": x, "y": y, "z": z})
                for v in a.group(1).split(", ")
            ))
    return out

def lift(p):
    n = sp.Poly(p, x, y, z).total_degree()
    return tuple(sp.expand(a*p/(n+3)) for a in xyz)

E = (
    parse_basis("Eg, degré 1, dimension 2")
    + parse_basis("Eg, degré 3, dimension 4")
    + parse_basis("Eg, degré 5, dimension 8")
)
T = (
    parse_basis("T2g, degré 1, dimension 3")
    + parse_basis("T2g, degré 3, dimension 9")
    + parse_basis("T2g, degré 5, dimension 18")
)

pE = [
    x**2-y**2, x**2+y**2-2*z**2,
    r2*(x**2-y**2), r2*(x**2+y**2-2*z**2),
    x**4-y**4, x**4+y**4-2*z**4
]
pT = [
    x*y, y*z, z*x,
    r2*x*y, r2*y*z, r2*z*x,
    x*y*(x**2+y**2-2*z**2),
    y*z*(y**2+z**2-2*x**2),
    z*x*(z**2+x**2-2*y**2)
]
E += [lift(p) for p in pE]
T += [lift(p) for p in pT]
assert (len(E), len(T)) == (20, 39)

def strain(U):
    return [
        [
            sp.diff(U[i], xyz[j]) + sp.diff(U[j], xyz[i])
            for j in range(3)
        ]
        for i in range(3)
    ]

SE = [strain(U) for U in E]
ST = [strain(U) for U in T]

MON = [(i, j) for i in range(5) for j in range(5)]

def moment(n, a, b):
    return sp.factor((b**(n+1)-a**(n+1))/sp.Integer(n+1))

def face_channels(normal, side, bounds):
    tang = [j for j in range(3) if j != normal]
    (a0, a1), (b0, b1) = bounds
    u, v = xyz[tang[0]], xyz[tang[1]]

    W = sp.Matrix(25, 25, lambda i, j:
        moment(MON[i][0]+MON[j][0], a0, a1)
        * moment(MON[i][1]+MON[j][1], b0, b1)
    )

    groups = {
        "tangential": [
            (tang[0], tang[0], 1),
            (tang[1], tang[1], 1),
            (tang[0], tang[1], 2)
        ],
        "normal_tangent": [
            (normal, tang[0], 2),
            (normal, tang[1], 2)
        ],
        "normal": [(normal, normal, 1)]
    }

    result = {}
    subs = {xyz[normal]: side}

    for name, terms in groups.items():
        XX = sp.zeros(20, 39)

        for i, j, weight in terms:
            CE = sp.zeros(25, 20)
            CT = sp.zeros(25, 39)

            for c in range(20):
                poly = sp.Poly(
                    sp.expand(SE[c][i][j].subs(subs)), u, v
                )
                for k, (a, b) in enumerate(MON):
                    CE[k, c] = poly.coeff_monomial(u**a*v**b)

            for c in range(39):
                poly = sp.Poly(
                    sp.expand(ST[c][i][j].subs(subs)), u, v
                )
                for k, (a, b) in enumerate(MON):
                    CT[k, c] = poly.coeff_monomial(u**a*v**b)

            XX += 4*weight*(CE.T*W*CT)

        result[name] = XX

    return result

def opposite_faces(bounds):
    out = {
        name: sp.zeros(20, 39)
        for name in ("tangential", "normal_tangent", "normal")
    }
    for side in (q(-1, 2), q(1, 2)):
        part = face_channels(0, side, bounds)
        for name in out:
            out[name] += part[name]
    return out

# Domaines archivés.
A  = ((q(-1,2), q(-1,3)), (q(1,3), q(1,2)))
Ap = ((q(1,3), q(1,2)), (q(-1,2), q(-1,3)))

B  = ((q(-1,3), q(1,7)), (q(1,7), q(1,3)))
Bp = ((q(1,7), q(1,3)), (q(-1,3), q(1,7)))

# Construction de D_total sur la face négative :
# empilement des différences A - A' des trois canaux.
minus_A  = face_channels(0, q(-1,2), A)
minus_Ap = face_channels(0, q(-1,2), Ap)

D = sp.Matrix.vstack(*[
    minus_A[name] - minus_Ap[name]
    for name in ("tangential", "normal_tangent", "normal")
])

print("\n=== NOYAU DES DIFFÉRENCES ===")
print("Dimension D :", D.shape)
print("Rang D :", D.rank())

N_diff = D.nullspace()
print("Dimension noyau :", len(N_diff))
assert len(N_diff) == 17, "Noyau différent de la référence"

indices = [4, 5, 6, 16]
expected = [
    [0, 3, 12],
    [0, 1, 3, 4, 5, 6, 13, 14, 15, 16],
    [1, 6, 17],
    [0, 1, 3, 4, 5, 6, 9, 11, 14, 15, 21, 22,
     23, 26, 28, 29, 30, 32, 33, 35, 36, 38]
]

supports = [
    [i for i, v in enumerate(N_diff[k]) if v != 0]
    for k in indices
]
print("Supports :", supports)
assert supports == expected, "La base ne correspond pas au relevé archivé"

# Vérification de référence A et A'.
XA = opposite_faces(A)
XAp = opposite_faces(Ap)
zero = sp.zeros(20, 1)

print("\n=== CONTRÔLE DE RÉFÉRENCE A / A' ===")
for k in indices:
    w = N_diff[k]
    checks = [
        XA[name]*w == zero and XAp[name]*w == zero
        for name in XA
    ]
    print("N_diff[%d] :" % k, checks)
    assert all(checks), "Le contrôle historique A/A' échoue"

print("A / A' : PASS")

# Test du patch B et de son image B'.
XB = opposite_faces(B)
XBp = opposite_faces(Bp)

print("\n=== TEST PATCH B ===")
for k in indices:
    w = N_diff[k]
    print("\nN_diff[%d]" % k)
    for name in XB:
        rb = XB[name]*w
        rbp = XBp[name]*w
        nb = sum(v != 0 for v in rb)
        nbp = sum(v != 0 for v in rbp)
        print(
            name,
            "| B :", "NUL" if nb == 0 else "NON NUL",
            "(%d/20)" % nb,
            "| B' :", "NUL" if nbp == 0 else "NON NUL",
            "(%d/20)" % nbp
        )


# ============================================================
# EXTENSION : TEST DES 17 VECTEURS SUR A, A', B, B'
# ============================================================

from datetime import datetime

channels = ("tangential", "normal_tangent", "normal")
patches = (
    ("A", XA),
    ("A'", XAp),
    ("B", XB),
    ("B'", XBp),
)

assert len(N_diff) == 17

# Empilement des 12 matrices : 4 patches x 3 canaux.
C_parts = [
    matrices[name]
    for _, matrices in patches
    for name in channels
]
C = sp.Matrix.vstack(*C_parts)

# Base des 17 vecteurs du noyau des différences.
Nmat = sp.Matrix.hstack(*N_diff)

assert C.shape == (240, 39)
assert Nmat.shape == (39, 17)

CN = C * Nmat
rank_C = C.rank()
rank_CN = CN.rank()

dim_noyau_total = 39 - rank_C
dim_intersection = 17 - rank_CN

print("\n=== TEST COMPLET DES 17 VECTEURS ===")
print("Matrice C :", C.shape)
print("Rang exact de C :", rank_C)
print("Dimension du noyau commun dans l'espace de 39 dimensions :",
      dim_noyau_total)
print("Rang de C*Nmat :", rank_CN)
print("Dimension de N_diff intersecté avec le noyau commun :",
      dim_intersection)

rapport = []
rapport.append("TEST COMPLET DES 17 VECTEURS — CALCUL EXACT")
rapport.append("Nombre de vecteurs : 17")
rapport.append("Matrice C : " + str(C.shape))
rapport.append("Rang exact de C : " + str(rank_C))
rapport.append("Dimension du noyau commun total : " +
               str(dim_noyau_total))
rapport.append("Rang de C*Nmat : " + str(rank_CN))
rapport.append("Dimension de l'intersection avec N_diff : " +
               str(dim_intersection))
rapport.append("")
rapport.append("Détail des 17 vecteurs :")

for k, w in enumerate(N_diff):
    resultats = []
    tout_nul = True

    for patch_name, matrices in patches:
        for channel in channels:
            image = matrices[channel] * w
            nnz = sum(1 for value in image if value != 0)
            resultats.append(nnz)
            if nnz != 0:
                tout_nul = False

    statut = "NUL SUR LES 12 BLOCS" if tout_nul else "NON NUL"
    ligne = "N_diff[%d] : %s | nnz par bloc : %s" % (
        k, statut, resultats
    )
    print(ligne)
    rapport.append(ligne)

rapport.append("")
rapport.append(
    "Ordre des 12 blocs : A, A', B, B' ; "
    "pour chaque patch : tangential, normal_tangent, normal."
)
rapport.append(
    "Calculs effectués dans SymPy sur les matrices rationnelles exactes."
)

nom = "RAPPORT_TEST_PATCH_17_" + datetime.now().strftime(
    "%Y%m%d_%H%M%S"
) + ".txt"

with Path(nom).open("x", encoding="utf-8") as f:
    f.write("\n".join(rapport) + "\n")

print("\nNOUVEAU RAPPORT :", nom)
print("FIN DU TEST DES 17 VECTEURS")
# ============================================================

# Rapport nouveau, sans écrasement.
lines = [
    "TEST PATCH B — CALCUL EXACT SYMPY",
    "Date UTC : " + datetime.now(timezone.utc).isoformat(),
    "Python/SymPy : calcul exact rationnel",
    "D.shape = " + str(D.shape),
    "rang(D) = " + str(D.rank()),
    "dim(kernel) = " + str(len(N_diff)),
    "supports = " + repr(supports),
    "A/A' = PASS"
]
for k in indices:
    w = N_diff[k]
    lines.append("\nN_diff[%d]" % k)
    for name in XB:
        nb = sum(v != 0 for v in XB[name]*w)
        nbp = sum(v != 0 for v in XBp[name]*w)
        lines.append(
            "%s : B nnz=%d/20 ; B' nnz=%d/20"
            % (name, nb, nbp)
        )

report = Path(
    "RAPPORT_TEST_PATCH_B_" +
    datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S") +
    ".txt"
)
with report.open("x", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print("\nRAPPORT :", report)
print("FIN — calculs rationnels exacts")
