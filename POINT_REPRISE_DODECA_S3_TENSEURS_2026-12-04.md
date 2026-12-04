# POINT DE REPRISE --- DODECA / S3 / TENSEURS

Date : 4 décembre 2026

## État du travail

Le dépôt GitHub de référence est : `hydraglide21/DODECA-T2G-Archives.`

Attention : le nom du dépôt comporte un point final après `Archives`.

Branche de référence vérifiée : `main`.

Deux fichiers ont été retrouvés à la racine de `main` : -
`DODECA_PATCH_S3_INTERSECTION_3D_V1.json` -
`POINT_REPRISE_DODECA_S3_TENSEURS_2026-12-03.md`

Liens : -
https://github.com/hydraglide21/DODECA-T2G-Archives./blob/main/DODECA_PATCH_S3_INTERSECTION_3D_V1.json -
https://github.com/hydraglide21/DODECA-T2G-Archives./blob/main/POINT_REPRISE_DODECA_S3_TENSEURS_2026-12-03.md

Les deux documents sont présents sur GitHub. Aucun fichier du dépôt n'a
été modifié pendant cette reprise.

## Résultats géométriques déjà consignés

-   Espace ambiant de tenseurs : dimension 39.
-   Représentation de S3 : 13 copies de la représentation triviale et 13
    copies de la représentation standard de dimension 2 ; aucune
    composante signe.
-   Sous-espace invariant ambiant : dimension 13.
-   Matrice de contraintes `D_faces` : 120 × 39, rang 22, noyau de
    dimension 17.
-   Restriction des contraintes à l'espace invariant : rang 10.
-   Intersection étudiée : dimension 3, avec base notée `(T0, T1, T2)`.
-   Les notes antérieures rapportent que `T0`, `T1`, `T2` sont
    symétriques et S3-invariants, et que `D_faces * B_inter = 0`.
-   `trace(T0)=trace(T1)=0`; `trace(T2)=3g`. Dans cet espace de
    dimension 3, le sous-espace de trace nulle est donc engendré par
    `T0,T1`.

Ces résultats sont ceux consignés dans les archives et les échanges
antérieurs ; cette sauvegarde ne constitue pas une nouvelle vérification
indépendante.

## Prochaine question géométrique

Tester l'orthogonalité de `T0` et `T1` pour le produit scalaire
polynomial de Frobenius sur le cube de référence :

\[ `\langle `{=tex}S,T`\rangle `{=tex}= `\int`{=tex}*{\[-1/2,1/2\]\^3}
`\sum`{=tex}*{i,j=1}\^{3} S\_{ij}(x,y,z)T\_{ij}(x,y,z),dx,dy,dz. \]

Ce choix est invariant sous les permutations des coordonnées. Il s'agit
d'un choix naturel à tester, pas de l'unique produit scalaire possible.

## Statut de cette vérification

-   NON EXÉCUTÉE : le calcul exact de la matrice de Gram de
    `(T0,T1,T2)`.
-   NON CONFIRMÉ : l'orthogonalité de `T0` et `T1`.
-   À vérifier avant exécution : le schéma exact des champs tensoriels
    dans `tensor_space` du JSON, afin que la cellule Colab reconstruise
    correctement les trois tenseurs.
-   Aucune conclusion d'orthogonalité ne doit être annoncée avant
    d'avoir obtenu et contrôlé la sortie exacte.

## Règles de reprise

1.  Ne pas refaire les calculs déjà consignés sans raison.
2.  Ne modifier ni écraser aucun fichier d'archive.
3.  Distinguer les résultats démontrés, les calculs exécutés, les
    propositions non exécutées et les hypothèses.
4.  Avancer une vérification à la fois.
5.  Conserver GitHub comme référence principale et cette copie locale
    comme sauvegarde supplémentaire.

## Reprise immédiate

Commencer par lire la structure réelle de `tensor_space` dans le JSON
GitHub ou dans sa copie locale, puis seulement adapter et exécuter la
cellule de calcul de Gram.
