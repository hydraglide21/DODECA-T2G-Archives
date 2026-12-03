# POINT DE REPRISE — DODECA / TENSEURS S3
Date : 3 décembre 2026

## 1. Objet
Intersection du sous-espace invariant sous S3
avec le noyau de comparaison des patches A et A' face par face.

## 2. Résultat central
B_inter : matrice exacte 39 x 3, de rang 3.
L'espace W est de dimension exacte 3.

T_inter = [T0, T1, T2].

## 3. Vérifications exactes
- D_faces * B_inter = 0.
- S_yz * B_inter = B_inter.
- S_cyclique * B_inter = B_inter.
- T0, T1 et T2 sont symétriques.
- Les trois tenseurs sont invariants sous les générateurs de S3.

## 4. Directions T0 et T1
- Leurs trois composantes diagonales sont nulles.
- T0 et T1 sont indépendants.
- Pour chaque composante hors diagonale 01, 02 et 12,
  le rang de leurs deux polynômes est exactement 2.
- Les relations cycliques 01 -> 12 -> 02 sont vérifiées
  pour T0 et pour T1.

## 5. Direction T2
Les trois composantes diagonales sont égales.
Leur valeur commune est :

g = -(1744/5259)*p**2*q
    +(3488/5259)*q**2
    -(2/3)*p*r
    +(8141/94662)*q

avec :
p = x+y+z
q = xy+yz+zx
r = xyz

T2 n'est pas un multiple de l'identité :
ses composantes hors diagonale sont non nulles.
Ses composantes hors diagonale suivent les permutations cycliques.

## 6. Trace
trace(T0) = 0
trace(T1) = 0
trace(T2) = 3*g

Pour T = a*T0 + b*T1 + c*T2 :
trace(T) = c*trace(T2).

Le noyau de la trace restreinte à W est span(T0,T1),
de dimension 2.

## 7. Portée scientifique
Résultats algébriques exacts issus de calculs rationnels SymPy.
Ils ne démontrent pas encore un mécanisme physique particulier.

## 8. Prochaine vérification proposée — NON EXECUTEE
Étudier l'orthogonalité de T0 et T1 pour un produit scalaire
polynomial défini explicitement (domaine, mesure, contraction).

## 9. Archive antérieure à préserver
DODECA_PATCH_S3_INTERSECTION_3D_V1.json

SHA256 local précédemment relevé :
95fc89891673f127df1f8685b63948fb90a92d4ffe17c82bce8f884b8e02792e

Taille précédemment relevée : 315180 octets.

Fichier référencé comme présent sur GitHub :
hydraglide21/DODECA-T2G-Archives.
Le SHA256 distant n'avait pas été recalculé.

## 10. Règles de reprise
- Ne pas écraser les archives précédentes.
- Ne pas relancer les calculs CRT dans cette branche sans demande.
- Avancer une vérification à la fois.
- Distinguer résultats exacts, calculs exécutés,
  propositions non exécutées et hypothèses.
- Reprendre sur la structure géométrique de W, dimension 3.
