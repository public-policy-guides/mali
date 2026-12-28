# Dépouillement hors ligne — cotisations sociales du Mali (INPS, AMO/RAMU, CMSS)

Date : 2026-12-03. Travail entièrement hors ligne : corpus `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/` (PDF) +
index FTS5 `corpus_cache.db` (`textes_fts(fascicule, texte)`) + OCR `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/ocr/`.
Méthode : `socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md`. Aucune affirmation sans
fascicule + page. Les pages citées sont les pages imprimées du J.O.

**Règle de sources** : textes nationaux uniquement. **Aucune source non nationale (CLEISS, FMI,
Banque mondiale…) n'a été utilisée** : ce que le corpus ne prouve pas reste `a_reconstituer`.

Livrables : `dispositifs/cotisations-sociales.yml` (9 étapes, validé par `socle.dispositif`),
18 entrées ajoutées à `sources/citations-jo.yml`.

## Lignée reconstituée

| Régime | Taux | Texte | J.O. / page |
|---|---|---|---|
| INPS, régime général salariés | **non trouvé** (Code 99-041 hors corpus) ; seul indice : maladie INPS 2 % patronal avant l'AMO | Décret 10-578, art. 5 al. 2 | n°48/2010, p. 1894 |
| INPS, assurance volontaire (non-salariés) | PF 8 %, maladie 2 %, AVID 9 % (assuré seul) ; 5 classes de revenu trimestriel | Loi 99-047 ; décret 04-567 art. 9-10 | n°04/2000, p. 129 ; n°09/2005, p. 328-329 (OCR, vérifié à l'image) |
| AMO (depuis 2010) | salarié 3,06 % ; employeur privé 3,50 % ; État employeur 4,48 % ; pensionnés 0,75 % ; volontaires 6,56 % ; assiette totale, sans plafond, plancher SMIG | Loi 09-015 art. 44 ; décret 09-552 art. 106, 110 ; décret 10-578 art. 3-7 | n°30/2009, p. 1168 ; n°47/2009, p. 1867 ; n°48/2010, p. 1894 |
| RAMU (2018/2022) | pas de nouveau taux ; assiette totale, plancher SMIG, part ouvrière ≤ 50 % | Loi 2018-074 art. 41 ; décret 2022-0018 art. 107, 121, 133 | n°32/2020, p. 1293 ; n°03/2022, p. 93-96 |
| Pensions fonctionnaires CRM (→ 2018) | 12 % = 4 % retenue + 8 % employeur (attestation indirecte : arrêtés de détachement) | Arrêtés de détachement 2004 et 2013 | n°08/2007, p. 288 ; n°29/2014, p. 1146 |
| Pensions CMSS (depuis 2019) | fonctionnaires/militaires 4 % + abondement État 13 % ; parlementaires 12 % + 16 % | Loi 2018-053 art. 6 ; décret 2018-0707 art. 3, 7, 9 | n°32/2018, p. 1276 ; n°39/2018, p. 1546 |
| Retraite complémentaire CMSS | 1 % obligatoire (assuré seul) + part facultative non plafonnée | Décret 2021-0768 art. 11-13 | n°35/2021, p. 1405 |
| AT/MP agents publics (CMSS) | 1,5 % employeur, rémunération brute hors allocations familiales | Loi 2017-020 art. 8 ; décret 2017-1001 art. 22-23 | n°26/2017, p. 1020 ; n°52/2017, p. 2055 |
| Cotisation emploi ANPE/ONEF | 1 % de la masse salariale, employeur, recouvrée par l'INPS | Ordonnance 2020-015 | n°35/2020, p. 1423 |
| Apprentis | 2 % forfaitaire de l'allocation mensuelle | Arrêté 2024-4363, art. A.7-1 | n°30/2024, p. 1228 |

## Requêtes FTS utilisées

- `(INPS OR "prevoyance sociale") AND (taux OR cotisation*)` puis croisé `AND taux AND cotisation*` (78 fascicules) ;
- `"code de prevoyance sociale"` (≈ 330, surtout des visas et arrêtés de régime fiscal) ; `"99-041"` (visas : la loi est citée, sa publication n'est jamais référencée) ;
- `"assurance maladie obligatoire" AND taux` ; `"09-015"` ; `"3,06" OR "4,48" OR "6,56"` (seul hit pertinent : mali-2010-48) ; `("fixant le taux" OR "fixant les taux") AND ("assurance maladie" OR AMO OR RAMU)` ;
- `"taux de cotisation" OR "taux des cotisations" OR "taux de la cotisation" OR "taux de cotisations"` et `NEAR(taux cotisations, 3)` → liste fermée de 18 fascicules, tous examinés ;
- `"prestations familiales" AND "accidents du travail" AND taux AND cotisation*` ; `("3,60" OR "3,6" OR "5,40" OR "5,4" OR "7,2") AND …` ; `"cotisations patronales" OR "part patronale" OR …` : aucune trace des taux du régime général ;
- `plafond AND cotisation* AND (INPS OR …)` : **aucun plafond** de cotisation dans le corpus (bruit : plafonds bancaires, budgétaires) ;
- `("retenue pour pension" …)`, `("Caisse des Retraites du Mali" OR CRM) AND (cotisation* OR retenue*) AND …` → formule « 12 % dont 4 % » des arrêtés de détachement ;
- OCR : `grep` « taux de cotisation », « 99-041 », « allocations familiales » sur `ocr/mali-1999-*.txt`, `mali-2000-*`.

## Fascicules lus (20 en détail + 14 sommaires balayés)

En détail (pages ciblées) : mali-2000-04, 2004-01, 2005-09, 2006-06, 2007-08, 2009-30, 2009-47,
2010-48, 2014-29, 2017-26, 2017-52, 2018-32, 2018-39, 2020-32, 2020-35, 2021-35, 2022-03,
2024-30 ; contrôlés et écartés : 2002-08 (communiqué du Conseil des ministres de 2002 annonçant
un décret « classes de revenus et taux » de l'assurance volontaire), 2006-11 (même formule 12 %
que 2007-08, OCR, non citée). Balayés par OCR (sommaires + mots-clés) : mali-1999-20 à 33
(août-décembre 1999) — le Code de prévoyance sociale du 12 août 1999 n'y figure pas.

## Vérification visuelle (règle OCR)

- mali-2005-09, page 329 (PDF p. 9), rendue à 150 dpi : taux 8 % / 2 % / 9 % et tableau des
  classes conformes à l'OCR. Anomalies du texte imprimé, signalées en note : titre courant
  « 20 Janvier 2002 » sur un fascicule du 31 mars 2005 ; classe 5 « Plus de 1.500.000 F CFA »
  alors que la classe 4 s'arrête à 1 000 000 F CFA.
- Les autres chiffres proviennent de couches texte natives (pas d'OCR).

## Restes (à reporter au backlog)

1. **Régime général INPS des salariés** — taux par branche (PF, AT/MP, AVID, maladie), partage
   patronal/salarial, plafond éventuel : absents du corpus. Il faut le texte de la loi n°99-041 du
   12 août 1999 (fascicule de publication inconnu, peut-être un numéro spécial non moissonné) et
   le décret fixant les taux. Le régime antérieur à 1999 est hors corpus. Piste suivante : moissonner les numéros spéciaux de 1999 ou
   OCRer les 27 fascicules 1999 « absents ».
2. **Pensions CRM avant 2019** : le texte réglementaire fixant 4 % + 8 % (sous l'ordonnance
   n°79-7/CMLN) n'est pas au corpus ; seule l'attestation indirecte des arrêtés de détachement.
3. **RAMU** : aucun décret de taux trouvé ; vérifier sur les fascicules 2020-2026 absents du
   corpus (19 à 34 absents par an) si un décret a remplacé le décret n°10-578.
4. **Dates d'effet** non précisées par les textes : décret 10-578 (AMO, 2010 ; mise en œuvre
   effective de l'AMO à dater), décret 2017-1001 (AT/MP), décret 2021-0768 (complémentaire).
5. **Cotisation ONMO de 1961** (ordonnance n°1/PG-RM, abrogée en 2020) : taux antérieur non lu.
6. Hors périmètre, non traités : contribution forfaitaire à la charge de l'employeur et taxes sur
   salaires du CGI (fiscalité), prestations familiales de la fonction publique.
