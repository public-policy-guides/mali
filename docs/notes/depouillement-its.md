# Dépouillement hors ligne — lignée IGR→ITS du Mali (1997-2026)

Date : 2026-02-05. Travail entièrement hors ligne : corpus `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/` (PDF) +
index FTS5 `corpus_cache.db` (table `textes_fts(fascicule, texte)`), lectures ciblées via
`pdftotext`. Aucune affirmation sans fascicule+page.

## Couverture du corpus (contrainte majeure)

L'index plein-texte couvre : 1997 (20 fasc.), 2002-2021 (quasi complet), 2022 (1 seul :
`mali-jo-2022-09-sp`). **Trous** : 1998-2001 (PDF présents mais scans sans couche texte,
~117 fichiers), 2022 (sauf un), 2023-2026 (aucun PDF local). Avant 1997 : hors corpus.

## Requêtes FTS utilisées (principales)

- `"impot general sur le revenu" OR "impôt général sur le revenu"` → mentions IGR 1997-2008 (surtout la clause « IGR du personnel expatrié à 15 % » des agréments en zone franche — et non des conventions minières, corrigé le 25/12/2026, voir ci-dessous) ;
- `"impôt sur les traitements et salaires"` (borné < mali-2007) → bascule terminologique IGR→ITS entre 1997 et 2002 ;
- `"06-067"` → publication du CGI 2006 (mali-2007-05) et ses modifications ;
- `"PORTANT MODIFICATION DE LA LOI" NEAR("06-067", 8)` → recensement exhaustif des lois modifiant le CGI dans les années indexées ;
- `"deux points" OR "réduction d'impôt"` → loi 08-002 (mali-2008-09) ;
- `"traitements et salaires" AND (barème OR taux)` ; `"article 10" AND "traitements et salaires"` ; `"Code Général des Impôts" AND (modifi* OR complétant)` (≥2016) → recherche de modifications post-2016 : néant côté ITS.

## Fascicules lus (16, pages ciblées sauf mention)

| Fascicule | Lecture | Constat |
|---|---|---|
| mali-1997-02 | p. 43-47 | Loi n°96-051 du 16-10-1996, art. 5 : « impôt sur les traitements et salaires » transféré aux communes (p. 45) — l'ITS existe nommément sous le CGI 1970 |
| mali-1997-09 | p. 279-280 | Loi 97-014 : modifie art. 162 sqq. (réévaluation) — pas l'ITS |
| mali-1997-11 | sommaire + p. 434 | Loi 97-024 (modif. CGI) : relue sur image le 25/12/2026 — art. 304 (CF 7 %) et 349-Q à T (TFP 0,5 %), pas l'ITS |
| mali-1997-15 | p. 630-634 | Arrêtés de régime fiscal (PSARK, PAIB) : exonérations « sauf l'IGR dû au titre des traitements et salaires (IGR/salaires) » (p. 634) — l'IGR/salaires existe en 1997 |
| mali-2002-03 | p. 87-88 | Loi 02-005 : art. 155, 201, 224, 240A sqq. — pas l'ITS |
| mali-2007-05 | p. 179-180 (pdf 19-20) | Loi n°06-067 du 29-12-2006 (CGI) : art. 1 institue l'ITS, art. 446 abroge l'ordonnance n°6/CMLN du 27-2-1970. **Publication par extrait** : art. 3-13 (dont barème art. 10) absents du fascicule |
| mali-2008-05 | extraits | Conseils des ministres : projets de loi modif. CGI (janv. 2008) |
| mali-2008-09 | p. 323-326 (pdf 4) | Loi n°08-001 (contribution billets d'avion, p. 323) ; **loi n°08-002 du 8-2-2008** : art. 12 A/12 B, réduction de 2 points à compter du 1-1-2008 (p. 324). JO du 29-2-2008 |
| mali-2008-34 | extrait | Loi 08-020 : art. 160 — pas l'ITS |
| mali-2015-25 | p. 963-964 | Lois 2015-012 (art. 253 AC/AE) et 2015-013 (art. 245, 249) — pas l'ITS |
| mali-2015-35 | p. 1376 sqq. | Ordonnance 2015-019 : droits de timbre (art. 424-425) — pas l'ITS |
| mali-2016-13 | extrait | Conseil des ministres : projet de la future loi 2016-010 |
| mali-2016-19 | p. 722-724 (pdf 1, 3-4) | **Loi n°2016-010 du 19-4-2016** : art. 9 et 10 nouveaux ; barème 7 tranches 0/5/12/18/26/31/37 %, seuils 330 000 / 578 400 / 1 176 400 / 1 789 733 / 2 384 195 / 3 494 130 FCFA, effet 1-7-2015. Loi p. 723, tableau p. 724. Confirme le repère |
| mali-2017-07, 2017-14 | extraits | Loi 2016-065 = assistance médicale (pas CGI) ; ordonnances non fiscales |
| mali-2018-07 | p. 275 (pdf 3) | Loi n°2018-009 du 12-2-2018 : art. 253 C — pas l'ITS |
| mali-2019-36 | sommaire | Ordonnance 2019-022 (code minier) — hit FTS « ITS » = régime fiscal minier, pas de modification de l'ITS |

## Trouvailles

1. **Coexistence ITS + IGR/salaires en 1996-1997** sous le CGI de 1970 : les deux impôts sont
   cités côte à côte (1997-02 p. 45 ; 1997-15 p. 634). L'ITS n'est donc *pas* créé en 2006 : la
   loi 06-067 le réinstitue dans le nouveau code.
2. **La bascule terminologique** : après 1997, « IGR » ne subsiste dans le corpus que dans des
   clauses figées d'agréments en zone franche (taux 15 % expatriés, voir « Clause 15 % » ci-dessous) ;
   dès 2002, les exonérations ne citent plus que l'ITS — mais la même clause d'agrément garde la
   phrase « L'impôt général sur le revenu du personnel expatrié sera calculé au taux de 15 % » jusqu'en
   2008, juste après une exception libellée « ITS ».
3. **Loi 08-002** (et non « 2008-002 ») : référence corrigée, JO et page établis.
4. **Aucune modification du barème ITS après la loi 2016-010** dans les fascicules indexés
   jusqu'en 2021 (recensement des lois modifiant le CGI : 08-001, 08-002, 08-020, 2015-012,
   2015-013, ord. 2015-019, 2016-010, 2018-009 — seules 08-002 et 2016-010 touchent l'ITS).

## Clause « IGR du personnel expatrié à 15 % » (Q5, 25/12/2026)

Requête FTS `NEAR("personnel expatrié" "15", 12)` : 15 fascicules ; lecture `pdftotext` des pages en cause
(ou texte de l'index pour les scans OCRisés). **Tous les cas lisibles sont des arrêtés d'agrément au régime
des zones franches du Code des investissements** (loi n°91-048/AN-RM du 26-2-1991, décret n°95-423/P-RM du
6-12-1995) — entreprises exportatrices, exonération de 30 ans « à l'exception de » la TVA sur le marché
national, la vignette et l'IGR (puis l'ITS) des salariés « y compris le personnel expatrié. L'impôt général
sur le revenu du personnel expatrié sera calculé au taux de 15 % ». **Aucune convention minière** :
l'hypothèse antérieure (« conventions minières ») était fausse ; le seul hit minier (mali-2001-12, art. 15
« Emploi du personnel expatrié ») est un faux positif du NEAR.

| Fascicule | Page PDF | Bénéficiaire | Exception libellée |
|---|---|---|---|
| mali-1997-04 | 31 | SOTERKO SA (terminal de Korofina) | IGR |
| mali-1997-19 | 26 | SAPRA SARL (calebasses) | IGR |
| mali-1998-16 | scan (index) | zone franche | IGR |
| mali-1999-03 | scan (index) | entreprise exportatrice, 30 ans | IGR |
| mali-2002-35 | 34 | GADECO SA | ITS + phrase IGR 15 % |
| mali-2004-15 | 31 | Bamako Catering SA | ITS + phrase IGR 15 % |
| mali-2004-32 | 28 | BIOMALI SA | ITS + phrase IGR 15 % |
| mali-2005-17 | 28 | Ouest African Safari SARL (arrêté 03-0572/MIC-SG, filature de Banankoro) | ITS + phrase IGR 15 % |
| mali-2006-15 | 30 | Boulangerie moderne THA SARL | ITS + phrase IGR 15 % |
| mali-2006-36 | 36 | (non relevé) | ITS + phrase IGR 15 % |
| mali-2007-32 | 21 | (non relevé) | ITS + phrase IGR 15 % |
| mali-2008-19 | 23 | New Bridge Industrie SARL | ITS + phrase IGR 15 % |
| mali-2008-26 | 19 | (non relevé) | ITS + phrase IGR 15 % |
| mali-2008-27 | 20 | Société fruitière de Yanfolila SA (arrêté 05-1993/MPIPME-SG) | ITS + phrase IGR 15 % |

Pages : numéros de page du PDF, pas de la pagination imprimée. **Report** : la source du taux de 15 %
(loi 91-048, art. relatifs aux zones franches, ou décret 95-423) n'est pas dans le corpus (avant 1997) ;
à lire pour savoir si le taux est légal ou fixé agrément par agrément. Sort de la clause après le CGI 2006
(abrogation du régime des zones franches par le Code des investissements de 2012 ?) : non vérifié.

## Impasses et reports (→ backlog)

- **Suppression de l'IGR / généralisation de l'ITS (1998-2001)** : fenêtre entièrement en scans
  sans texte. Pistes : OCR des fascicules 1998-2001 (notamment lois de finances 1999-2000), ou
  bibliothèque. *Non résolu — a_reconstituer.*
- **Barème initial de l'art. 10 du CGI 2006** (7 tranches 0-40 % annoncés par le repère) : non
  publié dans mali-2007-05 (extrait) ; chercher un numéro spécial 2006/2007 ou une édition DGI.
- **Loi 97-024 portant modification du CGI** (JO 1997-11 p. 434, erratum 1997-19 p. 780) :
  **relue sur image le 25/12/2026** (pdf p. 6) : loi du 14 avril 1997, art. 1er → art. 304 (contribution
  forfaitaire à 7 % des rémunérations brutes), art. 2 → art. 349-Q à 349-T (taxe de formation professionnelle,
  0,5 %, affectée au Fonds d'appui à la formation professionnelle). **Ne touche ni l'ITS ni l'IGR.**
- **2022-2026** : corpus quasi vide (1 fascicule 2022, rien après) ; dépouiller les lois de
  finances/annexes fiscales 2022-2026 dès téléchargement (accord humain requis).
- 1997 : seuls 20 fascicules sur ~60 annoncés dans la base `fascicules` sont indexés ; le reste
  de l'année n'a pas été balayé.

## Complément du 2026-12-04 (chapitre pilote, relecture ciblée)

Relecture des pages déjà citées et de quatre textes voisins, pour la rédaction du chapitre
(`docs/notes/fiscalite-impot-revenu-plan.md`). Hors ligne, pdftotext ou OCR + image de la page.

| Fascicule | Page J.O. | Constat |
|---|---|---|
| mali-1999-10 | 362 | Loi 99-011, art. 1er nouveau (ITS « au profit du budget de l'Etat », toutes sommes payées par les employeurs publics et privés) ; art. 2 (pensions et rentes viagères ; rémunérations des dirigeants de sociétés par actions) ; art. 3 (exemptions : allocations familiales, majorations pour charges de famille…) |
| mali-1999-10 | 363 | art. 3 suite (indemnités de mission, de risque ; pensions de guerre ; rentes d'accident du travail ; indemnités de licenciement et de départ dans la limite du Code du travail) ; art. 4 (résidence habituelle au Mali) ; art. 5 (montant net, avantages en nature) ; art. 6 (évaluation des avantages en nature) ; art. 7 (déduction des retenues pour pension « dans la limite de 4 % des salaires bruts » ; frais inhérents à la fonction) |
| mali-1999-10 | 364 | art. 9 nouveau : 1. calcul et retenue par l'employeur pour le compte du Trésor ; 2. montant net « arrondi aux mille francs inférieurs » ; 3. barème (art. 10) puis réductions (art. 11). Art. 10 : barème **vérifié visuellement sur l'image le 2026-12-04** (0 % jusqu'à 175 000 ; 5 % ; 13 % ; 20 % ; 28 % ; 34 % ; 40 % au-delà de 3 500 000). Art. 11 : 0 % / 10 % / 2,5 % par enfant jusqu'au dixième / 10 % enfant majeur infirme ; imposition séparée des époux. Art. 12 : enfants à charge (mineurs, infirmes, moins de 25 ans aux études ou au service militaire ; adoptés, plafond de 4) ; situation au 1er janvier. Art. 13 : retenue mensuelle à chaque paiement |
| mali-1999-10 | 365 | art. 16 (retenue par tout payeur) ; art. 18 (versement au plus tard le 15 du mois suivant) ; art. 19 (versement trimestriel si retenues mensuelles ≤ 5 000 F) ; art. 22 (état annuel des salaires en janvier) |
| mali-1999-10 | 366 | art. 26 (régularisation annuelle) ; art. 27-33 (sanctions) ; « ARTICLES 35 à 56 (abrogés) » — **p. 366** et non 365 comme indiqué plus haut ; même forme que les art. 83-85, 202-203, 346-349 abrogés par la loi, et le chapitre I nouveau saute de la section I (art. 1-34) à la section III (art. 80) : abrogation par la loi 99-011 elle-même (lecture de forme, 25/12/2026) |
| mali-1999-10 | 392 | art. 2 de la loi : effet « à compter du 1er janvier 1999 pour l'imposition des traitements et salaires » |
| mali-2007-05 | 179 | Loi 06-067, art. 1 : même rédaction que l'art. 1er nouveau de 1999 ; art. 2 (rémunérations des dirigeants « à l'exception de celles visées à l'article 25 ») |
| mali-2008-09 | 324 | Loi 08-002, art. 12 A (réduction de deux points « au profit de l'employé », revenus postérieurs au 31-12-2007) ; art. 12 B : « le montant annuel de l'impôt dû est obtenu en multipliant le montant des droits liquidés en application des articles 9 à 12 […] par le taux réel amputé de la réduction de deux points » ; taux réel = impôt liquidé (art. 9 à 12) / revenu imposable annuel. La lettre multiplie des « droits liquidés » par un taux : lecture à faire trancher (voir backlog) |
| mali-2016-19 | 723-724 | Loi 2016-010, article unique : art. 9 nouveau (a) barème art. 10, b) réductions art. 11) — la règle d'arrondi et la retenue par l'employeur de l'art. 9 de 1999 n'y figurent plus ; art. 10 nouveau « A compter du 1er juillet 2015 » ; bornes lues sur le tableau p. 724 : 0-330 000 ; 330 001-578 400 ; 578 401-1 176 400 ; 1 176 401-1 789 733 ; 1 789 734-2 384 195 ; 2 384 196-3 494 130 ; au-delà de 3 494 130 |
| mali-2004-20 | 793 | Décret 04-253 du 5-7-2004, **art. 2** : « Le Salaire minimum ci-dessus fixé n'est pas soumis à l'Impôt sur les traitements et salaires (ITS) » ; effet à la date de signature (art. 3) |
| mali-2015-25 | 973 | Décret 2015-0363 du 19-5-2015, **art. 2** : « Les salaires minima ci-dessus fixés ne sont pas soumis à l'impôt sur les traitements et salaires » ; abroge le décret 04-253 (art. 3) |
| mali-1997-02 | 45 | Loi 96-051 (titre lu p. 44 : « déterminant les ressources fiscales des communes »), art. 5 : « le montant intégral de l'impôt sur les traitements et salaires des personnes payées sur le budget de la commune et de ses démembrements » transféré aux communes |
| mali-2000-20 | 785-786 | Loi 00-044 du 7-7-2000 (ressources fiscales des communes, cercles et régions), art. 5 : 100 % de l'ITS des personnes payées sur le budget de la commune, du cercle, de la région (et démembrements) — OCR, **100 % vérifié sur l'image** des deux pages |
| mali-2011-35 | 1365, 1367-1368 | Loi 2011-036 du 15-7-2011 (ressources fiscales des communes, cercles et régions), art. 3 (ITS sur les rémunérations payées par le budget des collectivités ou de leurs établissements publics locaux) et art. 11 (100 % à la commune, au cercle, à la région) — couche texte native |
| mali-2026-21 | 863-868 | Ordonnance 2026-022/PT-RM du 4-9-2026 (ressources fiscales des collectivités territoriales) : art. 3 et suivants, 100 % de l'ITS des agents des communes, régions, District de Bamako et de leurs établissements publics ; art. 23 abroge la loi 2011-036 et la loi 96-058 (District de Bamako) — couche texte native |

**Veille 2022-2026 (FTS, 2026-12-04)** : le corpus couvre désormais 2022 à septembre 2026. Les textes
modifiant le CGI repérés (loi 2023-048 ; ord. 2025-006, art. 253 AE ; ord. 2025-015, art. 425) ne
touchent pas les articles 1 à 13. L'ord. 2025-007 (contribution spéciale de solidarité) est assise sur
le chiffre d'affaires, non sur les salaires (mali-2025-03 p. 90). Requêtes : `"traitements et
salaires"` (≥ mali-2022) ; `NEAR("portant modification" "06-067", 10)` (≥ mali-2021).

**Divergence relevée** : le barème de la page publiée jusqu'ici portait des bornes 1 789 734 et
2 384 196 (reprises d'une source non textuelle) ; le tableau de la loi donne les bornes supérieures
1 789 733 et 2 384 195 (les tranches suivantes commençant à 1 789 734 et 2 384 196). Seuils retenus :
ceux du texte.
