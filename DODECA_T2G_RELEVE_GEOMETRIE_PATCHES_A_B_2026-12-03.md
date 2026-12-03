# DODECA-T2G — Relevé géométrique complémentaire
## Deux classes de patches tangentiels A et B
**Date : 2026-12-03**

## 1. Objet du relevé

Ce document consigne les résultats obtenus après la sauvegarde du relevé
`DODECA_T2G_RELEVE_PATCH_OPPOSE_QUATRIEME_2026-12-03.md`.

L'étude porte sur les blocs de couplage croisé `XX` calculés par
`face_patch(normal, side, bounds)` dans le module
`audit_cube_local_patches_v2_4`.

Les matrices étudiées sont les sommes des blocs `XX` des faces opposées
`x = -1/2` et `x = +1/2`, séparées selon les trois canaux :
- `tangential`
- `normal_tangent`
- `normal`

Les calculs rapportés ci-dessous sont ceux dont les sorties exactes ont été
communiquées dans la session. Ce document ne prétend pas refaire ni auditer
indépendamment ces calculs.

## 2. Définition des deux patches

Les deux classes de patches comparées sont :

- **Classe A** :
  `u ∈ [-1/2, -1/3]`, `v ∈ [1/3, 1/2]`
- **Classe B** :
  `u ∈ [-1/3, 1/7]`, `v ∈ [1/7, 1/3]`

Pour chaque classe, les blocs des faces opposées `x=-1/2` et `x=+1/2`
sont additionnés canal par canal.

On note :
- `Xt_A`, `Xnt_A`, `Xn_A` les sommes des blocs des trois canaux pour A ;
- `Xt_B`, `Xnt_B`, `Xn_B` les sommes correspondantes pour B ;
- `R_A` et `R_B` des bases de lignes des espaces tangentiel A et B ;
- `I` une base de leur intersection ;
- `D_A`, `D_B` des représentants des directions supplémentaires.

## 3. Résultats exacts de rang

Les sorties obtenues sont :

| Objet | Rang |
|---|---:|
| `R_A` | 5 |
| `R_B` | 5 |
| `vstack(R_A, R_B)` | 6 |
| `I` | 4 |
| `vstack(I, D_A)` | 5 |
| `vstack(I, D_B)` | 5 |
| `vstack(I, D_A, D_B)` | 6 |

La comparaison canal par canal a donné :

| Canal | Rang A | Rang B | Rang empilé | Conclusion |
|---|---:|---:|---:|---|
| Tangentiel | 5 | 5 | 6 | Espaces différents, intersection de dimension 4 |
| Normal-tangent | 3 | 3 | 3 | Même espace de lignes |
| Normal | 2 | 2 | 2 | Même espace de lignes |

Ainsi, dans cette comparaison, la différence entre les espaces de lignes des
deux classes apparaît dans le canal tangentiel. Les espaces normal-tangent
et normal ont les mêmes espaces de lignes.

**Portée :** ce sont des conclusions d'algèbre linéaire exacte sur les matrices
construites. Elles ne démontrent pas, à elles seules, l'existence de modes
mécaniques ou de mouvements physiques.

## 4. Vérification des directions supplémentaires

Les tests d'appartenance ont donné :

| Test | Résultat |
|---|---|
| `D_A` appartient à `R_A` | Vrai |
| `D_B` appartient à `R_B` | Vrai |
| `D_A` appartient à `R_B` | Faux |
| `D_B` appartient à `R_A` | Faux |

Le rang de `vstack(I, D_A, D_B)` vaut 6.

Cela confirme que `D_A` et `D_B` représentent deux directions distinctes
modulo l'intersection commune `I`.

Attention : ces directions sont des représentants de compléments
unidimensionnels modulo l'intersection. Elles ne sont pas des vecteurs propres
au sens spectral et ne doivent pas être appelées « modes mécaniques » à ce stade.

## 5. Vecteurs entiers primitifs calculés

Les vecteurs entiers primitifs affichés par le calcul sont :

```text
D_A =
[0, 0, -544320, 0, 0, 0, 0, -294840, -196560, 0, -136080, 0, 0, 0, 0,
 0, 0, 0, -93100, -71855, -54110, 0, 0, 0, -73710, -49140, 0, -34020,
 0, 0, 0, -78624, 0, 0, -50030, 0, 0, -7910, 0]

D_B =
[0, 0, -326728080, 0, 0, 0, 0, -64456560, -42971040, 0, -81682020, 0,
 0, 0, 0, 0, 0, 0, -8184400, -5875520, -4462640, 0, 0, 0, -16114140,
 -10742760, 0, -20420505, 0, 0, 0, -17188416, 0, 0, -6023120, 0, 0,
 3184960, 0]
```

Le rang de la matrice formée par ces deux lignes vaut 2.

## 6. Support commun

Les deux vecteurs ont exactement le même support :

```text
[2, 7, 8, 10, 18, 19, 20, 24, 25, 27, 31, 34, 37]
```

Il y a donc 13 coordonnées non nulles sur 39, pour chacun des deux vecteurs.

Les rapports `D_B[i] / D_A[i]` observés sont :

| Coordonnée i | Rapport exact |
|---:|---:|
| 2 | `2401/4` |
| 7 | `2842/13` |
| 8 | `2842/13` |
| 10 | `2401/4` |
| 18 | `11692/133` |
| 19 | `167872/2053` |
| 20 | `63752/773` |
| 24 | `2842/13` |
| 25 | `2842/13` |
| 27 | `2401/4` |
| 31 | `2842/13` |
| 34 | `602312/5003` |
| 37 | `-318496/791` |

Les rapports ne sont pas constants : les deux vecteurs ne sont donc pas
proportionnels. Le changement de signe à la coordonnée 37 est également
observé.

Factorisations des numérateurs distincts relevées :

```text
2401   = 7^4
2842   = 2 * 7^2 * 29
11692  = 2^2 * 37 * 79
63752  = 2^3 * 13 * 613
167872 = 2^6 * 43 * 61
318496 = 2^5 * 37 * 269
602312 = 2^3 * 75289
```

Cette arithmétique est une observation. Aucune origine géométrique ou
théorique de ces facteurs n'est démontrée.

## 7. Base de tenseurs et test de transposition

Les variables `MON` et `ST` ont été récupérées depuis les variables globales
du module `audit_cube_local_patches_v2_4`.

- `MON` contient 25 couples d'exposants `(a,b)`, avec `0 ≤ a,b ≤ 4`.
- `ST` contient 39 tenseurs de taille `3 × 3`.
- `ST[0]` affiché est :
  ```text
  [[0, 0, 1],
   [0, 0, 0],
   [1, 0, 0]]
  ```

Le test initial de transposition de chaque tenseur `ST[i]` a renvoyé
lui-même pour les 39 indices.

**Limite importante :** ce test est insuffisant pour conclure à une symétrie
géométrique des patches. Les tenseurs sont symétriques, et le test n'a pas
encore appliqué la transformation complète des variables et des composantes.

Un test de réflexion/échange des axes tangentiels avec permutation des
composantes a été proposé, mais **n'a pas encore été exécuté** au moment de
ce relevé. Aucun résultat de symétrie `u ↔ v` ou `y ↔ z` n'est donc établi.

## 8. Bilan : établi / non établi

### Établi par les sorties exactes communiquées
- Rang tangentiel A = 5.
- Rang tangentiel B = 5.
- Rang de la somme des deux espaces tangentiels = 6.
- Dimension de leur intersection = 4.
- Les canaux normal-tangent et normal ont des espaces de lignes identiques
  entre A et B.
- Les deux directions supplémentaires sont distinctes modulo l'intersection.
- Les deux vecteurs entiers primitifs ont le même support de 13 coordonnées.
- Les rapports coordonnée par coordonnée sont ceux du tableau ci-dessus.

### Non établi / ouvert
- La transformation géométrique exacte reliant éventuellement A et B.
- L'origine des rapports rationnels et de leurs facteurs premiers.
- L'interprétation mécanique des deux directions.
- L'existence de modes, de mouvements sans énergie ou de mécanismes associés.
- Toute conséquence sur une propriété globale du dodécaèdre ou du système.

## 9. Prochaine étape proposée

Reprendre par un test de transformation géométrique correctement défini sur
les variables et les composantes des tenseurs `ST`, puis vérifier si cette
transformation préserve l'espace engendré par les 39 tenseurs et comment elle
agit sur les espaces tangentiels A et B.

Ne pas interpréter le résultat comme une symétrie avant d'avoir vérifié
l'action complète sur les tenseurs et sur les bornes des patches.

---
**Statut du document :** relevé de résultats communiqués et de questions
ouvertes. Il ne constitue pas une certification indépendante du script ni
une preuve mécanique.
