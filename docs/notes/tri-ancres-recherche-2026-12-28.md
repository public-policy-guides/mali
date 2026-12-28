# Tri des ancres `<!-- RECHERCHE -->` des chapitres — 28/12/2026

Lecture seule (aucun chapitre modifié). 58 ancres relevées dans `site/fr/**/*.qmd` (`grep -rn RECHERCHE` donne 59 lignes : la
59e est la 2e ligne de l'ancre `electricite-apres-2019`, `_electricite.qmd:453`). Fiches lues : `plan-retraites.md` § 8,
`depouillement-compensation.md` « Fiches RECHERCHE » (passe du 25/12/2026), `depouillement-cotisations.md` « Restes »,
backlog « Statut de vérification, niveau 2 » (liste des 10 dispositions indécidables : ne pas re-proposer).
Les fiches `depouillement-patente-synthetique.md`, `depouillement-smig-is.md` n'ont pas été relues une à une (budget) ; la prose visible suffit
au classement.

## Méthode et constats communs

- Base : `corpus_cache.db`, requêtes FTS5 `select fascicule, snippet(...) from textes_fts where textes_fts match ...`, lecture seule.
- **Couverture des années récentes** (table `fascicules`) : en 2019-2026, 39 à 61 fascicules sur 100 sont `absent` par an
  (ex. 2023 : 46 absents). Contrôle HTTP de 10 absents tirés au hasard (2019-2025) : **404 sur sgg-mali.ml** pour les 10, et
  pour mali-jo-2023-17 ; un fascicule `indexe` (2021-01) répond 200. Les « numéros manquants » ne sont donc pas
  récupérables sur le site du SGG : toute ancre dont la réponse dépend d'un fascicule absent 2019-2026 reste indécidable au corpus.
- Classes : **A** lacune dite au lecteur ; **B** silencieuse (phrase proposée) ; **C** source vraisemblablement accessible
  (peut cumuler avec A ou B). « C-faible » = piste publique non vérifiée sur le texte.

## Tableau

| Fichier:ligne | Clé | Classe | Justification | Phrase proposée (B) | Requête / résultat (C) |
|---|---|---|---|---|---|
| compensation/_carburants.qmd:119 | carburants-onap-1992 | A | « missions et ressources … ne sont pas établies par un texte identifié » | | |
| compensation/_carburants.qmd:201 | carburants-regle-lissage | A | « aucune règle écrite identifiée … ni formule, ni prix cible » | | |
| compensation/_carburants.qmd:215 | carburants-arretes-tipp | A | 01-1610 « texte non identifié » ; les autres arrêtés abrogés sont signalés « cité par le suivant » l. 230-240 | | FTS 25/12 déjà négatif sur les 8 numéros ; relevé tipp-arretes-2003-2014.md ; pas de nouvelle piste |
| compensation/_carburants.qmd:338 | carburants-arretes-tipp | A | « aucun arrêté de taux identifié 2003-2008, 2008-2013, 2014-2019 » | | FTS `"taxe interieure sur les produits petroliers"` ≥ mali-2013 : seuls mali-2014-42 (arrêté 2013-2796, déjà versé), 2019-36, 2020-33 (renvoi « fixé par voie réglementaire »), 2020-19 (2020-2177, déjà versé) ; aucun autre arrêté de taux |
| compensation/_carburants.qmd:413 | carburants-2022 | A | « aucun arrêté de prix ou de taux de 2022 n'est identifié » | | |
| compensation/_carburants.qmd:495 | carburants-annexe-2020 | A | « annexe … non publiée au J.O. … montants non connus » | | Annexe absente de mali-2020-19 p. 776-778 (vérifiée sur image) : source = DGD, pas le J.O. |
| compensation/_carburants.qmd:568 | carburants-butane | A | « ni le texte qui instituait … ni celui qui y met fin … ne sont identifiés » | | |
| compensation/_denrees_intrants.qmd:36 | denrees-engrais-2008 | A | « aucun texte instituant la subvention n'est identifié » | | FTS `subvention AND engrais` mali-2008/2009 : rien (backlog : acte institutif introuvable) |
| compensation/_denrees_intrants.qmd:144 | denrees-prix-2003-2020 | A | « aucun texte … identifié au J.O. » entre 2002 et 2021 | | |
| compensation/_denrees_intrants.qmd:234 | denrees-plafonds-2023 | A | « montants applicables après avril 2022 ne sont donc pas établis » | | FTS `prix plafonds OR prix indicatifs AND (sucre OR huile OR riz)` ≥ mali-2022-12 : aucun arrêté. Presse seule (Mali24 « Ramadan 2023 : les prix plafonds… », AMAP 17/03/2023, allAfrica 22/03/2023, Malijet) : 30 000 F le sac de sucre importé, 650 F/kg ; pas de numéro d'arrêté. **Pas C pour l'arrêté** |
| compensation/_denrees_intrants.qmd:297 | denrees-base-taxable-2021 | A | l. 292 : « aucun décret ni arrêté n'est identifié … date d'effet, durée, base juridique non établies » | | Coton : déjà trouvé (2019-0032, 2021-0641). Après 31/1/2023 : indécidable au corpus (backlog) ; piste C-faible : annexes fiscales LF 2023-2026 (finances.ml/loidesfinances, DGI) |
| compensation/_electricite.qmd:136 | electricite-contrat-2000 | A | « le contrat lui-même n'est pas lu » | | |
| compensation/_electricite.qmd:162 | electricite-accord-2001 | A | « le texte de ces protocoles n'est pas publié au J.O. : ni montant ni durée … établis » | | |
| compensation/_electricite.qmd:286 | electricite-indexation-2013 | A | « l'avenant n'est pas publié et sa formule n'est pas relevée ici » | | Décret 2013-703 retrouvé : mali-2013-40, sommaire p. 1574 (déjà cité) ; formule absente du J.O. |
| compensation/_electricite.qmd:452 | electricite-apres-2019 | A + C-faible | « texte, date et tarifs de cette révision ne sont pas identifiés … l'état du droit peut ne plus valoir en 2025 » | | FTS déjà négatif (25/12) ; recherche web du 28/12 : presse (maliweb « Crise énergétique : la hausse des tarifs est-elle inévitable ? ») mais aucune directive CREE publiée trouvée ; site de la CREE à interroger |
| compensation/_electricite.qmd:552 | electricite-exoneration-2009 | A | « le texte qui la porte n'est pas identifié … étendue non établie » | | Backlog : indécidable au corpus ; piste hors J.O. : « arrêté d'exonération d'EDM-SA » cité par mali-2024-123 |
| cotisations-sociales/_cotisations_sociales_salaries_du_secteur_prive.qmd:29 | cotisations-inps-1999 | A + C | « taux … ne sont donc fixés par aucun texte identifié » | | **C** : loi 99-041 : fiche NATLEX (natlex.ilo.org, p3_isn=58650 ; 403 au curl, à ouvrir au navigateur) ; taux en vigueur publiés par l'INPS (inps.ml/employeur/les-obligations-de-declaration : 8 % PF…) = source officielle mais pas un texte daté. J.O. : FTS `"99-041"` 1999-2000 → seulement des visas (mali-1999-29, 2000-04, 2000-12, 2000-24) ; indécidable au corpus (backlog) |
| cotisations-sociales/_cotisations_sociales_salaries_du_secteur_prive.qmd:190 | cs-emploi-1961 | A | « connue que par son abrogation … taux fixé par aucun texte identifié » | | Antérieure à 1997 : hors corpus |
| cotisations-sociales/_prestations_familiales.qmd:83 | pf-avant-2003 | A | « ceux-ci ne sont fixés par aucun texte identifié » | | Avant 2003 ; Code 1999 non publié au J.O. (cf. cotisations-inps-1999) |
| cotisations-sociales/_prestations_familiales.qmd:211 | pf-apres-2015 | A | « plusieurs numéros du J.O. de 2019 à 2026 manquent, la continuité … n'est pas établie » | | FTS `"prestations familiales" AND (montant OR taux OR allocation)` ≥ mali-2016 : aucun décret de revalorisation ; absents 2019-2026 non récupérables (404 SGG). Maternité : mali-2005-09 (allocations de maternité, assurés volontaires) hors sujet. Pas C |
| cotisations-sociales/_cotisations_sociales_agents_publics.qmd:91 | cs-crm-taux | A | « Ce texte n'est pas reproduit … pas plus que le texte réglementaire qui fixe le taux » | | Ordonnance 79-7 antérieure à 1997 |
| cotisations-sociales/_cotisations_sociales_agents_publics.qmd:250 | cs-agents-apres-2021 | **B** | « Aucun texte postérieur au décret de 2021 n'est identifié » : dit, mais pas que des numéros du J.O. 2020-2026 manquent (dit seulement pour les allocations familiales) | « Des numéros du *Journal officiel* de 2020 à 2026 manquent ; l'absence de texte postérieur identifié ne prouve pas qu'il n'en existe pas. » — à insérer après la l. 249 | FTS `"caisse malienne de securite sociale" AND (cotisation OR taux)` ≥ mali-2021-30 : seul mali-2021-35 (décret 2021-0768, taux 1 %, déjà cité) ; pas C |
| cotisations-sociales/_cotisations_sociales_non_salaries_et_regimes_universels.qmd:152 | ramu-taux | **B** (+ C partiel) | « aucun décret de taux du régime n'est identifié » : dit, mais la cause (numéros 2020-2026 manquants) ne l'est pas | « Des numéros du *Journal officiel* de 2020 à 2026 manquent ; un décret de taux postérieur à 2022 a pu échapper à l'identification. » — après la l. 151 | FTS `"assurance maladie universelle" AND (taux OR cotisation)` ≥ mali-2022 : mali-2022-03 (décret 2022-0018, déjà cité) ; **nouveaux** : mali-2025-10 p. 396 décret n°2025-0199/PT-RM du 17/3/2025 (principes de tarification préférentielle et **taux de couverture** des prestations RAMU) ; mali-2025-13 p. 502 décret n°2025-0198/PT-RM du 17/3/2025 (conventions types de délégation de gestion RAMU). Ni l'un ni l'autre ne fixe de taux de **cotisation** ; non cités dans les chapitres (grep) : à verser au registre RAMU, pas à la clé `ramu-taux` |
| cotisations-sociales/index.qmd:153 | cotisations-inps-1999 | A + C | prose l. 148-152 : « ne sont fixés par aucun texte identifié … non publiés » | | Voir ligne 29 |
| fiscalite/_impot_revenu.qmd:122 | (sans clé) | A | l. 125-127 : « textes … de la période coloniale et des dix premières années … ne sont pas identifiés » | | Avant 1997 : hors corpus |
| fiscalite/_impot_revenu.qmd:342 | (sans clé) | A + C-faible | encadré l. 337-339 : « le texte du code n'étant pas publié, rien n'établit … » | | C-faible : texte intégral du CGI 2006 (loi n°06-067 du 29/12/2006) signalé par recherche web à www.dgmp.gouv.ml/sites/default/files/code_general_impots.pdf (redirigé vers marchespublics.ml ; accès direct du 28/12 : page HTML, PDF non obtenu) ; CGI consolidé DGI https://www.dgi.gouv.ml/CGI/ (déjà utilisé). Indécidable sur le J.O. (backlog) |
| fiscalite/_impot_revenu.qmd:527 | (sans clé) | A + C-faible | l. 522-524 : « texte du Code de 2006 publié que par extrait » | | Idem l. 342 (art. 11) |
| fiscalite/_patente_synthetique.qmd:73 | patente-attributaire-1996 | A | « dont le texte n'est pas reproduit ici » (ordonnances 1979, loi 88-65) | | Antérieur à 1997 |
| fiscalite/_patente_synthetique.qmd:92 | patente-rendement | A + C-faible | « aucune série de rendement de la patente n'est identifiée » | | Pistes publiques (déjà dans le TODO l. 815) : bulletins statistiques DGI, TOFE, lois de règlement / Cour suprême ; non vérifiées |
| fiscalite/_patente_synthetique.qmd:218 | patente-origine | A | « texte … n'est pas identifié ; le régime colonial n'a ni date ni tarif » | | Période coloniale : hors corpus |
| fiscalite/_patente_synthetique.qmd:227 | patente-tarif-1970 | A | « Le tarif de ce code n'est pas identifié » | | Hors corpus (CGI 1970) |
| fiscalite/_patente_synthetique.qmd:233 | synthetique-origine | A | « Le texte qui le crée n'est pas identifié, ni sa date » | | Hors corpus |
| fiscalite/_patente_synthetique.qmd:373 | patente-cgi-2006 | A + C-faible | « les barèmes qu'il contenait en 2006 et 2007 ne sont pas identifiés » | | Voir _impot_revenu.qmd:342 (texte 2006) |
| fiscalite/_patente_synthetique.qmd:392 | patente-neuf-classes | A | « la date et le texte de cet élargissement ne sont pas identifiés » | | Le CGI consolidé DGI porte des renvois de LF (art. 74 : « Loi n°10-014, L.F.2014, L.F.2015 ») ; texte de LF 2014/2015 : portail finances.ml/loidesfinances (C-faible) |
| fiscalite/_patente_synthetique.qmd:456 | synthetique-lf-2014-2015 | A + C-faible | « ne sont pas identifiées au J.O. … pas de date d'effet » | | FTS `"loi de finances" AND (2014 OR 2015) AND "impot synthetique"` 2013-2016 → rien d'utile (mali-2014-41 : en-tête) ; indécidable au corpus. Pistes web : finances.ml/loidesfinances ; renvoi DGI « Art. 74 (Loi n°10-014, L.F.2014, L.F.2015) » |
| fiscalite/_patente_synthetique.qmd:505 | synthetique-arrete-1999 | A | « Cet arrêté n'est pas publié au J.O. identifié » | | FTS `"99-0893"` 1997-2002 : 0 résultat |
| fiscalite/_patente_synthetique.qmd:537 | synthetique-bareme-2006 | A + C-faible | « le barème en vigueur en 2006 et 2007 n'est pas identifié » | | Idem CGI 2006 (art. 74) |
| fiscalite/_patente_synthetique.qmd:693 | synthetique-lf-2014-2015 | A + C-faible | « n'ont donc … pas de date d'effet » | | Idem l. 456 |
| fiscalite/_patente_synthetique.qmd:709 | patente-licence-1999 | A | « le tarif de la licence en 1999 n'est donc pas établi » | | Loi 99-011 (déjà lue) ne donne pas le tableau E |
| fiscalite/_patente_synthetique.qmd:813 | patente-rendement | A + C-faible | « Aucune série n'est identifiée avant 2011 ni après 2015 » | | Voir l. 92 |
| marche-travail/_salaire_minimum.qmd:93 | smig-montants-1994 | A | « ce chapitre ne donne donc aucun montant … antérieur à juillet 2004 » | | FTS `"94-383"` : mali-2003-10 (visa : « fixant le SMIG et le SMAG ») et mali-2004-20 (abrogation) ; aucun montant. Décret de 1994 hors corpus |
| marche-travail/_salaire_minimum.qmd:193 | smig-apres-2016 | A | « Aucun décret … postérieur à celui du 19 mai 2015 n'est identifié … numéros … non disponibles … continuité … non établie » | | FTS `"salaire minimum interprofessionnel garanti" AND decret` ≥ mali-2016-30 : seuls mali-2022-03 (abrogation du décret 09-552, rien sur le SMIG) et mali-2022-07 (allocation en % du SMIG). Tierces en ligne (africapaierh.com, groupeappm.com/fr/ressources/smig-mali-montant) : « aucune revalorisation depuis 2016, 40 000 F » : pas un texte. **Pas C** |
| retraites/_retraites_agents_publics.qmd:63 | retraites-crm-ordonnances | A | tableau l. 55 + l. 89-101 : régime antérieur à 2019 « connu que par les textes qui le modifient » | | Ordonnances 1971 et 1979 : hors corpus |
| retraites/_retraites_agents_publics.qmd:81 | retraites-cmss-depense | A | « aucune série de dépense de pensions … n'est disponible ici » | | Voir ligne 445 |
| retraites/_retraites_agents_publics.qmd:107 | retraites-crm-ordonnances | A | « Ces textes ne sont connus ici que par les visas et les abrogations » (l. 98-101) | | Ordonnances 1971/1979 et loi 95-071 : antérieures à 1997 ; hors corpus |
| retraites/_retraites_agents_publics.qmd:196 | retraites-cmss-minimum | A | « Le Code ne fixe ni pension minimale … aucun autre texte identifié n'en fixe » | | |
| retraites/_retraites_agents_publics.qmd:387 | retraites-militaires-ages | A + **C** | l. 385 : « limites d'âge des militaires … ne sont pas reproduites ici » ; l. 399 : « Le montant du minimum vital n'est pas fixé par les textes identifiés » | | **C (limites d'âge)** : FTS `"limites d age" AND militaires` : **statut général des militaires, loi n°02-055 du 16/12/2002, J.O. 2002 n°36 du 31/12/2002 (mali-2002-36), art. 38, annexes A, B, C** (limites d'âge) ; **ordonnance n°2016-020/P-RM du 18/8/2016, J.O. 2016 n°41 du 7/10/2016 (mali-2016-41), art. 44, annexes A-C** ; version modifiée (mali-2022-11, J.O. 2022 n°11 du 29/4/2022, art. 49 nouveau, statut modifié) ; **mali-2023-07, J.O. 2023 n°7 du 24/3/2023, art. 123 + annexe n°2** (limites d'âge par grade, texte en vigueur). Pages à relever. **Minimum vital** : FTS `"minimum vital" AND (militaires OR pension)` → aucun texte fixant le montant (mali-2016-50 : salaire minimum vital du travail ; mali-2018-32 : sommaire du Code des pensions) : reste A. NB : lacune L-T5/L-P5 du plan-retraites à lever |
| retraites/_retraites_agents_publics.qmd:437 | retraites-complementaire | A | « arrêté … qui n'est pas identifié ; la rente ne peut donc être chiffrée » | | FTS `"retraite complementaire" AND arrete` ≥ mali-2021 : seul mali-2021-35 (décret 2021-0768 : renvoi à un arrêté) ; arrêté non publié ou dans un fascicule absent |
| retraites/_retraites_agents_publics.qmd:445 | retraites-cmss-depense | A + C-faible | « Aucune série de dépense … ni d'effectif n'est disponible » | | Pistes publiques non vérifiées : annexes budgétaires (PLF/LF, ligne pensions), rapports INPS/CMSS, FMI art. IV |
| retraites/_retraites_salaries_du_secteur_prive.qmd:65 | retraites-inps-1999 | A | note de lecture du tableau, mais la prose l. 98-102 dit : « n'est pas reproduite ici » | | Voir l. 103 |
| retraites/_retraites_salaries_du_secteur_prive.qmd:82 | retraites-inps-depense | A | « aucune série de dépense … ni d'effectif n'est disponible ici » | | Voir l. 518 |
| retraites/_retraites_salaries_du_secteur_prive.qmd:103 | retraites-inps-1999 | A + C-faible | « La rédaction de 1999 des articles 143 à 158 … n'est pas reproduite ici » | | Texte de la loi 99-041 : NATLEX (fiche p3_isn=58650) ; J.O. : visas seulement (mali-2000-12, 2000-24, 2001-19, 2005-12). Texte non lu |
| retraites/_retraites_salaries_du_secteur_prive.qmd:179 | retraites-art156 | A | « fixe de deux façons (120 ou 156 mois) » ; l. 164 : « montant minimal … n'est chiffré par aucun texte identifié » | | Question Q1 : lecture de l'art. 156 dans le texte de 2003 (déjà lu), pas de requête utile |
| retraites/_retraites_salaries_du_secteur_prive.qmd:212 | retraites-inps-etat | **B** | « Aucun texte postérieur … n'est identifié » mais rien dans le volume Retraites ne dit que des numéros du J.O. 2019-2026 manquent (grep `manquent|numéros du` : aucune occurrence dans retraites/) | « Des numéros du *Journal officiel* de 2019 à 2026 manquent : l'absence de texte postérieur identifié ne prouve pas qu'il n'en existe pas. » — après la l. 211 ; même phrase après la l. 383 de `_retraites_agents_publics.qmd` | FTS `"revalorisation" AND pensions AND (retraite OR rentes) AND decret` ≥ mali-2019-30 : seul mali-2021-35 (décret 2021-0768) ; pas de nouvelle revalorisation INPS. Pas C |
| retraites/_retraites_salaries_du_secteur_prive.qmd:259 | retraites-age-l60-cps | A | « Aucun texte identifié ne règle l'articulation des deux âges » | | Question d'interprétation (plan Q2), pas une source |
| retraites/_retraites_salaries_du_secteur_prive.qmd:443 | retraites-inps-revalorisations | A | note l. 440-442 : « périodes sans ligne = sans décret identifié, ce qui n'établit pas qu'aucune revalorisation n'a eu lieu » | | |
| retraites/_retraites_salaries_du_secteur_prive.qmd:518 | retraites-inps-depense | A + C-faible | « Aucune série de dépense … n'est disponible » | | Voir l. 445 |
| retraites/index.qmd:10 | retraites-volume | A | encadré l. 7-9 « Ce que le volume ne peut pas encore dire » | | |

## Résumé chiffré (58 ancres, comptées sur la colonne « Classe » du tableau)

| Classe | Nb | Détail |
|---|---|---|
| A seule | 40 | lacune dite au lecteur, pas de source accessible |
| A + C ferme | 1 | retraites-militaires-ages (l. 387) : textes des limites d'âge trouvés au corpus (loi 02-055, ordonnance 2016-020, statut 2023) |
| A + C (piste précise) | 2 | cotisations-inps-1999 (l. 29 et index l. 153) : NATLEX et INPS, texte à lire |
| A + C-faible (piste publique non vérifiée) | 12 | electricite-apres-2019, ir:342, ir:527, patente-rendement ×2, patente-cgi-2006, synthetique-lf-2014-2015 ×2, synthetique-bareme-2006, retraites-cmss-depense (l. 445), retraites-inps-1999 (l. 103), retraites-inps-depense (l. 518) |
| B (phrase à ajouter) | 3 | cs-agents-apres-2021, ramu-taux (+ C partiel : décrets RAMU 2025 à verser), retraites-inps-etat (+ même phrase l. 383 des agents publics) |
| **Total** | **58** | 55 en A (seule ou avec C), 3 en B ; 15 ancres portent aussi une piste C (1 + 2 + 12), plus ramu-taux en C partiel |

## À retenir pour la suite (ordre d'utilité)

1. **Versement immédiat possible (C ferme)** : limites d'âge des militaires, de la loi 02-055 (mali-2002-36 art. 38, annexes
   A-C) à l'ordonnance 2016-020 (mali-2016-41 art. 44) et au statut de 2023 (mali-2023-07 art. 123, annexe 2) ; modifications
   mali-2022-11. Lire les annexes sur image (couche texte non fiable pour les tableaux) ; lève L-T5/L-P5 de `plan-retraites.md`.
   Le « minimum vital » reste sans montant.
2. **RAMU** : verser au registre mali-2025-10 (décret 2025-0199, taux de couverture, p. 396) et mali-2025-13 (décret 2025-0198,
   p. 502) ; ils précisent « texte postérieur à 2022 » sans fixer de taux de cotisation.
3. **B** : trois phrases ci-dessus (cs-agents-apres-2021, ramu-taux, retraites-inps-etat + agents publics l. 383).
4. **C-faible** : essayer d'ouvrir le CGI 2006 intégral (dgmp.gouv.ml / marchespublics.ml / eregulations) pour art. 10, 11, 74, 130-149 ;
   NATLEX pour la loi 99-041 ; portail finances.ml pour LF 2014/2015 et annexes fiscales 2023-2026 (coton).

## Reports

- Non exécuté (budget) : relecture des fiches `depouillement-patente-synthetique.md` et `depouillement-smig-is.md` ; lecture de
  l'annexe des limites d'âge (pages exactes non relevées) ; ouverture effective des pages NATLEX (403), CGI 2006 (HTML),
  portail finances.ml.
- Pas de requête sur le texte des directives CREE 2024-2025 hors corpus (site de la CREE non consulté).

## Lacunes

- 39 à 61 fascicules par an absents du corpus pour 2019-2026 et **non disponibles au SGG** (404 sur 10 tirés au hasard) : les
  ancres dépendant de ces années (SMIG, PF, CMSS, RAMU, TIPP, denrées 2023, électricité) restent indécidables au corpus ;
  une source hors J.O. (DGI, MEF, INPS, CREE) est la seule voie.
- Clé de l'ancre `_impot_revenu.qmd` : trois ancres sans clé (l. 122, 342, 527), à nommer si le fichier de suivi les reprend.
- Ancres ambiguës : `retraites-cmss-minimum` (196) peut viser aussi les revalorisations CRM d'avant 2019 (dit par le tableau
  l. 55, classée A) ; `retraites-inps-1999` (l. 65) : la lacune est dite en l. 98-102, pas à l'endroit de l'ancre ; classée A.
