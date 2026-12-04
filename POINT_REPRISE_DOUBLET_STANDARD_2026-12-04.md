# POINT DE REPRISE — DODECA
Date : 4 décembre 2026

## NOUVEAU JALON : DOUBLET STANDARD RECONSTRUIT

Résultats affichés par Termux :

- Rang projection standard : 2
- K_std.shape = (39, 2)
- K_std.rank() = 2
- Deux tenseurs standards reconstruits
- Tenseurs symétriques
- Diagonale : [0, 0, 0]
- Rang exact de chacun : 3

## ACTION DE S3

Sy = [[0, 1], [1, 0]]

Sc = [[0, -1], [1, -1]]

Relations vérifiées dans la sortie :

- Sy² = I
- Sc³ = I
- Sy Sc Sy = Sc⁻¹

Statut : DOUBLET_STANDARD_RECONSTRUIT

## DÉCOMPOSITION DES CINQ DIMENSIONS

Secteur invariant : dimension 3
Secteur standard : dimension 2

W ≃ 3·1 ⊕ 2

## GÉOMÉTRIE DU DODÉCAÈDRE

Modèle composite des cinq cubes :
- 20 sommets
- 60 barres
- 60 degrés de liberté
- Matrice de rigidité R
- K0 = RᵀR
- Covariance sous 60 rotations rapportée dans le certificat V3.

## TENSEURS

- Espace de tenseurs de dimension 39.
- Intersection des contraintes de faces et du secteur invariant : dimension 3.
- Doublet standard : dimension 2.
- Décomposition totale : 3·1 ⊕ 2.

L'interprétation mécanique des cinq directions reste à établir.

## M30 CAS B V2.8

Le rapport fourni annonce 18 contrôles réussis.

La positivité globale n'est pas prouvée.
L'isolation complète des racines réelles n'est pas réalisée.

## PROCHAINE ÉTAPE

Comparer les cinq directions tensorielles aux modes mécaniques de :

K0 = RᵀR

Construire explicitement le raccord avec le modèle M30.

## PRÉCAUTIONS

Ne pas écraser les anciens fichiers.
Distinguer résultats démontrés, calculs exécutés, résultats rapportés et hypothèses.
Ne pas annoncer de vérification non effectuée.
