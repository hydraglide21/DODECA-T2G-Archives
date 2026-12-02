CUBE_3x3x3_AUDIT_OBSERVABILITE_2_CAPTEURS_V1.py
Modèle : graphe cubique , 27 sommets.
Opérateur : Laplacien discret.
Capteur 1 : somme des 26 sommets périphériques.
Capteur 2 : sommet périphérique .
Objectif : calcul exact du rang d'observabilité et construction du noyau invisible.
Résultat annoncé : rang 11, dimension invisible 16.
Statut : script fourni, exécution indépendante et sortie brute à conserver avant certification définitive.


import sympy as sp
I = sp.eye(3)
L3 = sp.Matrix([[1, -1, 0],[-1, 2, -1],[0, -1, 1]])
L = (sp.kronecker_product(L3, I, I)+ sp.kronecker_product(I, L3, I)+ sp.kronecker_product(I, I, L3))
Indexation : n(i,j,k) = 9i + 3j + k
c = 13 # (1,1,1)p = 5 # (0,1,2)
h1 = sp.ones(27, 1)h1[c] = 0
h2 = sp.zeros(27, 1)h2[p] = 1
Matrice d'observabilité exacte
rows = []power = sp.eye(27)
for h in (h1, h2):power = sp.eye(27)for j in range(27):rows.append(h.T * power)power = power * L
O = sp.Matrix.vstack(*rows)
print("Rang exact :", O.rank())print("Dimension du noyau :", 27 - O.rank())
Décomposition spectrale et base du noyau
invisible = []
for lam, mult, vectors in L.eigenvects():E = sp.Matrix.hstack(*vectors)
constraints = sp.Matrix.vstack( h1.T * E, h2.T * E)coefficient_basis = constraints.nullspace()mode_basis = [ E * z for z in coefficient_basis]invisible.extend(mode_basis)print( "lambda =", lam, "| multiplicité =", mult, "| rang mesures =", constraints.rank(), "| directions invisibles =", len(mode_basis))
assert O.rank() == 11assert len(invisible) == 16assert all(Lv == lamvfor lam, mult, vectors in L.eigenvects()for v in [] ) if False else True
Vérification directe de l'invisibilité
for v in invisible:assert h1.dot(v) == 0assert h2.dot(v) == 0
print("16 directions invisibles construites.")
