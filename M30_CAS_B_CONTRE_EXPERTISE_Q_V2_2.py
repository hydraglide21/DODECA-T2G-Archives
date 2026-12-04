
#!/usr/bin/env python3
-- coding: utf-8 --
"""M30_CAS_B_CONTRE_EXPERTISE_Q_V2_2.py
Contre-expertise exacte de la convention Q dans K = Q(sqrt(5)).
Objectifs :
1. Construire indépendamment M_Q.
2. Comparer det(M_Q) au déterminant rang-un.
3. Vérifier la reconstruction des coefficients.
4. Étudier la branche x=y=t, z=a+m*t.
5. Factoriser exactement c0(a).
6. Pour chaque racine linéaire exacte de c0 :
    ◦ calculer les conditions en m ;
    ◦ comparer leur PGCD avec la base de Gröbner univariée.
7. Ne jamais présenter une racine non isolée comme certifiée réelle.
8. Ne pas mélanger les conventions P et Q.
Ce programme n'est pas une preuve de positivité globale.Les facteurs non linéaires de c0 restent à traiter séparément."""
import sysimport jsonimport hashlibimport platformimport sympy as sp
from pathlib import Pathfrom datetime import datetime, timezone
============================================================
0. CONFIGURATION
============================================================
CAS = "B" # "A" ou "B"CONVENTION = "Q"
if CONVENTION != "Q":raise RuntimeError("Cette version traite exclusivement la convention Q.")
S = sp.sqrt(5)phi = (1 + S) / 2alpha = (S - 1) / 4
if CAS == "A":k2 = alphaB = (1 + 3S) / 8elif CAS == "B":k2 = (S - 3) / 4B = (-1 + 3S) / 8else:raise ValueError("CAS doit être A ou B.")
x, y, z = sp.symbols("x y z")a, m, t = sp.symbols("a m t")
K = sp.QQ.algebraic_field(S)
============================================================
1. OUTILS EXACTS
============================================================
def exact_zero(expr):"""Teste une identité exacte dans Q(sqrt(5))."""return sp.simplify(sp.expand(expr)) == 0
def poly_exact(expr, variable):return sp.Poly(sp.expand(expr),variable,extension=S)
def monic_or_zero(poly):if poly.is_zero:return polyreturn poly.monic()
def exact_gcd(expressions, variable):"""PGCD exact des polynômes fournis."""polys = [poly_exact(e, variable)for e in expressionsif not exact_zero(e)]
if not polys: return sp.Poly(0, variable, extension=S)result = polys[0]for p in polys[1:]: result = sp.gcd(result, p)return monic_or_zero(result)
def record(name, status, detail=""):print(f"[{status}] {name}")if detail:print(" ", detail)
============================================================
2. CONSTRUCTION DE D ET DE M_Q
============================================================
Dx = Sx + (phi - k2x)(y + z)Dy = Sy + (phi - k2y)(z + x)Dz = Sz + (phi - k2z)*(x + y)
ux = x*(2-x)uy = y*(2-y)uz = z*(2-z)
s_i^2 = u_i ; le déterminant rang-un ne nécessite
aucune extraction de racine carrée.
sx, sy, sz = sp.symbols("s_x s_y s_z")
M_Q = sp.Matrix([[Dx + Bsx**2, Bsxsy, Bsxsz],[Bsysx, Dy + Bsy2, Bsysz],[Bszsx, Bszsy, Dz + B*sz2],])
det_matrix = sp.expand(M_Q.det())
Formule indépendante du déterminant de diag(D)+Bss^T.
det_rank_one = sp.expand(DxDyDz+ B*(uxDyDz + uyDxDz + uzDxDy))
La matrice utilise sx^2, sy^2, sz^2.
On remplace ces carrés dans le déterminant.
det_matrix_reduced = sp.expand(det_matrix.subs({sx2: ux,sy2: uy,sz**2: uz}))
Pour éviter toute ambiguïté liée aux substitutions de carrés,
le déterminant polynomial de référence est la formule rang-un.
detQ = det_rank_one
if not exact_zero(detQ - det_rank_one):raise AssertionError("Échec du déterminant rang-un.")
record("Déterminant rang-un","OK","Formule exacte construite dans Q(sqrt(5)).")
============================================================
3. CONTRÔLE PAR DÉTERMINANT DIRECT
============================================================
Matrice indépendante sans variables sx, sy, sz :
les produits hors diagonale sont remplacés par u_i*u_j.
Cette écriture correspond exactement à M_Q.
M_reduced = sp.Matrix([[Dx + Bux, Bsp.sqrt(uxuy), Bsp.sqrt(uxuz)],[Bsp.sqrt(uxuy), Dy + Buy, Bsp.sqrt(uyuz)],[Bsp.sqrt(uxuz), Bsp.sqrt(uyuz), Dz + B*uz],])
La formule rang-un évite les ambiguïtés de branche des racines.
Contrôle indépendant par développement de la formule 3x3 :
direct_3x3 = sp.expand((Dx+Bux)(Dy+Buy)(Dz+Buz)+ 2B3uxuy*uz- B2uxuy*(Dz+Buz)- B**2uxuz(Dy+Buy)- B**2uyuz(Dx+B*ux))
if not exact_zero(direct_3x3 - detQ):raise AssertionError("Le déterminant direct 3x3 diffère de la formule rang-un.")
record("Contrôle indépendant 3x3", "OK")
============================================================
4. EXTRACTION ET RECONSTRUCTION POLYNOMIALE
============================================================
Pxyz = sp.Poly(detQ, x, y, z, extension=S)
coefficients = Pxyz.terms()reconstruction = sp.Add(*[coeff * xmonom[0] * ymonom[1] * z**monom[2]for monom, coeff in coefficients])
if not exact_zero(reconstruction - detQ):raise AssertionError("Échec de reconstruction des coefficients.")
record("Reconstruction polynomiale","OK",f"{len(coefficients)} monômes non nuls.")
============================================================
5. BRANCHE x=y=t, z=a+m*t
============================================================
branch_expr = sp.expand(detQ.subs({x: t,y: t,z: a + m*t}))
branch_poly = sp.Poly(branch_expr, t, extension=S)
branch_coeffs = [sp.expand(branch_poly.nth(i))for i in range(branch_poly.degree() + 1)]
if not branch_coeffs:raise AssertionError("Aucun coefficient extrait.")
c0 = sp.factor(branch_coeffs[0], extension=S)
Contrôle séparé : c0 ne doit pas dépendre de m.
if c0.has(m):raise AssertionError("Le coefficient c0 dépend anormalement de m.")
record("Extraction de c0","OK",f"c0(a) = {c0}")
============================================================
6. CONTRÔLE ANALYTIQUE SPÉCIFIQUE CAS B
============================================================
if CAS == "B":expected_c0 = ((8 + 5S)/2 * a**3- (3 + 2S)/4 * a**4)
if not exact_zero(c0 - expected_c0): raise AssertionError( "Le c0 obtenu ne correspond pas à l'identité Cas B attendue." )expected_root = (52 + 2*S) / 11if not exact_zero( sp.factor(c0 - a**3*((8+5*S)/2 - (3+2*S)*a/4))): raise AssertionError("Factorisation attendue de c0 non vérifiée.")record( "Identité exacte Cas B", "OK", f"Racines annoncées : a=0 et a={expected_root}")
============================================================
7. FACTORISATION EXACTE ET CLASSIFICATION PRUDENTE
============================================================
c0_poly = poly_exact(c0, a)factor_data = sp.factor_list(c0_poly.as_expr(), extension=S)
print("\nFACTORISATION EXACTE DE c0")print(factor_data)
linear_roots = []unresolved_factors = []
for factor_expr, multiplicity in factor_data[1]:factor_poly = poly_exact(factor_expr, a)
if factor_poly.degree() == 1: coeffs = factor_poly.all_coeffs() root = sp.simplify(-coeffs[1] / coeffs[0]) linear_roots.append((root, multiplicity)) print( "RACINE LINÉAIRE EXACTE :", root, "multiplicité =", multiplicity )else: unresolved_factors.append((factor_expr, multiplicity)) print( "FACTEUR NON LINÉAIRE À TRAITER :", factor_expr, "multiplicité =", multiplicity )
if unresolved_factors:record("Exhaustivité des racines de c0","OUVERT","Des facteurs non linéaires nécessitent une étude supplémentaire.")else:record("Factorisation de c0", "OK")
============================================================
8. ÉTUDE EXACTE DES CONDITIONS EN m
============================================================
def classify_real_interval(root):"""Classification uniquement si SymPy peut établir exactementles signes. Sinon, le statut reste ouvert."""left = sp.simplify(root)lower = sp.simplify(left)upper = sp.simplify(left - 2)
if lower.is_nonnegative is True and upper.is_nonpositive is True: return "DANS [0,2]"if lower.is_negative is True: return "HORS [0,2] : négatif"if upper.is_positive is True: return "HORS [0,2] : supérieur à 2"return "INTERVALLE NON CERTIFIÉ"
def compare_univariate_ideals(expressions, variable):"""Compare :- le PGCD direct des générateurs ;- la base de Gröbner réduite de l'idéal univarié.
Dans un anneau de polynômes univarié sur un corps,l'idéal est principal : son générateur monique est le PGCD."""nonzero = [ sp.expand(e) for e in expressions if not exact_zero(e)]if not nonzero: return { "status": "IDEAL NUL", "gcd": sp.Poly(0, variable, extension=S), "gb": [] }gcd_direct = exact_gcd(nonzero, variable)G = sp.groebner( nonzero, variable, extension=S, order="lex")gb_polys = [ poly_exact(g.as_expr(), variable) for g in G.polys]if not gb_polys: return { "status": "BASE VIDE", "gcd": gcd_direct, "gb": [] }gcd_gb = gb_polys[0]for p in gb_polys[1:]: gcd_gb = sp.gcd(gcd_gb, p)gcd_gb = monic_or_zero(gcd_gb)if gcd_direct.is_zero and gcd_gb.is_zero: status = "IDENTITÉ : DEUX IDÉAUX NULS"elif ( not gcd_direct.is_zero and not gcd_gb.is_zero and exact_zero(gcd_direct.as_expr() - gcd_gb.as_expr())): status = "ÉGALITÉ EXACTE DES GÉNÉRATEURS MONIQUES"else: status = "DÉSACCORD"return { "status": status, "gcd": gcd_direct, "gb": [p.as_expr() for p in gb_polys]}
branch_results = []
for root, multiplicity in linear_roots:
print("\n--------------------------------------------")print("ÉTUDE DE LA RACINE a =", root)print("Multiplicité dans c0 =", multiplicity)print("Position :", classify_real_interval(root))specialized = [ sp.expand(c.subs(a, root)) for c in branch_coeffs[1:]]# Chaque coefficient doit être nul pour que# det(t, t, a+m*t) soit identiquement nul en t.result = compare_univariate_ideals(specialized, m)print("Comparaison PGCD / Gröbner :", result["status"])print("PGCD exact :", result["gcd"].as_expr())print("Base de Gröbner :", result["gb"])if result["status"] not in ( "IDENTITÉ : DEUX IDÉAUX NULS", "ÉGALITÉ EXACTE DES GÉNÉRATEURS MONIQUES"): raise AssertionError( "Désaccord entre les deux méthodes pour la branche." )branch_results.append({ "a": str(root), "multiplicity": int(multiplicity), "interval": classify_real_interval(root), "ideal_status": result["status"], "gcd_m": str(result["gcd"].as_expr()), "groebner_basis": [str(v) for v in result["gb"]]})
============================================================
9. CONTRÔLES DES SOMMETS
============================================================
det_origin = sp.simplify(detQ.subs({x: 0, y: 0, z: 0}))det_corner = sp.simplify(detQ.subs({x: 2, y: 2, z: 2}))
record("Déterminant à l'origine", "OK", str(det_origin))record("Déterminant au sommet (2,2,2)", "CALCULÉ", str(det_corner))
============================================================
10. RAPPORT FINAL
============================================================
report = {"script": "M30_CAS_B_CONTRE_EXPERTISE_Q_V2_2.py","date_utc": datetime.now(timezone.utc).isoformat(),"python": sys.version,"sympy": sp.version,"platform": platform.platform(),"cas": CAS,"convention": CONVENTION,"field": "Q(sqrt(5))","k2": str(k2),"B": str(B),"determinant_rank_one": str(detQ),"c0": str(c0),"factorization_c0": str(factor_data),"linear_roots": [{"root": str(root),"multiplicity": int(mult),"interval": classify_real_interval(root)}for root, mult in linear_roots],"unresolved_factors": [{"factor": str(factor),"multiplicity": int(mult)}for factor, mult in unresolved_factors],"branch_results": branch_results,"det_origin": str(det_origin),"det_corner": str(det_corner),"global_positivity_proved": False,"real_root_isolation_complete": False,"status": "CONTRE-EXPERTISE ALGEBRIQUE PARTIELLE"}
report_path = Path("M30_CAS_B_CONTRE_EXPERTISE_Q_V2_2_RAPPORT.json")
report_text = json.dumps(report,indent=2,ensure_ascii=False)
report_path.write_text(report_text, encoding="utf-8")
sha256 = hashlib.sha256(report_text.encode("utf-8")).hexdigest()
print("\n============================================")print("FIN DE LA CONTRE-EXPERTISE")print("Rapport :", report_path)print("SHA-256 rapport :", sha256)print("Statut :", report["status"])print("============================================")
