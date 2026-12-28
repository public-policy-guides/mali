# Dépouillement hors ligne — SMIG et impôt sur les sociétés (IS) du Mali

Date : 2026-12-03. Travail entièrement hors ligne sur le corpus `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/` (PDF intacts),
l'index FTS5 `corpus_cache.db` (`textes_fts(fascicule, texte)`) et l'OCR local `ocr/`. Méthode :
`socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md`. Aucune affirmation sans fascicule+page ;
tout chiffre lu par OCR a été vérifié visuellement sur l'image de la page (pdftoppm, 150 et 300 dpi).
Sources nationales uniquement (aucune source non nationale utilisée, donc aucun statut `annonce`).

Livrables : `dispositifs/smig.yml` (6 étapes), `data/smig.csv` (4 lignes), `dispositifs/impot-societes.yml`
(8 étapes), 17 entrées ajoutées à `sources/citations-jo.yml` (statut `verifie`).

## Couverture du corpus (constat du 2026-12-03, table `fascicules`)

Couche texte native 1997 (20 fasc.) et 2002-2026 ; OCR complet 1998-2001 et quelques scans ultérieurs
(`indexe_ocr`). Numéros marqués `absent` nombreux : 24-36 par an en 1997-2007, 4-13 par an en
2008-2019, 19-34 par an en 2020-2026. Rien avant 1997.

## A. SMIG

### Requêtes
- `"salaire minimum" OR smig` ; `"s m i g" OR "minimum interprofessionnel" OR "minimum agricole" OR smag`
  → 16 fascicules ; seuls trois portent un décret de fixation (2004-20, 2015-25) ou ses visas (2003-10).
- `("taux horaire" OR "taux mensuel") AND (minimum OR smig)` → rien d'autre que 2004-20 et 2015-25.
- `"94-383" OR "04-253" OR "2015-0363" OR "28 460"` → visas et grille 2005-14 (28.460 = 1er échelon de
  la grille du personnel relevant du Code du travail, égal au SMIG de 2004 ; non versé).

### Lignée

| Date d'effet | Horaire (FCFA) | Mensuel (FCFA) | Texte | J.O. | Statut |
|---|---|---|---|---|---|
| 1994-12-02 | ? | ? | Décret n°94-383/P-RM (SMIG + SMAG) | visa, n°10/2003 p. 2166 | a_reconstituer |
| 2004-07-05 | 164,19 | 28 460 | Décret n°04-253/P-RM du 5-7-2004 | n°20 du 20-7-2004, p. 793 | verifie |
| 2015-01-01 | 201,92 | 35 000 | Décret n°2015-0363/P-RM du 19-5-2015 | n°25 du 29-5-2015, p. 973 | verifie |
| 2016-01-01 | 230,77 | 40 000 | même décret (2e palier) | id. | verifie |

Le décret de 2004 unifie SMIG et SMAG (« secteurs agricole et non agricole »), intègre l'indemnité
spéciale de solidarité et exclut le SMIG de l'ITS. Le décret de 2015 abroge nommément le décret
n°04-253 : aucune revalorisation intermédiaire (2004-2014) n'apparaît au corpus. Corroboration 2022 :
décret n°2022-0125/PT-RM (n°07 du 11-3-2022, p. 252-253), allocation d'apprentissage en % du SMIG et
salaire minimum de la catégorie I à 40 000 FCFA.

Autres mentions lues (non versées) : loi pénitentiaire 2001 (« SMIG ou SMAG », mali-2001-09, OCR) ;
pension minimale = SMIG annuel × 2 (loi 03-036, mali-2004-01 p. 4) ; seuils de revenu du logement
en multiples du SMIG (mali-2000-22, OCR) ; communiqué du Conseil des ministres (mali-2015-22).

## B. Impôt sur les sociétés et minimum forfaitaire

### Requêtes
- `"impot sur les societes" AND (taux OR minimum)` : bruit massif (arrêtés d'agrément, régies).
- `NEAR("impot sur les societes" 25|30|35, 12)`, `NEAR("impot sur les benefices" 35, 12)`,
  `"taux de l impot est fixe"` → 2002-03 (art. 201), 2005-30 (art. 185-9), 2004-26 (hydrocarbures),
  série d'arrêtés « IBIC-IS à 25 % ».
- `"article 201" OR "article 204"` → 1999-10 (OCR), 2001-28 (OCR), 2002-03, 2005-30.
- `"impot minimum forfaitaire"`, `"0,75"` → 1997-11, 1999-10, 2000-02 et 2000-32 (OCR, conventions
  PMU, non versés), 2009-02.
- `"modification de la loi" NEAR("06-067", 8)` → recensement des lois et ordonnances modifiant le CGI
  2006, contrôlées une à une (articles modifiés).
- Lois de finances (`data/lois-de-finances.csv`) : aucun fascicule de LF ne contient de disposition
  sur l'IS (les hits sont des arrêtés d'agrément publiés dans le même numéro).

### Lignée

| Période | Taux IS | Minimum | Texte | J.O. | Statut |
|---|---|---|---|---|---|
| CGI 1970 → 1997 | ? | IMF existe (PMU exonéré 1997) | Ord. 6/CMLN ; arrêté 97-0501 | n°11/1997 p. 447 | a_reconstituer |
| exercices clos dès 1998 | 35 % sociétés (25 % individuels) | 0,75 % CA HT, dû même en déficit | Loi 99-011 art. 199, 201, 204 ; art. 2 | n°10/1999 p. 381, 392 (OCR vérifié) | verifie |
| 2001 | id. | art. 204 maintenu | Loi 01-084 art. 210 | n°28/2001 p. 1084 | verifie |
| dès janvier 2002 | 35 % (taux unique IBIC/IS) | id. | Loi 02-005 art. 201 | n°03/2002 p. 88 | verifie |
| 2005 | 35 % (réel simplifié) | art. 204 étendu | Loi 05-048 art. 185-9 | n°30/2005 p. 1173 | verifie |
| CGI 2006 → 2026 | ? | 0,75 % cité par un arrêté de juin 2007 | Loi 06-067 (extrait) ; arr. 07-1559 | n°05/2007 ; n°02/2009 p. 71 | a_reconstituer |
| régimes dérogatoires | 25 % (invest. 2012, mines 2019/2023) ; 35 % hydrocarbures 2004 | exonération IMF si déficit | 2012-016 ; ord. 2019-022 ; 2023-040 ; 04-037 | voir yml | verifie |

## Impasses et reports

1. **Taux de l'IS et minimum forfaitaire du CGI 2006 et après** : le J.O. n°05/2007 publie le CGI par
   extrait ; aucune loi modificative du corpus ne touche le taux (08-001 billets d'avion, 08-002 ITS,
   08-020 art. 160, 10-014 assiette, 2015-012/013 art. 253 AC/AE, ord. 2015-019/024 timbre et ISCP,
   2016-010 ITS, 2018-009 art. 253 C, 2023-048 art. 51 et 432-437, ord. 2025-006 CSS, ord. 2025-015
   art. 240 et 425). Toute réforme du taux après 2006 reste à rechercher (texte intégral du CGI 2006,
   éditions DGI, numéros absents du corpus).
2. **Régime 1970-1997** (taux d'IBIC/IS, taux d'IMF) : CGI de 1970 hors corpus.
3. **Date d'application de la loi 02-005** aux exercices : pas de clause d'effet dans la loi.
4. **SMIG avant 2004** : montants du décret n°94-383 (1994) et des décrets antérieurs hors corpus.
5. **SMIG après 2016** : aucune revalorisation vue, mais 19-34 numéros absents par an en 2020-2026.
6. **Constat à reporter sur `dispositifs/impot-revenu.yml`** : l'art. 2 de la loi 99-011 (n°10/1999
   p. 392, vérifié sur l'image) fait jouer les nouvelles règles « à compter du 1er janvier 1999 pour
   l'imposition des traitements et salaires » ; l'étape ITS 1999-2006 porte `date_effet: 1999-04-01`
   (date de la loi). Non modifié ici (hors périmètre) : à décider à la relecture.

## Fascicules lus (29 ; pages ciblées, grep ou OCR)

SMIG (9) : 2000-22 (OCR), 2001-09 (OCR), 2003-10, 2004-01, 2004-20, 2005-14, 2015-22 (extrait),
2015-25, 2022-07.
IS (21, dont 2015-25 déjà compté) : 1997-11, 1999-10 (OCR, image p. 381 et 392), 2001-28 (OCR), 2002-03, 2004-05, 2004-26,
2005-30, 2008-09, 2008-34, 2009-02, 2010-28 (OCR), 2012-13, 2015-25, 2015-35, 2016-19, 2018-07,
2019-36, 2023-22, 2023-24, 2025-03, 2025-09 ; contrôles de visas 2021-07, 2022-22, 2025-31, 2026-07,
2026-15 (visas du CGI uniquement).
