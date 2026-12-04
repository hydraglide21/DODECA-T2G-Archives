# Géométrie des tenseurs T9, T10 et T12 — V2

## 1. Objet et précautions

Cette note étudie trois matrices symétriques exactes extraites du fichier
`TENSEURS_39_V1.json` :

- T9 : entrée Python `tensors[8]`
- T10 : entrée Python `tensors[9]`
- T12 : entrée Python `tensors[11]`

La présente V2 corrige et complète la note V1.
La V1 est conservée sans modification.

Les expressions algébriques ci-dessous sont présentées comme résultats
symboliques à contrôler par substitution exacte avant toute conclusion
plus générale.

## 2. Matrices étudiées

Les variables réelles sont x, y et z.

### T9

\[
T_9=
\begin{pmatrix}
-4yz&-2xz&-2xy\\
-2xz&2yz&(y^2+z^2)/2\\
-2xy&(y^2+z^2)/2&2yz
\end{pmatrix}
\]

### T10

\[
T_{10}=
\begin{pmatrix}
-xz&yz&-(x^2+z^2)/4\\
yz&2xz&xy\\
-(x^2+z^2)/4&xy&-xz
\end{pmatrix}
\]

### T12

\[
T_{12}=
\begin{pmatrix}
-xy&-(x^2+y^2)/4&yz\\
-(x^2+y^2)/4&-xy&xz\\
yz&xz&2xy
\end{pmatrix}
\]

## 3. Propriétés communes

Les trois matrices sont symétriques et de trace nulle.

Pour une matrice symétrique réelle 3×3 de trace nulle, le polynôme
caractéristique s'écrit :

\[
P_T(\lambda)=\lambda^3-Q_T\lambda-\det(T),
\qquad
Q_T=\frac12\operatorname{tr}(T^2).
\]

## 4. Invariants quadratiques

Les calculs donnent :

\[
Q_9=
4x^2y^2+4x^2z^2+
\frac{y^4+50y^2z^2+z^4}{4}
\]

\[
Q_{10}=
\frac{x^4+16x^2y^2+50x^2z^2+16y^2z^2+z^4}{16}
\]

\[
Q_{12}=
\frac{x^4+50x^2y^2+16x^2z^2+y^4+16y^2z^2}{16}
\]

Chacune de ces expressions est une somme de termes positifs
ou nuls. Ainsi :

\[
Q_9>0,\quad Q_{10}>0,\quad Q_{12}>0
\]

dès que (x,y,z) est différent de (0,0,0).

Les trois matrices sont donc non nulles hors de l'origine.

## 5. Déterminants factorisés

Les expressions obtenues sont :

### T9

\[
\det(T_9)=-yzF_9
\]

avec

\[
F_9=4x^2y^2+4x^2z^2-y^4+14y^2z^2-z^4.
\]

### T10

\[
\det(T_{10})=-\frac{xz}{8}F_{10}
\]

avec

\[
F_{10}=x^4-4x^2y^2-14x^2z^2-4y^2z^2+z^4.
\]

### T12

\[
\det(T_{12})=-\frac{xy}{8}F_{12}
\]

avec

\[
F_{12}=x^4-14x^2y^2-4x^2z^2+y^4-4y^2z^2.
\]

Les facteurs linéaires en produits de coordonnées et les
facteurs quartiques doivent être étudiés séparément.

## 6. Étude des axes de coordonnées

Pour t différent de zéro, les rangs obtenus sont :

| Matrice | Axe x | Axe y | Axe z |
|---|---:|---:|---:|
| T9 | 0 | 2 | 2 |
| T10 | 2 | 0 | 2 |
| T12 | 2 | 2 | 0 |

À l'origine, les trois matrices sont nulles et leur rang vaut zéro.

Cette propriété corrige une affirmation trop générale de la V1 :
les trois matrices ne s'annulent pas sur tous les axes.
Chacune s'annule sur un axe différent.

## 7. Valeurs propres sur le lieu det(T)=0

Hors de l'origine, on a Q_T strictement positif.

Sur le lieu où le déterminant est nul, le polynôme caractéristique devient :

\[
P_T(\lambda)=\lambda(\lambda^2-Q_T).
\]

Les trois valeurs propres sont donc exactement :

\[
\boxed{0,\quad+\sqrt{Q_T},\quad-\sqrt{Q_T}}.
\]

Cette conclusion découle de la symétrie réelle des matrices,
de leur trace nulle et de la formule du polynôme caractéristique.

## 8. Structure commune des trois cônes quartiques

Les trois polynômes quartiques peuvent être écrits sous une
forme commune, après permutation des coordonnées.

On pose :

| Matrice | a | s | p |
|---|---|---|---|
| T9 | x | y²+z² | yz |
| T10 | y | x²+z² | xz |
| T12 | z | x²+y² | xy |

Dans les trois cas, l'équation F_T=0 est équivalente à :

\[
\boxed{s^2-16p^2-4a^2s=0}.
\]

Pour T9, par exemple :

\[
(y^2+z^2)^2-16y^2z^2
-4x^2(y^2+z^2)=-F_9.
\]

Les deux autres cas s'obtiennent par permutation des variables.

Cette écriture met en évidence une même structure algébrique
pour les trois cônes, malgré la permutation des coordonnées.

## 9. Sections des cônes par les plans de coordonnées

Les restrictions des polynômes quartiques aux plans de coordonnées
se factorisent comme suit.

### Pour F9

Dans le plan x=0 :

\[
F_9=-(y^2-4yz+z^2)(y^2+4yz+z^2).
\]

Dans le plan y=0 :

\[
F_9=z^2(4x^2-z^2).
\]

Dans le plan z=0 :

\[
F_9=y^2(4x^2-y^2).
\]

### Pour F10

Dans le plan x=0 :

\[
F_{10}=-z^2(4y^2-z^2).
\]

Dans le plan y=0 :

\[
F_{10}=(x^2-4xz+z^2)(x^2+4xz+z^2).
\]

Dans le plan z=0 :

\[
F_{10}=x^2(x^2-4y^2).
\]

### Pour F12

Dans le plan x=0 :

\[
F_{12}=y^2(y^2-4z^2).
\]

Dans le plan y=0 :

\[
F_{12}=x^2(x^2-4z^2).
\]

Dans le plan z=0 :

\[
F_{12}=(x^2-4xy+y^2)(x^2+4xy+y^2).
\]

Ces factorisations décrivent les directions d'intersection
des cônes quartiques avec les plans de coordonnées.

## 10. Rapports remarquables

Les facteurs de la forme :

\[
u^2-4uv+v^2
\]

s'annulent pour :

\[
\frac uv=2\pm\sqrt3
\]

lorsque v est non nul.

Les carrés de ces rapports sont :

\[
(2\pm\sqrt3)^2=7\pm4\sqrt3.
\]

En revanche, le facteur :

\[
u^2+4uv+v^2
\]

possède deux zéros réels non triviaux lorsque v est non nul :

u/v = -2 ± √3.

Son discriminant, considéré comme trinôme en u, vaut 12v²
et est strictement positif si v ≠ 0.

Ces rapports font apparaître des directions particulières
dans les sections planes des cônes.

## 11. Lieux où le déterminant s'annule

Les factorisations donnent :

- Pour T9 : le lieu yz=0 et le cône F9=0.
- Pour T10 : le lieu xz=0 et le cône F10=0.
- Pour T12 : le lieu xy=0 et le cône F12=0.

Le lieu det(T)=0 est donc une réunion de lieux plans
et de lieux quartiques.

Il ne faut pas réduire l'étude aux seuls facteurs plans :
les cônes quartiques apportent des composantes géométriques
supplémentaires.

## 12. Conclusions et limites

Les résultats présentés mettent en évidence :

1. Trois matrices symétriques réelles de trace nulle.
2. Trois invariants quadratiques strictement positifs hors
   de l'origine.
3. Trois déterminants factorisés en un facteur de coordonnées
   et un polynôme quartique.
4. Une structure commune des trois équations quartiques,
   après permutation des coordonnées.
5. Des sections planes présentant des rapports remarquables
   faisant intervenir la racine carrée de 3.
6. Sur le lieu det(T)=0, hors de l'origine, les valeurs propres
   sont 0 et les deux nombres opposés ±sqrt(Q_T).

La présente note est une synthèse algébrique et géométrique.
Elle ne constitue pas, à elle seule, une démonstration d'une
propriété globale du système des 39 tenseurs.

Les calculs doivent être conservés avec leurs expressions exactes
et contrôlés par substitution symbolique indépendante avant
toute généralisation.

## 13. Référence de la source

Dépôt GitHub :
https://github.com/hydraglide21/DODECA-T2G-Archives./blob/main/TENSEURS_39_V1.json

Fichier source :
TENSEURS_39_V1.json

La présente note V2 complète la note V1 sans la remplacer.

