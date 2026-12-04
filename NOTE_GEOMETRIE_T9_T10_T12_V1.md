# DODECA — Note géométrique sur T9, T10 et T12

Date de la note : 4 décembre 2026

## Source et traçabilité

- Fichier source : `TENSEURS_39_V1.json`
- Dépôt : `hydraglide21/DODECA-T2G-Archives.`
- Chemin : `TENSEURS_39_V1.json`
- GitHub blob SHA : `2b72ada3601b826e298e8a80c7cb835429469e89`
- Schéma : `DODECA_TENSEURS_39_V1`

Les résultats ci-dessous concernent les trois matrices symétriques T9, T10 et T12 du fichier source.

## 1. Propriétés communes établies

- Les trois matrices sont symétriques.
- Elles sont homogènes de degré 2.
- Leur trace est identiquement nulle.
- Elles s'annulent à l'origine et sur chacun des trois axes de coordonnées.
- Leur rang est génériquement 3 hors du lieu réel où leur déterminant s'annule.
- Sur chacun de leurs plans singuliers, leur rang générique est 2.
- Sur les axes, leur rang vaut 0.

Convention de divergence utilisée dans l'analyse globale :
(div T)_i = somme_j d(T_ij)/d(x_j), avec (x_1,x_2,x_3)=(x,y,z).
Pour T9, T10 et T12, cette divergence n'est pas identiquement nulle.

## 2. Déterminants et lieux singuliers réels

T9 :
det(T9) = -8*y*z*[x^2*(y^2+z^2)+2*y^2*z^2].
Le facteur entre crochets est une somme de termes non négatifs sur R.
Le lieu réel det(T9)=0 est donc la réunion des plans y=0 et z=0.

T10 :
det(T10) = x*z*[x^2*y^2+2*x^2*z^2+y^2*z^2].
Le lieu réel det(T10)=0 est la réunion des plans x=0 et z=0.

T12 :
det(T12) = x*y*z*[2*x^2*y^2+x^2*z^2+y^2*z^2].
Le lieu réel det(T12)=0 est la réunion des trois plans x=0, y=0 et z=0.

## 3. Valeurs propres sur les plans singuliers

Les trois matrices sont symétriques et de trace nulle. Sur un plan singulier, le déterminant est nul. Les valeurs propres sont donc 0 et une paire opposée.

- T9, plan y=0 : 0, +2|xz|, -2|xz|.
- T9, plan z=0 : 0, +2|xy|, -2|xy|.
- T10, plan x=0 : 0, +|yz|, -|yz|.
- T10, plan z=0 : 0, +|xy|, -|xy|.
- T12, plan x=0 : 0, +|yz|, -|yz|.
- T12, plan y=0 : 0, +|xz|, -|xz|.
- T12, plan z=0 : 0, +sqrt(3)|xy|, -sqrt(3)|xy|.

Les valeurs propres sont données ici sur les plans entiers ; elles s'annulent davantage sur les axes qui y sont contenus.

## 4. Directions génériques des noyaux

- T9 : sur y=0, noyau dirigé par e3=(0,0,1) ; sur z=0, noyau dirigé par e2=(0,1,0).
- T10 : sur x=0, noyau dirigé par e3 ; sur z=0, noyau dirigé par e1=(1,0,0).
- T12 : sur x=0, noyau dirigé par e2 ; sur y=0, noyau dirigé par e1 ; sur z=0, noyau dirigé par e3.

Ces directions sont génériques sur les plans, en dehors des intersections où le rang peut diminuer.

## 5. Comparaison et interprétation prudente

Il existe une parenté géométrique nette :
- chaque tenseur possède des plans de dégénérescence coordonnés ;
- sur ces plans, une valeur propre est nulle ;
- sur les axes, les trois valeurs propres s'annulent.

Mais les trois objets ne sont pas interchangeables :
- T9 et T10 ont chacun deux plans singuliers ;
- T12 en a trois ;
- les coefficients des valeurs propres et les directions des noyaux ne coïncident pas uniformément.

Conclusion : les calculs établissent une structure commune de dégénérescence coordonnée, mais ne démontrent pas que T9, T10 et T12 sont reliés par une simple permutation des coordonnées ou une conjugaison orthogonale. Cette équivalence reste une question ouverte.

## 6. Statut des résultats

Démontré par calcul exact sur les polynômes du fichier :
- traces, déterminants, facteurs réels des lieux singuliers ;
- valeurs propres sur les plans singuliers ;
- annulation sur les axes ;
- rangs génériques et directions génériques des noyaux.

Non démontré à ce stade :
- une symétrie globale commune expliquant les trois tenseurs ;
- une équivalence par permutation ou conjugaison orthogonale ;
- une interprétation mécanique ou physique de ces dégénérescences.

Cette note est un rapport de résultats, pas une preuve d'un théorème général sur les 39 tenseurs.
