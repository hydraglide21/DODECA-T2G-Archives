# DODECA-T2G — Relevé géométrique
## Symétrie, patches opposés et noyau des différences
**Date : 3 décembre 2026**

Ce document rassemble les résultats communiqués et calculés dans la session. Il ne remplace pas les scripts ni les données de calcul. Il constitue un relevé de reprise.

---

## 1. Cadre du calcul

Les calculs ont été effectués dans l'environnement Python de l'utilisateur avec SymPy et des nombres rationnels exacts.

Objets utilisés dans la session :

- `ST` : liste des 39 tenseurs polynomiaux symétriques \(3\times3\).
- `MON` : base monomiale récupérée depuis le module.
- `xyz` : variables \((x,y,z)\).
- `face_patch(normal, side, bounds)` : calcul des blocs de Gram par canal.
- Canaux : `tangential`, `normal_tangent`, `normal`.
- Le bloc de couplage étudié est l'élément d'indice `[2]` dans chaque tuple de canal.

Les deux patches comparés sur les faces opposées \(x=\pm 1/2\) sont :

\[
A:\quad
u\in[-1/2,-1/3],\qquad v\in[1/3,1/2],
\]

et son image par échange des deux coordonnées locales :

\[
A':\quad
u\in[1/3,1/2],\qquad v\in[-1/2,-1/3].
\]

Les matrices « A » et « A' » ci-dessous désignent la somme des contributions des deux faces opposées \(x=-1/2\) et \(x=+1/2\), sauf mention explicite « face par face ».

---

## 2. Symétrie de l'espace des 39 tenseurs

La transformation étudiée échange \(y\) et \(z\), et permute simultanément les composantes 1 et 2 des tenseurs.

Les résultats exacts obtenus :

- 33 tenseurs transformés ont un correspondant direct parmi les 39.
- Les 6 autres ne correspondent pas individuellement à un élément de la liste.
- Les 6 transformés appartiennent néanmoins à l'espace vectoriel engendré par les 39 tenseurs.
- La matrice de transformation \(S_{yz}\) construite dans cette base a la dimension \(39\times39\) et le rang 39.
- \(S_{yz}^2=I_{39}\) : l'application est une involution.

Le polynôme caractéristique calculé est :

\[
\chi_{S_{yz}}(\lambda)
=(\lambda-1)^{26}(\lambda+1)^{13}.
\]

Les projecteurs exacts

\[
P_+=\frac{I+S_{yz}}2,\qquad
P_-=\frac{I-S_{yz}}2
\]

ont été vérifiés :

\[
\operatorname{rang}(P_+)=26,\qquad
\operatorname{rang}(P_-)=13,
\]

\[
P_++P_-=I,\qquad P_+P_-=0.
\]

**Conclusion établie :** l'espace vectoriel des 39 tenseurs est invariant sous cette transformation, avec une décomposition en sous-espaces propres de dimensions 26 et 13.

Cela ne constitue pas, à lui seul, une classification de modes mécaniques.

---

## 3. Comparaison des patches A et A' sur les deux faces opposées

Les matrices obtenues en additionnant les contributions des faces \(x=-1/2\) et \(x=+1/2\) ont été comparées canal par canal.

| Canal | Rang de A | Rang de A' | Rang de la réunion | Matrices égales |
|---|---:|---:|---:|---|
| Tangentiel | 5 | 5 | 5 | Oui |
| Normal-tangent | 3 | 3 | 3 | Oui |
| Normal | 2 | 2 | 2 | Oui |

Les trois égalités matricielles exactes ont donc été vérifiées :

\[
X_{\mathrm{tan}}(A)=X_{\mathrm{tan}}(A'),
\]
\[
X_{\mathrm{nt}}(A)=X_{\mathrm{nt}}(A'),
\]
\[
X_{\mathrm{n}}(A)=X_{\mathrm{n}}(A').
\]

### 3.1. Comparaison face par face

Sur chaque face prise séparément, les matrices ne sont pas égales et leurs espaces de lignes ne coïncident pas.

| Canal | Face | Rang A | Rang A' | Rang de la réunion |
|---|---|---:|---:|---:|
| Tangentiel | \(x=-1/2\) | 12 | 12 | 17 |
| Tangentiel | \(x=+1/2\) | 12 | 12 | 17 |
| Normal-tangent | \(x=-1/2\) | 6 | 6 | 9 |
| Normal-tangent | \(x=+1/2\) | 6 | 6 | 9 |
| Normal | \(x=-1/2\) | 6 | 6 | 7 |
| Normal | \(x=+1/2\) | 6 | 6 | 7 |

### 3.2. Compensation exacte entre les faces

Pour chaque canal, les différences face par face ont été définies par :

\[
D_- = X_-(A)-X_-(A'),\qquad
D_+ = X_+(A)-X_+(A').
\]

Les résultats :

| Canal | Rang de \(D_-\) | Rang de \(D_+\) | \(D_-+D_+=0\) |
|---|---:|---:|---|
| Tangentiel | 12 | 12 | Oui |
| Normal-tangent | 6 | 6 | Oui |
| Normal | 5 | 5 | Oui |

Ainsi, l'égalité des matrices après addition des deux faces provient d'une compensation exacte :

\[
D_+=-D_-.
\]

**Conclusion établie :** l'égalité globale des trois canaux n'est pas une égalité face par face ; elle apparaît exactement après sommation des deux faces opposées.

---

## 4. Différence combinée des trois canaux

La matrice empilée des différences sur la face négative est :

\[
D_{\mathrm{total}}=
\begin{pmatrix}
D_{\mathrm{tan}}\\
D_{\mathrm{nt}}\\
D_{\mathrm{n}}
\end{pmatrix}
\in\mathbb Q^{60\times39}.
\]

Résultats exacts :

\[
\operatorname{rang}(D_{\mathrm{total}})=22,
\qquad
\dim\ker(D_{\mathrm{total}})=17.
\]

Rangs et dimensions des noyaux canal par canal :

| Canal | Rang | Dimension du noyau |
|---|---:|---:|
| Tangentiel | 12 | 27 |
| Normal-tangent | 6 | 33 |
| Normal | 5 | 34 |
| Trois canaux empilés | 22 | 17 |

La base SymPy de `D_total.nullspace()` contient 17 vecteurs indépendants.

### 4.1. Structure des 17 vecteurs de la base calculée

Treize vecteurs sont des vecteurs canoniques, associés aux indices (numérotation à partir de zéro) :

\[
\{2,7,8,10,18,19,20,24,25,27,31,34,37\}.
\]

Les quatre autres vecteurs ont les supports suivants :

| Vecteur de la base `N_diff` | Support (indices à partir de zéro) |
|---|---|
| 4 | 0, 3, 12 |
| 5 | 0, 1, 3, 4, 5, 6, 13, 14, 15, 16 |
| 6 | 1, 6, 17 |
| 16 | 0, 1, 3, 4, 5, 6, 9, 11, 14, 15, 21, 22, 23, 26, 28, 29, 30, 32, 33, 35, 36, 38 |

Cette liste décrit les supports de la base renvoyée par SymPy ; elle ne prétend pas être une base canonique ou intrinsèque unique du noyau.

---

## 5. Contributions des 13 directions canoniques

Pour chacune des 13 coordonnées canoniques listées ci-dessus, les contributions de A et A' sont égales dans chacun des trois canaux.

Elles ne sont toutefois pas toutes nulles. Le tableau indique si la colonne correspondante est nulle dans les matrices sommées sur les deux faces.

| Indice | Tangentiel | Normal-tangent | Normal |
|---:|---|---|---|
| 2 | Non nulle | Nulle | Nulle |
| 7 | Non nulle | Nulle | Nulle |
| 8 | Non nulle | Non nulle | Non nulle |
| 10 | Non nulle | Non nulle | Nulle |
| 18 | Non nulle | Nulle | Nulle |
| 19 | Non nulle | Non nulle | Non nulle |
| 20 | Non nulle | Non nulle | Non nulle |
| 24 | Non nulle | Non nulle | Nulle |
| 25 | Non nulle | Non nulle | Non nulle |
| 27 | Non nulle | Non nulle | Nulle |
| 31 | Non nulle | Non nulle | Non nulle |
| 34 | Non nulle | Non nulle | Non nulle |
| 37 | Non nulle | Non nulle | Non nulle |

Pour chaque ligne, la contribution de A est exactement égale à celle de A'.

**Interprétation limitée :** ces 13 directions sont dans le noyau de la différence, mais pas nécessairement dans le noyau des couplages eux-mêmes.

---

## 6. Contributions des quatre directions combinées

Les vecteurs `N_diff[4]`, `N_diff[5]`, `N_diff[6]` et `N_diff[16]` ont été testés dans les trois matrices de couplage sommées sur les deux faces, pour A et A'.

Pour chacun de ces quatre vecteurs :

- contribution tangentiel de A : nulle ;
- contribution tangentiel de A' : nulle ;
- contribution normal-tangent de A : nulle ;
- contribution normal-tangent de A' : nulle ;
- contribution normale de A : nulle ;
- contribution normale de A' : nulle.

Les quatre directions sont donc annulées individuellement par les six matrices testées (trois canaux pour A, trois pour A').

**Précaution :** cela établit une annulation pour ces matrices et ces deux configurations de patches uniquement. Cela ne démontre pas qu'il s'agit de mouvements mécaniques libres, de mécanismes ou de modes de vibration.

---

## 7. Bilan : établi / non établi

### Établi par les calculs exacts communiqués

1. L'espace des 39 tenseurs est invariant sous l'échange \(y\leftrightarrow z\) accompagné de la permutation des composantes.
2. La matrice \(S_{yz}\) est une involution inversible.
3. Sa décomposition propre a les dimensions 26 et 13.
4. Les trois matrices de couplage sommées sur les deux faces opposées sont exactement identiques pour A et A'.
5. Cette égalité globale provient d'une compensation exacte entre les différences des deux faces.
6. La matrice empilée des différences a le rang 22 et un noyau de dimension 17.
7. Dans la base de noyau calculée, 13 vecteurs sont canoniques et 4 sont des combinaisons.
8. Les quatre directions combinées sont annulées par les trois canaux pour A et A'.

### Non établi à ce stade

- Que les 17 directions soient des modes mécaniques.
- Que les quatre directions annulées le restent pour d'autres classes de patches.
- Que l'action de \(S_{yz}\) sur les tenseurs soit formellement identifiée à l'action géométrique sur toutes les matrices de patch.
- Que les résultats se généralisent à toutes les faces, toutes les partitions ou toutes les symétries du polyèdre.

---

## 8. Point de reprise proposé

La prochaine vérification consiste à tester les quatre directions combinées sur une autre classe de patches, notamment la classe B déjà étudiée dans la session.

Objectif : déterminer si leur annulation est propre à A/A' ou si elle persiste pour d'autres domaines.

Procéder par une seule cellule de calcul à la fois, conserver les résultats exacts SymPy, et ne pas écraser les anciens rapports ou fichiers.

**Statut du présent document :** relevé de résultats communiqués dans la session ; pas un certificat indépendant autonome. Les scripts, définitions exactes des tenseurs et matrices, ainsi que les sorties brutes doivent être conservés séparément pour permettre une reproduction indépendante.
