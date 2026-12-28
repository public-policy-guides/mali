# Dépouillement hors ligne — retraites (INPS, CRM/CMSS) et droits d'accises (ISCP, TIPP) du Mali

Date : 2026-12-03. Travail entièrement hors ligne : corpus `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/` (PDF) + index FTS5
`corpus_cache.db` (`textes_fts`) + OCR `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/ocr/`. Méthode :
`socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md`. Aucune affirmation sans fascicule +
page imprimée. **Aucune source non nationale utilisée** : ce que le corpus ne prouve pas reste
`a_reconstituer`. Vérifié contre le catalogue (corpus local + `sources/citations-jo.yml`) le 2026-12-03.

Livrables : `dispositifs/retraites.yml` (11 étapes) et `dispositifs/droits-accises.yml` (15 étapes),
tous deux validés par `socle.dispositif.charger` ; 33 entrées ajoutées à `sources/citations-jo.yml`
(YAML relu et rechargé ; `ppg-corpus verify` non utilisé).

## A. Retraites

| Régime | Paramètre | Valeur | Texte | J.O. / page |
|---|---|---|---|---|
| INPS | conditions | 53 ans + 13 ans d'activité cotisée ; allocation uniforme dès 6 ans | Loi 03-036, art. 143, 147 | n°01/2004, p. 3-4 |
| INPS | âge de liquidation | 58 ans ; anticipation 53-55 ans avec abattement 5 %/an ; sans abattement à 55 ans (effet 1-1-2003) | Lois 03-036 art. 144 ; 06-008 art. 144 | n°01/2004, p. 3 ; n°06/2006, p. 208 |
| INPS | salaire de référence | 1/96 des rémunérations cotisées des 8 dernières années | Loi 03-036, art. 156 | n°01/2004, p. 4 |
| INPS | taux | 26 % + 2 % par 12 mois « au-delà de 120 mois » si > 156 mois | idem | idem |
| INPS | plancher | salaire moyen ≥ « SMIG annuel × 2 » (libellé imprimé) | idem | idem |
| INPS | revalorisations | 1-10-2005 : 13/15/6/3,5/2,5/2,15 % par tranches ; +5 % en 2008, 2015, 2019, 2020, 2021 | Décrets 06-445, 08-197, 2015-0793, 2019-0286 | n°33/2006 p. 1296 ; n°21/2008 p. 808 ; n°55/2015 p. 2167 ; n°13/2019 p. 460-461 |
| Privé (Code du travail) | âge de la retraite | 58 ans (2003) ; 60 ans cat. A / 58 ans B-E (2012, 2019) | Lois 03-037, 2011-079, 2019-025 | n°01/2004 p. 4 ; n°52/2011 p. 2043 ; n°21/2019 p. 780-781 |
| Fonctionnaires | limite d'âge | 55/58/59/62 ans (2002) → 58/61/62/65 ans (2019) selon C/B1/B2/A | Lois 02-053 art. 111-112 ; 2019-024 | n°36/2002 p. 1412 ; n°21/2019 p. 778 |
| CMSS (2019) | calcul | moyenne des 5 dernières années ; 2 %/annuité ; max 40 annuités ; ancienneté 27 ans (fonct.) / 25 ans (mil.) ; proportionnelle 15 ans, ≥ 30 % | Loi 2018-053 art. 20-22 ; décret 2018-0707 art. 4-6 | n°32/2018 p. 1277 ; n°39/2018 p. 1546 |
| CMSS | parlementaires | 8 %/annuité, plafond 80 % de l'indemnité | Loi 2018-053 art. 103-104 | n°32/2018 p. 1284 |
| CMSS | complémentaire | capitalisation, 1 % obligatoire, rente viagère | Décret 2021-0768 art. 7-21 | n°35/2021 p. 1404-1405 |
| CRM (avant 2019) | tout | **non trouvé** (ordonnances 79-7 et 33/CMLN hors corpus) | — | — |

Requêtes FTS : `"pension de vieillesse"` (0) ; `revalorisation AND pensions` ; `revalorisees AND (INPS OR
"prevoyance sociale" OR CMSS)` ; `"limite d age" AND "categorie A"` ; `"02-053" AND "article 111"` ;
`"06-008"` ; `"code de prevoyance sociale" AND modification` ; `"pension minimum" OR "pension minimale"`
(0) ; `"annuites liquidables"` (seulement 2018-32 et 2018-39) ; `"79-7" AND modification` ;
`"2011-079"` ; `"L.60"`.

## B. Droits d'accises (ISCP, TIPP)

Lignée de l'ISCP (taux ad valorem ; base = valeur en douane ou CA HT) :

| Effet | Texte | Cola | Boissons non alc. | Alcools | Tabacs | Autres |
|---|---|---|---|---|---|---|
| 1999 | Loi 99-012 (n°11/1999 p. 417-423, OCR vérifié) | 20 % | 10 % | 50 % | 20 % | intrants agr. 5 %, sel 50 %, essences 128 %, gazole 93 %, aviation 28 %, fuel 5 %, huiles 13 %, véhicules 10 %, munitions 20 %, mines 3 % |
| 2000 | Décrets 00-223, 00-330 (OCR vérifié) | | | | | engrais/pesticides 0 %, sel 10 %, voitures 8703 0 % |
| 07/2001 | Loi 01-064 (n°20/2001 p. 773-774) | 20 % | 10 % | 50 % | 20 % | sel 10 %, huiles 13 %, munitions 20 % ; carburants → TIPP |
| 10/2001 | Loi 01-084 (n°28/2001 p. 1088) fourchettes | 10-30 | 0-20 | 10-45 | 10-40 | parfums 5-15, munitions 15-45, mines 0-3 |
| 2002 | Décret 02-329 (n°21/2002 p. 818-819) | 20 % | 10 % | 45 % | 25 % | parfums 15 %, munitions 45 % |
| 2004 | Loi 04-009 (n°05/2004 p. 170-171) fourchettes | 10-30 | 0-20 | 10-45 | 10-40 | armes et munitions 15-45 |
| 2005, 2007 | Décrets 05-036, 07-370 | 20 % | 10 % | 45 % | 25 % (gamme 2 : 20 %, gamme 3 : 15 %) | armes/munitions 40 % |
| 2012 | Décret 2012-278 | 20 % | 10 % | 45 % | 25/20/15 % | sachets 5 %, marbre 5 %, or 5 %, véhicules ≥ 13 CV 5 % |
| 03/2015 | Décret 2015-0188 | 20 % | (non imprimé) | 50 % | 32 % (gamme 3 : 22 %) | sachets 10 % |
| 08/2015 | Ord. 2015-024 (240 A) + décret 2015-0548 | 20 % | 12 % | 50 % | 32/22 % | armes 40 %, sachets 10 %, marbre/or 5 %, véhicules 5 % |
| 2018 | Décrets 2018-0323, 2018-0738 | 20 % | 12 % | 50 % | 32/22 % | véhicules ≥ 13 CV 10 % |
| 2022 | Décret 2022-0555 | 20 % | jus 12 %, eaux sucrées 10 %, énergisantes 15 % | 50 % | 37 % (gamme 3 : 27 %) | café 10 %, bouillons 10 %, cosmétiques 10 %, véhicules 10 % |
| 2025 | Ord. 2025-015 (fourchettes) + décret 2025-0732 | 10-30 | 5-20 / 10-20 | 20-50 | (240 A) | **taux 2025 : annexe non publiée** |

TIPP : créée par la loi 01-064 (taxe spécifique au volume ou au poids, taux par arrêté). Premier barème
lu : arrêté 01-1958 du 10 août 2001 (n°01/2003 p. 31-32), par axe d'approvisionnement. Série 2003-2020
(arrêtés repérés dans mali-2003-01, 2004-09, 2004-10, 2004-27, 2004-31, 2005-04, 2005-11, 2005-28,
2005-35, 2006-01, 2006-06, 2009-43, 2014-42, 2020-19) non dépouillée.

Requêtes FTS : `"impot special sur certains produits"`, `ISCP`, `"taux de l impot special" OR "impot
special dit"` (liste fermée de 26 fascicules, tous les textes de taux examinés), `"article 240" OR "240 A"
OR "240 (nouveau)"`, `"2018-0323"`, `(bouillons OR cafe OR energisantes) AND (ISCP OR "impot special")`,
`"taxe interieure sur les produits petroliers"`, `TIPP AND (taux OR fixant)`.

## Vérification visuelle (règle OCR)

Rendus `pdftoppm -r 100-150 -gray` : mali-1999-11 p. 418-422 et en-tête p. 423 ; mali-2000-19 p. 725 ;
mali-2000-25 p. 972 ; mali-2001-20 p. 773-774 ; mali-2001-28 p. 1088. **Erreurs OCR corrigées** :
gazole 9 % → **93 %**, huiles et graisses 1 % → **13 %**, munitions 2 % → **20 %** (1999) ; numéro de
page « 433 » → 423. Couches natives contrôlées à l'image pour les cellules fusionnées : mali-2015-18
p. 703, mali-2015-39 p. 1531-1532, mali-2018-15 p. 597, mali-2022-31 p. 1243 et 1245.

## Fascicules lus (34 distincts)

Retraites (15) : mali-2002-36, 2004-01, 2004-23, 2006-06, 2006-33, 2008-21, 2011-52, 2015-55,
2017-43 (écarté : statut des enseignants-chercheurs), 2018-32, 2018-39, 2019-13, 2019-21, 2021-35,
2008-01 (écarté pour les retraites : ordre du jour du Conseil des ministres).
Accises (20) : mali-1999-11, 2000-19, 2000-25, 2001-20, 2001-28, 2002-21, 2003-01, 2004-05, 2005-14,
2008-01, 2012-24, 2015-18, 2015-35, 2015-39, 2018-15, 2018-40, 2020-19, 2022-31, 2025-09, 2025-31.
Vus seulement en extrait FTS (non lus) : 2003-10, 2017-26 (retraites) ; 2001-12, 1999-23, 2012-26
(ISCP minier 3 % des codes miniers).

## Restes (versés au backlog)

1. **INPS avant 2003** : Code de prévoyance sociale 99-041 (rédaction initiale des art. 143-158) et
   régime antérieur hors corpus. Interprétation des incohérences imprimées de l'art. 156 (120/156 mois ;
   « SMIG annuel × 2 ») et du montant minimal de l'allocation (art. 156 al. 3) : à confronter à une
   édition consolidée nationale du Code.
2. **Articulation** des âges du Code du travail (L.60) et de l'âge de liquidation de 58 ans (CPS art.
   144) ; textes INPS postérieurs à 2006 sur les conditions d'âge non trouvés.
3. **CRM avant 2019** : ordonnances 79-7/CMLN (1979) et 33/CMLN (1971), loi 95-071 (parlementaires) —
   annuités, taux, durées, salaire de référence. Pension minimale et revalorisations CRM/CMSS : aucun
   texte au corpus. Limites d'âge des militaires par grade non dépouillées. Arrêté de revalorisation de
   la rente complémentaire (décret 2021-0768, art. 21) non trouvé.
4. **ISCP avant 1999** (texte d'institution, CGI 1970) ; **art. 240 du CGI 2006** et loi l'ayant
   modifié (« 240 nouveau » visé en 2012 et 2022 : extension au café, bouillons, cosmétiques) non
   trouvés ; fourchette des tabacs (240 A) après 2015.
5. **Annexe du décret 2025-0732** (taux 2025) non publiée dans mali-2025-31 : chercher un rectificatif
   ou une publication séparée.
6. **TIPP** : série des arrêtés 2003-2020 (taux par axe) à dépouiller ; annexes parfois non publiées
   (arrêté 2020-2177). Unité monétaire du barème 2001 non écrite.
7. Ligne « vins ordinaires > 12° » de la loi 99-012 renvoyant à un taux non imprimé ; ligne « boissons
   gazeuses — autres » sans taux dans le décret 2015-0188 ; coquille probable « 4 % » (93 05 10) dans
   le décret 05-036.
8. Hors périmètre, non traités : ISCP des codes miniers (3 %), taxe ad valorem minière, directives
   UEMOA d'harmonisation des accises (source régionale, non dépouillée).
