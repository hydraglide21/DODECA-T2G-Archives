# POINT DE REPRISE — GÉOMÉTRIE
Date : 4 décembre 2026

## 1. GÉOMÉTRIE ICOSAÉDRIQUE

Sommets de l'icosaèdre :
(0, ±1, ±φ), (±1, ±φ, 0), (±φ, 0, ±1)
avec φ = (1 + √5)/2.

Résultats exacts rapportés :
- 12 sommets.
- 20 faces triangulaires.
- 20 sommets du dodécaèdre dual, obtenus par les centroïdes des faces.
- 60 rotations propres.
- Matrice d'incidence 20 × 12, de rang 12.
- Matrice d'adjacence du graphe icosaédrique :
  χ(x) = (x - 5)(x + 1)^5(x² - 5)^3.
- Spectre : 5 (multiplicité 1), -1 (multiplicité 5),
  √5 (multiplicité 3), -√5 (multiplicité 3).

Décomposition :
Q(√5)^12 = E_5 ⊕ E_-1 ⊕ E_√5 ⊕ E_-√5
Dimensions : 1 + 5 + 3 + 3.

Les deux secteurs de dimension 3 sont irréductibles,
non équivalents et conjugués par √5 -> -√5.
Les projecteurs sont orthogonaux, idempotents,
de somme l'identité et invariants sous les 60 rotations.

## 2. GÉOMÉTRIE CUBIQUE — M30 / T2g

Groupe cubique Oh :
- 48 transformations signées de permutation.
- Représentation T2g sur les six directions NNN.
- 24 matrices distinctes dans T2g.
- Chaque matrice apparaît deux fois.
- Noyau : {I, -I}.
- Quotient : Oh/{±I}, groupe des rotations cubiques O,
  d'ordre 24.

Distribution des traces observée :
- trace -1 : 9 matrices
- trace 0 : 8 matrices
- trace +1 : 6 matrices
- trace +3 : 1 matrice
Total : 24.

Algèbre matricielle engendrée :
- 9 matrices de base 3 × 3.
- Rang calculé : 9.
- Indépendance linéaire : OK.
- Fermeture par multiplication : OK.

Conclusion du calcul rapporté :
A(T2g) = M3(Q).

## 3. GÉOMÉTRIE MÉCANIQUE DU DODÉCAÈDRE

Modèle à cinq cubes :
- 20 sommets.
- 60 barres.
- 60 degrés de liberté.
- Matrice de rigidité R.
- Matrice K0 = R^T R.
- Covariance sous les 60 rotations, rapportée dans le certificat V3.

Modes et directions mécaniques à comparer aux secteurs
de représentation. La signification mécanique des cinq
directions reste une question ouverte.

## 4. COMPARAISON CUBIQUE / ICOSAÉDRIQUE

Résultats distincts :
- T2g : représentation cubique, algèbre M3(Q).
- A5 : groupe icosaédrique d'ordre 60, deux secteurs
  irréductibles de dimension 3 sur Q(√5).

Attention :
A5 ne peut pas être un sous-groupe de Oh, car 60 ne
divise pas 48. Aucune équivalence entre T2g et les
représentations icosaédriques n'est démontrée.

## 5. PROCHAINE ÉTAPE

Examiner les coefficients exacts des projecteurs
icosaédriques P+ et P- :
- vérifier leur dépendance à √5 ;
- comparer leurs corps de définition avec Q ;
- rechercher une relation algébrique pertinente avec T2g,
  sans supposer une équivalence.

## 6. MÉTHODE DE TRAVAIL

Distinguer systématiquement :
- résultat démontré exactement ;
- calcul exécuté et sortie rapportée ;
- résultat seulement annoncé dans une archive ;
- proposition non exécutée ;
- hypothèse encore ouverte.

Ne jamais écraser les archives existantes.
Préciser la fenêtre Python utilisée.
Les variables Python ne sont pas partagées entre fenêtres.
Ne pas annoncer de théorème de correspondance sans preuve.

FIN DU POINT DE REPRISE
