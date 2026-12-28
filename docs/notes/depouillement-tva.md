# Dépouillement hors ligne — lignée de la TVA du Mali (1991-2026)

Date : 2026-12-02. Travail entièrement hors ligne : corpus `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/` (PDF), index
FTS5 `corpus_cache.db` (table `textes_fts(fascicule, texte)`), OCR local `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/ocr/`
pour 1998-2001 (en cours), lectures ciblées via `pdftotext -f N -l N`. Méthode :
`socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md`. Aucune affirmation sans
fascicule+page ; ce qui manque reste `a_reconstituer` avec son motif.

Livrables : `dispositifs/tva.yml` (10 étapes + table `lignee_taux`), 19 entrées ajoutées à
`sources/citations-jo.yml` (statut `verifie`, preuve locale).

**Suite (2026-12-10, réconciliation avec openfisca-mali 2.2.0).** Le texte fixant 18 % est
retrouvé dans l'OCR de `mali-1999-11` : loi n°99-012 du 1er avril 1999, art. 517 du CGI (« Le taux
de la taxe est de 18% », p. 413), art. 2 (abrogation de la loi n°90-115/AN-RM du **30** décembre 1990
instituant TVA et TPS), art. 3 (effet à la promulgation, p. 423). Le taux réduit de 5 % date de la
loi n°2011-078 du 23 décembre 2011 (LF 2012) d'après OMC, WT/TPR/S/362, annexe Mali, § 3.22,
p. 347 (texte non retrouvé au corpus) : l'étape 2006 ne porte plus de 5 %. L'ordonnance
n°2025-007 (CSS) est lue (J.O. n°03 du 7 février 2025, p. 89-91). Dates mises à la convention
du 10/12/2026 (publication au J.O. faute de clause). Les constats ci-dessous sur l'absence de
texte fixant le taux sont donc dépassés.

## Couverture du corpus

Identique au dépouillement ITS : couche texte 1997 (20 fasc.), 2002-2021 (quasi complet), 2022
(1 fasc. : `mali-2022-09-sp`, Code des douanes). 1998-2001 : scans, OCR en cours (au moment du
travail : `mali-1998-01` à `-03` océrisés, `-04` en cours). Rien avant 1997 ni après 2022.

## Requêtes FTS utilisées (principales)

- `"taxe sur la valeur ajoutee" NEAR(taux, 10)` ; `"taux de la taxe sur la valeur ajoutee"` ;
  `"taux de la tva"` ; `"taux normal"` ; `"taux reduit" AND (tva OR "valeur ajoutee")` ;
  `"taux unique" …` → **aucun texte législatif fixant un taux de TVA** dans le corpus indexé ;
- `NEAR(tva 18, 5)`, `NEAR(tva 17, 5)`, `NEAR(tva 15, 5)`, `NEAR(tva 5, 4)` → taux de 18 % attesté
  par des textes d'application (structures de prix pétroliers 2001-2006, tarifs d'électricité 2001,
  2009, 2019) ; aucune trace de 17 %, 15 %, 10 % ou 5 % comme taux de TVA ;
- `"article 229"`, `"article 195"`, `"article 485"` → art. 229/195 du CGI 2006 jamais cités ;
  art. 485 (exonérations TVA du CGI 1970) dans la loi 05-046 ;
- `"90-115"` → néant (la loi d'instauration n'est citée dans aucun visa indexé) ;
- `"code general des impots" AND (tva OR "valeur ajoutee") AND (modifi* OR nouveau)` → lois
  04-009, 05-046, 05-048 ; visas de la loi 01-064 ;
- `"modification de la loi" NEAR("06-067", 8)` (et variantes `06067`, `06-67`) → recensement des
  lois modifiant le CGI 2006 ; contrôle `valeur ajout` sur chacune ;
- `"portant" NEAR("taxe sur la valeur ajoutee", 6)` → suspensions/exonérations réglementaires ;
- `"taxe sur les prestations de services" OR tps` → coexistence TVA/TPS ;
- `"directive" AND uemoa AND "valeur ajoutee"`, `"02/98"` → aucune transposition de la directive
  TVA de l'UEMOA visible.

## Fascicules lus (34, dont 3 sur OCR ; pages ciblées ou balayage grep)

| Fascicule | Page(s) | Constat |
|---|---|---|
| mali-1997-11 | sommaire, p. 434 | Loi 97-024 = art. 304 (contribution forfaitaire) — pas la TVA ; arrêté 97-0498 : paris hippiques exonérés de TVA |
| mali-1997-13 | p. 560 | Décret 97-178 (acompte) : « assujetti à la TVA et/ou à la TPS » ; imputation prioritaire TVA et TPS |
| mali-1997-14 | p. 578-579 | Loi 97-024 (republiée) : art. 304 seulement |
| mali-1998-02 (OCR) | p. 64, 66 | Exonérations de projets : TVA **et TPS** encore citées fin janvier 1998 |
| mali-1998-01, -03 (OCR) | balayage | Aucune disposition TVA |
| mali-2002-01 | p. 22 | Arrêté 01-0659 du 6-4-2001 : « Transit et HAD (1F/L+18%TVA) » |
| mali-2002-04 | p. 147 | Décret 02-026 du 30-1-2002 : suspension TVA équipements solaires (5 ans) |
| mali-2002-28 | p. 1094 | Décret 02-483 du 7-10-2002 : suspension TVA riz (40 000 t) et sel |
| mali-2002-34 | p. 1330-1331 | Arrêté interministériel 01-1474 du 28-6-2001 : TVA 18 % sauf 100 premiers kWh du tarif social |
| mali-2004-05 | p. 168-169 | Loi 04-009 du 14-1-2004 : art. 497, 505-507, 512 (déductions, prorata) |
| mali-2005-30 | p. 1164 ; 1171-1174 | Loi 05-046 (art. 485 IV, produits exonérés) ; loi 05-048 (réel simplifié TVA, art. 559-1 à 559-8) |
| mali-2007-05 | p. 179-180 | CGI 06-067 par extrait : **aucune disposition TVA** (ni art. 229) |
| mali-2008-09, 2008-34, 2011-35, 2015-25, 2015-35, 2018-07 | lois modifiant le CGI | 08-001/002, 08-020, 2011-034 (taxe foncière), 2015-012/013 (télécoms, TAF 17 %), ord. 2015 : pas le taux de TVA |
| mali-2007-13, 2008-01, 2013-51, 2017-21 | visas | Hits « 06-067 » = visas seulement |
| mali-2009-23 | p. 923-924 | Tarifs électricité : TVA 18 % sauf 100 premiers kWh |
| mali-2009-43 | p. 1703 | Arrêté 08-2288 du 11-8-2008 : suspension TVA gasoil |
| mali-2009-44 | p. 1733 | Décret 09-503 du 23-9-2009 : suspension TVA EnR |
| mali-2010-13, 2011-42 | extraits | Arrêtés 09-0453 / 10-0716 modifiés : suspension TVA « au profit de certaines entreprises » (non versés, cf. reports) |
| mali-2014-51 | p. 2006-2007 | Décret 2014-0816 : suspension TVA EnR (5 ans) |
| mali-2018-07 | p. 275-276 | **Loi 2018-010** : contribution générale de solidarité 0,5 % du CA HT, 3 ans, procédures TVA |
| mali-2019-02 | p. 43 | Décret 2019-0032 : suspension TVA graines de coton (huileries) |
| mali-2019-37 | p. 1455 | Tarifs électricité : TVA 18 % sauf 100 premiers kWh |
| mali-2020-08 | p. 285 | Ordonnance 2020-012 : exonération TVA équipements EnR |
| mali-2021-03 | p. 93-94 | Décret « 2021-0409 » du 31-12-2020 : facture normalisée (taux et montant de TVA obligatoires) |
| mali-2021-08 | p. 311 | Arrêté 2021-0563 : exonération TVA graines de coton |

## Trouvailles

1. **Le taux de 18 % est prouvable dès avril 2001**, mais seulement par des textes d'application
   (prix pétroliers, tarifs d'électricité) ; le texte qui l'a fixé n'est pas dans le corpus lisible.
   Il reste attesté sans interruption jusqu'en 2019. Aucune trace d'un autre taux de TVA.
2. **TVA et TPS coexistent en 1997 et encore en janvier 1998** : la TVA de 1991 n'a donc pas
   absorbé d'emblée toute la taxation des services ; la fusion se situe entre 1998 et 2001.
3. **La TVA est déjà codifiée dans le CGI de 1970 modifié** (art. 484 sqq. ; exonérations art.
   485 IV ; déductions art. 497-512 ; réel simplifié art. 559-1 sqq. dès 2005) : le CGI de 2006
   *recodifie*, il ne crée pas.
4. **Le CGI 2006 publié au JO (mali-2007-05) ne contient aucune disposition TVA** : l'étape
   « 2006 » du repère (art. 229 : 18 % et 5 %) repose sur une source hors corpus ; le **taux
   réduit de 5 % n'est attesté par aucun fascicule local** (statut laissé tel quel, faute de preuve
   contraire ; signalé en note).
5. **Contribution générale de solidarité (loi 2018-010)** : 0,5 % du CA HT, liée à la TVA,
   pour trois ans dès 2018 — précédent direct de la contribution spéciale de solidarité de 2025.
6. La politique de TVA 2002-2021 passe par **suspensions/exonérations réglementaires** (EnR,
   riz, sel, gasoil, graines de coton) plutôt que par des lois de taux. L'exonération des
   100 premiers kWh du tarif social d'électricité court de 2001 à 2019.

## Impasses et reports (→ backlog)

- **Taux 1991-2000 et texte fixant 18 %** : scans 1998-2001 (OCR en cours) ; rejouer les requêtes
  sur `ocr/*.txt` à mesure (motifs : `valeur ajout`, `T.V.A`, `prestations de services`,
  `loi de finances`, `01-064`). *a_reconstituer.*
- **Loi 90-115 (instauration)** : antérieure au corpus ; JO 1990-1991 à moissonner (accord humain).
- **Loi 01-064 du 9 juillet 2001** (modif. CGI, citée en visa des arrêtés TIPP) : fascicule 2001
  à lire après OCR.
- **Art. 229 du CGI 2006 (taux réduit 5 %)** : numéro spécial ou édition DGI du CGI 2006 à
  retrouver ; source actuelle du statut `verifie` à tracer.
- **Loi de finances 2022 (art. 195 E) et ordonnance 2025-007 (CSS)** : aucun fascicule local ;
  dépouiller dès moissonnage 2022-2026.
- Suspensions « au profit de certaines entreprises » (arrêtés 09-0453 du 11-3-2009, 10-0716 du
  17-3-2010, et leurs modifications dans mali-2010-13, mali-2011-42) : non versées à la lignée
  (régimes particuliers) ; à qualifier si le repère traite les dépenses fiscales.
- Décret « 2021-0409 » daté du 31 décembre 2020 : numéro/date incohérents tels que publiés ;
  vérifier sur l'original image.
- Qualité OCR de mali-1998-02 moyenne : relire p. 64 et 66 en mode image.
