# DODECA — audit de clôture et raccord des sources

Date de l'audit : 21 novembre 2026  
Nature : revue statique des sources récupérées ; aucune exécution des scripts du projet.

## 1. Décision scientifique conservée

La conclusion de reprise du chantier est **\(\boxed{\mu=0}\)**.

Elle repose, selon le dossier et la confirmation de l'utilisateur, sur :

- \(A=D+\frac15 B\) ;
- le spectre généralisé annoncé de \((D,B)\) : \(-\frac15\) de multiplicité 4, \(\frac3{10}\), \(\frac45\) ;
- le spectre correspondant de \((A,B)\) : 0 de multiplicité 4, \(\frac12\), 1 ;
- la positivité de \(B\) sur le quotient/domaine considéré ;
- la semi-définie positivité de \(A\) sur le domaine admissible ;
- l'existence d'un état admissible non nul dans \(\ker A\cap S_\mu\), avec \(H>0\), donnant \(E_1/H=0\).

Ces éléments sont conservés comme résultats établis dans le dossier ; le présent audit ne les recalcule pas.

**Distinction impérative :** les scripts B1/B2 examinés ci-dessous ont pour objet de certifier ou réfuter le seuil \(\mu\geq1/5\), sous prémisses structurelles. Ils ne constituent pas, à eux seuls, la preuve de \(\mu=0\). Si le domaine et la définition de \(\mu\) sont identiques, \(\mu=0\) exclut \(\mu\geq1/5\). Le statut attendu de cette ancienne piste de seuil ne doit donc pas être présenté comme une certification positive de \(\mu\geq1/5\).

## 2. Sources effectivement récupérées et empreintes recalculées

Les empreintes ci-dessous ont été recalculées sur les octets des fichiers matérialisés depuis la Bibliothèque.

| Fichier | Octets | Lignes | SHA-256 |
|---|---:|---:|---|
| `DODECA_BORNE_ENERGETIQUE_EXACTE_V3_3_19_PARTIE_B1.py` | 40 381 | 508 | `060899c3bcb6dad87e44132784151bec5354735907113785d6916764d13ae230` |
| `DODECA_BORNE_ENERGETIQUE_EXACTE_V3_3_18_PARTIE_B2.py` | 73 318 | 1 056 | `e0b561dd41ebfaeb3a546b14d7d8f7e7b0ae7e53d4a5e8bd827aa24cb8a91683` |
| `DODECA_BORNE_ENERGETIQUE_EXACTE_V3_3_18_PARTIE_B1.py` (branche antérieure) | 40 381 | 508 | `6591b0cb398f516079612a3484765fe7e0a7a6385129dbab34001856d38386c5` |
| `DODECA_BORNE_ENERGETIQUE_EXACTE_V3_3_17_PARTIE_B2.py` (branche antérieure) | 73 315 | 1 056 | `4c9ebd5b9a382121089ebcc1b616bf117ebab16c407809ea0028745d75fe79eb` |
| `DODECA_BORNE_ENERGETIQUE_EXACTE_V3_3_13_PARTIE_B2.py` (branche historique) | 67 185 | 929 | `812a20f840215df480a5e6cc73412bd59ee7408ce2d022f7a8edd3ce583c377c` |

Les cinq fichiers ci-dessus passent l'analyse syntaxique Python (`ast.parse`). Cela atteste uniquement que leur syntaxe est analysable ; cela ne vaut ni import, ni exécution, ni validation mathématique.

## 3. Raccord statique de la paire B1 V3.3.19 / B2 V3.3.18

**Résultat : raccord d'interface cohérent statiquement.**

- B2 V3.3.18 importe explicitement A V3.3.7 et B1 V3.3.19.
- B1 V3.3.19 annonce explicitement B2 V3.3.18 comme partenaire attendu.
- Les deux côtés vérifient les mêmes noms de fichiers pour A, B1 et B2 dans leur chaîne de provenance.
- B1 construit un état explicite de 51 clés, puis ajoute 7 clés diagnostiques/contractuelles.
- L'audit statique de B2 énumère 52 clés consommées : **aucune n'est absente** de l'état construit par B1.
- Toutes les clés obligatoires déclarées par le contrat B1 sont présentes dans l'état construit.
- B2 contrôle aussi les cinq champs de `ldl_detail`, les statuts d'archives, les sections et les types stricts requis.

La paire est donc cohérente au niveau des imports, des chemins attendus et du contrat de données visible dans les sources. Cette conclusion reste une revue statique : les contrôles d'exécution et la provenance réelle sur le poste de calcul n'ont pas été rejoués.

## 4. Historique des branches : ne pas fusionner

- B1 V3.3.18 est explicitement une correction indépendante dérivée de B1 V3.3.12.
- B1 V3.3.19 est cette même branche indépendante avec mise à jour des références de version et du partenaire B2 attendu. Le diff observé porte sur l'identité de version, les chemins, les noms de sortie et les commentaires de version ; il ne constitue pas une reconstitution de B1 V3.3.13 historique.
- B2 V3.3.17 importe B1 V3.3.13.
- B2 V3.3.18 bascule explicitement vers B1 V3.3.19 et met à jour les identifiants de provenance et d'archivage.

**La paire de référence statique actuellement récupérée dans la Bibliothèque est donc B1 V3.3.19 + B2 V3.3.18, avec A V3.3.7 comme dépendance attendue.** Elle doit être identifiée comme branche indépendante corrigée, et non comme continuité byte-à-byte de B1 V3.3.13.

## 5. Réserves restantes, exactement délimitées

1. **A V3.3.7 :** l'utilisateur a transmis le fichier complet en trois parties ; taille et SHA historiques rapportés : 42 090 octets, 760 lignes, SHA-256 `2da8e5140dafecd96ffab68c723abdf2d0d9a2b95352ccc113458276ee1f7fdb`. Le fichier complet n'a pas été retrouvé comme objet unique dans la Bibliothèque au cours de cette revue. La transmission historique n'est pas remise en cause ; l'empreinte n'a pas été recalculée ici sur le flux original complet.
2. **B1 V3.3.13 :** le code source historique exact n'a pas été retrouvé comme fichier exploitable dans la Bibliothèque. B2 V3.3.13 et B2 V3.3.17 le référencent, mais ne remplacent pas la source B1 manquante.
3. **Commentaires périmés :** B1 V3.3.19 conserve un commentaire historique indiquant que B2 V3.3.11 ne consommerait pas `ldl_detail` / `corroboration_archives` / `provenance_detail` / `contrat_state`. Ce commentaire est périmé pour B2 V3.3.18, qui consomme effectivement `ldl_detail` et contrôle ces éléments. B2 V3.3.18 contient également au moins un commentaire de version disant « B2 V3.3.19 exécutée » alors que le chemin et le contrôle effectifs ciblent V3.3.18. Ce sont des défauts documentaires, pas une incompatibilité d'interface démontrée.
4. **Exécution :** aucune des sources du projet n'a été exécutée dans cet audit. Les rapports de calcul, tests négatifs, reçus et attestations éventuels doivent rester qualifiés selon leur provenance d'origine ; ils ne sont pas reproduits par cette revue.
5. **Données d'entrée :** les CSV, JSON et archives NPZ utilisés par B1 ne sont pas tous récupérés ici avec leurs octets et leurs empreintes. La provenance effective des données ne peut donc pas être authentifiée dans ce rapport.

## 6. Conclusion de clôture de cette revue

- **Conclusion mathématique du chantier :** \(\mu=0\), conservée comme résultat établi dans le dossier.
- **Paire logicielle actuelle récupérée :** B1 V3.3.19 + B2 V3.3.18, raccord statique cohérent.
- **Branche historique V3.3.13 :** non reconstituée ; ne pas la substituer à la branche indépendante.
- **Validation dynamique de la paire actuelle :** non effectuée.
- **Authentification complète de la chaîne A + B1 + B2 + données :** non terminée, faute de récupération de tous les octets sources et données d'entrée.

Aucun script source n'a été modifié. Aucun script du projet n'a été exécuté. Ce document est un rapport d'audit statique créé séparément, sans écraser les versions existantes.
