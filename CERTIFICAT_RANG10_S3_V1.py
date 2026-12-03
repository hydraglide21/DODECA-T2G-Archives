import json
import sympy as sp
from pathlib import Path
from hashlib import sha256

SOURCE = Path("DODECA_PATCH_S3_INTERSECTION_3D_V1.json")
SORTIE = Path("CERTIFICAT_RANG10_S3_V1.json")

assert SOURCE.is_file(), "Archive V1 absente"
assert not SORTIE.exists(), "Le certificat existe déjà : arrêt."

data = json.loads(SOURCE.read_text(encoding="utf-8"))

def matrice(obj):
    return sp.Matrix([
        [sp.Rational(x) for x in ligne]
        for ligne in obj["entries"]
    ])

D = matrice(data["patch_difference"]["D_faces"])
B = matrice(data["S3_action"]["invariant_basis"])
C = D * B

assert D.shape == (120, 39)
assert B.shape == (39, 13)
assert C.shape == (120, 13)

rang = C.rank()
assert rang == 10

_, colonnes = C.rref()
C10 = C[:, list(colonnes)]
_, lignes = C10.T.rref()

mineur = C.extract(list(lignes), list(colonnes))
determinant = mineur.det()

assert len(lignes) == 10
assert len(colonnes) == 10
assert determinant != 0

certificat = {
    "schema": "DODECA_CERTIFICAT_RANG10_S3_V1",
    "status": "EXACT_RANK10_CERTIFIED",
    "source_file": SOURCE.name,
    "source_sha256": sha256(SOURCE.read_bytes()).hexdigest(),
    "dimensions": {
        "D_faces": list(D.shape),
        "invariant_basis": list(B.shape),
        "restricted_matrix": list(C.shape)
    },
    "rank_exact": rang,
    "kernel_dimension": C.cols - rang,
    "minor": {
        "row_indices_1_based": [int(i) + 1 for i in lignes],
        "column_indices_1_based": [int(j) + 1 for j in colonnes],
        "determinant_exact": str(determinant),
        "nonzero": True
    }
}

SORTIE.write_text(
    json.dumps(certificat, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8"
)

print("CERTIFICAT CREE :", SORTIE.name)
print("RANG EXACT :", rang)
print("DIMENSION DU NOYAU :", C.cols - rang)
print("DETERMINANT NON NUL :", determinant != 0)
print("SHA256 SOURCE :", certificat["source_sha256"])
print("TAILLE CERTIFICAT :", SORTIE.stat().st_size)
0
0

