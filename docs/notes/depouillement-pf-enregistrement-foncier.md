# Dépouillement hors ligne — prestations familiales, droits d'enregistrement, taxe foncière (Mali)

Date : 2026-12-03. Travail entièrement hors ligne : corpus `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/` (PDF) + index FTS5
`corpus_cache.db` (`textes_fts(fascicule, texte)`) + OCR `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/ocr/`. Méthode :
`socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md`. Aucune affirmation sans fascicule +
page ; pages citées = pages imprimées du J.O. Aucun PDF modifié.

**Règle de sources** : textes nationaux uniquement (J.O.). **Aucune source non nationale n'a été
utilisée** ; ce que le corpus ne prouve pas reste `a_reconstituer`. Lacunes vérifiées contre le
catalogue du corpus (`corpus_cache.db`, table `fascicules` : 1 077 indexés, 156 OCR, 561 absents)
le 2026-12-03.

Livrables : `dispositifs/prestations-familiales.yml` (8 étapes), `dispositifs/droits-enregistrement.yml`
(9 étapes), `dispositifs/taxe-fonciere.yml` (6 étapes), tous validés par `socle.dispositif` ;
23 entrées ajoutées à `sources/citations-jo.yml` (bloc « Prestations familiales, droits
d'enregistrement, taxe foncière »).

## A. Prestations familiales

| Étape | Montants / règles | Texte | J.O. / page |
|---|---|---|---|
| 1997 (fonctionnaires partis volontairement) | AF pour les enfants nés avant le départ ; pas de montant | Loi 98-044 | n°23/1998, p. 1013 (OCR, vu à l'image) |
| 1er avril 2003 (INPS) | prime de 1er établissement 9 155 ; prénatale 915/mois ; maternité 915/mois ; AF 1 000 FCFA/mois | Décret 03-110 | n°10/2003, p. 2166-2167 |
| 2003-2004 (conditions) | AF maintenues aux pensionnés ; assurés volontaires : 2 trimestres, enfants de 1 à 14 ans (18 apprentissage, 21 études/infirmité), versements prénatal / maternité | Loi 03-036 ; décret 04-567 art. 20-34 | n°01/2004, p. 3-4 ; n°09/2005, p. 330-331 (OCR, vu à l'image) |
| 1er juillet 2008 | 1 500 FCFA/mois/enfant (visas : fonctionnaires seulement) | Décret 08-530 | n°44/2008, p. 1728-1729 |
| 1er juillet 2015 | 3 500 FCFA/mois/enfant ; 4 000 si handicap (visas : fonctionnaires + Code du travail + Code de prévoyance sociale) | Décret 2015-0362 | n°25/2015, p. 972 |
| 2016-2018 (fonction publique) | renvoi au statut général ; AF ajoutées aux pensions | Décret 2016-0415 art. 31-32 ; loi 2018-053 art. 26 | n°27/2016, p. 1068 ; n°32/2018, p. 1277 |
| Fiscalité | AF affranchies de l'ITS | Loi 99-011, art. 3 CGI | n°10/1999, p. 362 |

## B. Droits d'enregistrement et de timbre

| Étape | Taux | Texte | J.O. / page |
|---|---|---|---|
| 1er avril 1999 | mutations d'immeubles 15 % (7 % habitation sans titre foncier ; 5 % banques après adjudication) ; actes de sociétés (constitution, prorogation, augmentation de capital, fusion, cessions de titres) droit fixe 6 000 F ; créances 2 % ; marchés 3 % ; timbre export or/coton 600 F/50 000 puis 3 000 F/500 000 | Loi 99-011, art. 659, 659 bis, 671, 761, 790, 796, 810, 993 | n°10/1999, p. 391-392 (OCR, vu à l'image) |
| 17 sept. 2001 | baux à durée limitée 3 % ; crédit-bail droit fixe 6 000 F | Loi 01-084, art. 782, 790 | n°28/2001, p. 1089 (OCR, lu à l'image) |
| 10 déc. 2001 | logements : 2 % ≤ 8 M ; 5 % ≤ 15 M ; 10 % ≤ 30 M ; 15 % au-delà ; plafond 5 % promoteurs ; sûretés 0,2 % + 0,1 % | Loi 01-105, art. 14-20 | n°34/2001, p. 1327-1328 (OCR, vu à l'image) |
| 18 janv. 2002 | papier timbré 6 000 / 3 000 / 1 500 F | Loi 02-005, art. 927 | n°03/2002, p. 88 |
| 31 mai 2010 | art. 270 CGI : 15 %, 7 % étendu au crédit-bail et aux immeubles d'exploitation | Loi 10-014 | n°28/2010, p. 1093-1094 (OCR, vu à l'image) |
| 30 juil. 2015 | timbre proportionnel 0,60 % (0,33 % transferts à l'étranger) | Ordonnance 2015-019, art. 373-425 | n°35/2015, p. 1373 |
| 17 mars 2025 | timbre export produits miniers et coton 1,2 % puis 0,6 % | Ordonnance 2025-015, art. 425 | n°09/2025, p. 339-340 |

Remarque : les articles 659 (1999) et 270 (2010) visent littéralement les « biens immeubles
domaniaux » (mot vérifié à l'image) ; la portée de ce qualificatif est à éclaircir avec le texte
intégral du CGI.

## C. Taxe foncière

| Étape | Règles | Texte | J.O. / page |
|---|---|---|---|
| avant 2011 | taxe des biens de mainmorte attestée (exonérations d'agrément), taux inconnu ; IRF 15 % (dur) / 10 % (banco) sur le revenu brut foncier, revenus 1998 | Arrêtés d'agrément ; loi 99-011 art. 80-102 | n°10/2003, p. 2185-2186 ; n°10/1999, p. 366-368 (OCR, vu à l'image) |
| 2000 | aucune taxe foncière parmi les ressources des collectivités | Loi 00-044, art. 5 | n°20/2000, p. 785-786 (OCR) |
| 15 juillet 2011 | création : bâti + terrains nus commerciaux/industriels ou détenus depuis plus de 3 ans ; 13 exonérations (dont résidence occupée par le propriétaire) ; assiette valeur locative ; **taux 3 %** ; produit aux collectivités 60/25/15 % (commune/cercle/région) | Lois 2011-034, 2011-035, 2011-036 | n°35/2011, p. 1363-1368 |
| 2018 | continuité (art. 9, 10, 13 de 2011-036 modifiés) | Loi 2018-062 | n°42/2018, p. 1659 |
| 4 sept. 2026 | répartition 75 % commune / 25 % région ; 100 % District de Bamako | Ordonnance 2026-022 | n°21/2026, p. 863-867 |

## Requêtes utilisées

- FTS : `"allocations familiales" AND (montant OR taux) AND enfant*` ; `"taux des allocations familiales"` ;
  `"par enfant"` ; `"premier etablissement" OR "allocation familiale"` ; `"98-044"` ;
  `"allocation prenatale" OR … "conge de maternite"` ; `"prestations familiales" AND (revalorisation …)`.
- Le tokeniseur FTS ne coupe pas l'apostrophe typographique : `"code de l enregistrement"` ne renvoie
  rien ; utiliser `"l’enregistrement"` ou passer par des regex Python sur `textes_fts.texte`
  (motifs : `droits? de mutation`, `translatifs de propriété … %`, `assujettis à un droit de \d`,
  `droit fixe`, `ce droit est ramené`, `droit de timbre … F`).
- Foncier : `"taxe fonciere" OR "contribution fonciere" OR "impot foncier" OR "proprietes baties" OR
  "biens de mainmorte"` ; `"185-L"` ; `"00-044" OR "96-051" OR "96-058"`.

## Fascicules lus (26)

En détail : mali-1998-23, 1999-10, 2000-20, 2001-28, 2001-34, 2002-03, 2003-10, 2003-21, 2004-01,
2005-09, 2008-44, 2010-28, 2011-35, 2012-27, 2015-22, 2015-25, 2015-35, 2016-27, 2018-32, 2018-42,
2025-09, 2026-21 ; contrôlés et écartés : 2019-28 (taxe foncière citée dans une nomenclature),
2016-41 / 2022-11 / 2023-07 (statuts militaires, maintien des AF sans montant).

Vérification visuelle (pdftoppm 150 dpi) : mali-1998-23 p. 1013 ; 1999-10 p. 368, 391, 392 ;
2001-28 p. 1089 ; 2001-34 p. 1327-1328 ; 2005-09 p. 330-331 ; 2010-28 p. 1093-1094. Tous les
chiffres conformes ; pour 2001-28 la couche OCR est tronquée et la lecture s'est faite sur l'image.

## Restes (versés au backlog)

1. **PF — régime général INPS** : montants et conditions du Code de prévoyance sociale (loi 99-041)
   et des textes antérieurs à 2003 hors corpus ; montants prénatal/maternité/prime après 2003 non
   trouvés ; champ du décret 08-530 (INPS ou seulement fonctionnaires ?) à trancher ; montants après
   2015 à contrôler sur les fascicules 2019-2026 absents.
2. **Enregistrement — CGI 1970 et CGI 2006** : rédaction d'origine (1970) et livre de l'enregistrement
   du CGI 2006 (publié par extrait) absents : taux des baux, actes de sociétés et sort du barème
   « habitation » (loi 01-105) après 2007 à reconstituer ; portée de « immeubles domaniaux ».
3. **Taxe foncière** : arrêtés d'application (terrains nus, valeur locative) et première année
   d'imposition ; continuité du taux de 3 % après 2018 ; taux et assiette de la taxe des biens de
   mainmorte ; situation du District de Bamako de 2011 à 2026 (loi 96-058).
4. **Index** : mali-2001-34 est marqué `telecharge` alors que son OCR existe (à réindexer).
