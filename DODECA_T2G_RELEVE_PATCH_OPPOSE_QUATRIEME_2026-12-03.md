# DODECA-T2G — Relevé géométrique exact
## Bloc de couplage de deux faces opposées — quatrième patch

Date : 3 décembre 2026

Statut : résultats rapportés après exécution dans Python interactif.
Nature : relevé de résultats, pas encore un certificat autonome reproductible.

## 1. Patch étudié

Fonction : face_patch(0, side, bounds).

Faces opposées :
- x = -1/2
- x = +1/2

Bornes tangentielles :
- u dans [-1/2, -1/3]
- v dans [1/3, 1/2]

Trois matrices XX de taille 20 x 39 :
- A_t : tangentiel
- A_nt : normal-tangentiel
- A_n : normal

Matrice empilée :
B = [A_t ; A_nt ; A_n], de taille 60 x 39.

## 2. Rangs exacts rapportés

Canaux individuels :

| Canal | Rang | Dimension du noyau |
|---|---:|---:|
| Tangentiel | 5 | 34 |
| Normal-tangentiel | 3 | 36 |
| Normal | 2 | 37 |

Combinaisons deux à deux :

| Canaux | Rang | Dimension du noyau |
|---|---:|---:|
| T + NT | 8 | 31 |
| T + N | 7 | 32 |
| NT + N | 5 | 34 |

Trois canaux réunis :

rang(B) = 10
dimension de ker(B) = 39 - 10 = 29.

Rang de la matrice horizontale [A_t A_nt A_n] : 9.
Rang de la matrice verticale B : 10.

Les espaces colonnes réunis ont dimension 9.
Les espaces lignes réunis ont dimension 10.

## 3. Noyau commun

Une base rationnelle de ker(B), calculée avec SymPy, contient 29 vecteurs.

Après multiplication individuelle par leurs dénominateurs, les 29 vecteurs sont entiers et indépendants :

- B*w_i = 0 pour les 29 vecteurs.
- rang(w_1, ..., w_29) = 29.
- A_t*w_i = 0 pour les 29 vecteurs.
- A_nt*w_i = 0 pour les 29 vecteurs.
- A_n*w_i = 0 pour les 29 vecteurs.

Ainsi :

ker(B) = ker(A_t) intersection ker(A_nt) intersection ker(A_n).

Le noyau commun a exactement dimension 29.

## 4. Précautions

1. Ces résultats concernent uniquement le quatrième patch indiqué et les deux faces x = +/- 1/2.
2. Ils ne démontrent pas que les mêmes rangs valent pour tous les patches ou toutes les orientations.
3. Les 29 vecteurs entiers forment une base de l'espace vectoriel rationnel ker(B). Cela ne prouve pas qu'ils engendrent tout le réseau entier ker(B) intersection Z^39.
4. Les directions du noyau sont invisibles pour ces blocs de couplage. Elles ne sont pas encore démontrées comme modes mécaniques libres ou mouvements sans énergie.
5. Les matrices complètes et les 29 vecteurs ne sont pas inclus dans ce relevé. Ce fichier n'est donc pas une preuve autonome reproductible.
6. Aucun SHA-256 ni certificat indépendant n'est revendiqué.

## 5. Conclusion



Pour le quatrième patch étudié, les calculs exacts rapportés donnent une matrice B de taille 60 x 39 et de rang 10. Son noyau rationnel est de dimension 29 et possède une base de 29 vecteurs entiers indépendants, annulés séparément par les trois canaux.

C'est un résultat algébrique local précis. Son interprétation géométrique et sa stabilité sous changement de patch restent à établir.
