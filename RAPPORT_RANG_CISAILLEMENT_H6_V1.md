# DODECA — Rang sous cisaillement affine

Date : 9 décembre 2026

## 1. Objet

On étudie la matrice de couplage restreinte

\[
Y(s)=X(s)B_{H_6},
\]

où \(X(s)\) est construite à partir des champs \(E_g\) et \(T_{2g}\), transportés par le cisaillement affine, et où \(B_{H_6}\) est la base exacte de l'espace \(H_6\).

Le paramètre réel du cisaillement est \(s\).

## 2. Construction géométrique

La transformation affine est

\[
A_s=
\begin{pmatrix}
1&s&0\\
0&1&0\\
0&0&1
\end{pmatrix}.
\]

Le transport du gradient est

\[
H=A_sGA_s^{-1},
\qquad S=H+H^T.
\]

Les dimensions vérifiées sont :

- 20 champs \(E_g\) ;
- 39 champs \(T_{2g}\) ;
- \(X(s)\) de dimension \(20\times39\) ;
- \(B_{H_6}\) de dimension \(39\times6\), de rang exact 6 ;
- \(Y(s)\) de dimension \(20\times6\).

## 3. Vérification symbolique directe

Le calcul exact de \(Y(s)=X(s)B_{H_6}\) donne trois colonnes identiquement nulles :

\[
\operatorname{col}_1(Y)=
\operatorname{col}_4(Y)=
\operatorname{col}_5(Y)=0.
\]

Donc

\[
\operatorname{rang}Y(s)\leq3.
\]

Le mineur retenu utilise les lignes 1, 3, 4 et les colonnes 2, 3, 6.

Son déterminant calculé directement est

\[
\Delta(s)=\frac{s^3}{D}
\left(A(s^2)\sqrt{1+s^2}+C(s^2)\right),
\]

avec

\[
D=64227208629665103750.
\]

Les polynômes sont

\[
\begin{aligned}
A(t)={}&5270377863515625t^4\\
&+1653715112988865644t^3\\
&+4708479464737745194t^2\\
&+517900418292545316t\\
&-511220025438502464,
\end{aligned}
\]

et

\[
\begin{aligned}
C(t)={}&197537553773213925t^4\\
&+6766474249537485331t^3\\
&+3148542061704737234t^2\\
&-262290405573294084t\\
&+511220025438502464.
\end{aligned}
\]

La comparaison symbolique entre le déterminant recalculé et cette formule a donné exactement :

`ECART AVEC LA FORMULE ANNONCÉE : 0`

`EGALITE EXACTE : True`

Les colonnes identiquement nulles obtenues sont `[1, 4, 5]`.

## 4. Identité polynomiale auxiliaire

L'identité exacte vérifiée est

\[
C(t)^2-(1+t)A(t)^2=-t^2P(t),
\]

où

\[
\begin{aligned}
P(t)={}&27776882824235523940484619140625t^7\\
&-21561901219765631232462893955390000t^6\\
&+128570472013278907919295222873353886t^5\\
&-28666253394615789081522238952652344353t^4\\
&-3049697074208650959260331534361489992t^3\\
&+20497807255883026905087630975634644072t^2\\
&-6626344263150359370929026213899511056t\\
&-8363431032854036513790037394540581632.
\end{aligned}
\]

## 5. Contrôles de Sturm exacts

Le certificat corrigé donne les nombres de racines positives suivants :

| Polynôme | Nombre de racines positives |
|---|---:|
| \(A\) | 1 |
| \(C\) | 0 |
| \(P\) | 1 |

Pour \(P\), les évaluations exactes donnent

\[
P(771)<0,\qquad P(772)>0.
\]

Son unique racine positive \(t_0\) vérifie donc

\[
771<t_0<772.
\]

Pour \(A\), le contrôle exact supplémentaire donne

\[
A(771)=2623061380482220940691306435>0
\]

et

\[
N_{]771,+\infty[}(A)=0.
\]

Ainsi \(A(t)>0\) pour \(t\geq771\).

Comme \(C(0)>0\) et \(C\) n'a aucune racine positive, on a également

\[
C(t)>0\qquad(t>0).
\]

## 6. Non-annulation du mineur

Posons

\[
F(t)=A(t)\sqrt{1+t}+C(t).
\]

Supposons \(F(t)=0\) pour un \(t>0\). Alors

\[
C(t)=-A(t)\sqrt{1+t}.
\]

L'identité polynomiale donne alors

\[
-t^2P(t)=0.
\]

Comme \(t>0\), il vient \(P(t)=0\). L'unicité de la racine positive de \(P\) impose \(t=t_0\), avec \(771<t_0<772\).

Sur cet intervalle, \(A(t_0)>0\) et \(C(t_0)>0\). L'identité donne

\[
C(t_0)^2=(1+t_0)A(t_0)^2.
\]

Les deux termes étant positifs,

\[
C(t_0)=A(t_0)\sqrt{1+t_0}.
\]

Donc

\[
F(t_0)=2C(t_0)>0,
\]

ce qui contredit \(F(t_0)=0\).

Ainsi

\[
F(t)\neq0\qquad(t>0).
\]

Par conséquent,

\[
\Delta(s)\neq0\qquad(s\neq0).
\]

## 7. Conclusion

Le mineur non nul établit

\[
\operatorname{rang}Y(s)\geq3
\qquad(s\neq0).
\]

Les trois colonnes identiquement nulles établissent la majoration opposée.

Le calcul exact à \(s=0\) donne \(Y(0)=0\).

On obtient donc

\[
\boxed{
\operatorname{rang}(X(s)B_{H_6})=
\begin{cases}
0,&s=0,\\
3,&s\neq0.
\end{cases}
}
\]

Cette conclusion vaut dans le cadre précis des champs, de la matrice de couplage et de la base \(H_6\) définis par les fichiers de calcul.

## 8. Traçabilité

Certificat de Sturm corrigé :

`CERTIFICAT_STURM_H6_CORRIGE_20261209_153729.txt`

SHA-256 :

`16244b35e5bd47d5add2b97a356ab32879bf463a3b658316e6d325bf37dda6e1`

Fichiers de calcul utilisés :

- `TEST_CISAILLEMENT_AFFINE_V1.py`
- `TEST_CISAILLEMENT_H6_PARAM_V1.py`
- `BASE_INTERSECTION_6_20261205_100444.txt`

Contrôle direct du mineur :

`EGALITE EXACTE : True`

Aucun des fichiers de calcul existants n'a été modifié lors du contrôle symbolique.

## 9. Portée

Le résultat établit une propriété exacte de rang pour le modèle géométrique construit et la base \(H_6\) considérée.

Il ne démontre pas automatiquement une propriété universelle de toutes les déformations du dodécaèdre. L'interprétation géométrique des trois directions activées et des trois directions restant dans le noyau constitue la suite naturelle de l'étude.

**Statut : démonstration algébrique exacte dans le cadre du modèle étudié.**
