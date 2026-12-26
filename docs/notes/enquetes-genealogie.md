# Généalogie des microdonnées d'enquêtes ménages — EHCVM 2018-2019, EHCVM 2021-2022, EMOP 2011, MICS-ELIM 2009-2010

Date : 26/12/2026. Enquête en lecture seule (métadonnées, en-têtes `.dta`, archives, catalogues en ligne). Racine des
données : `~/data/mali/` (abrégée `D/`). Modèle suivi : `cote-divoire/docs/notes/enquetes-genealogie.md`.

Principe appliqué : partir du lot le plus en amont, comprendre qui l'a produit et retraité, vérifier qu'on l'a en entier.
« Vérifié » = constaté sur le fichier ou la page citée ; « non vérifié » = signalé comme tel.

## Contrôles communs (faits vérifiés)

- **Empreintes.** Les SHA-256 consignés concordent avec les fichiers (`sha256sum -c`, 26/12) : EHCVM 2018 et 2021
  (archives, JSON, XML, PDF listés dans `PROVENANCE.txt`), EMOP 2011 (19 fichiers, `SHA256SUMS`), ELIM 2010 (24 fichiers).
- **Extraits = archives (EHCVM).** Chaque `.dta` extrait comparé par CRC32 au membre de l'archive Stata
  (script `/tmp/mli_zip.py`) : 2018 52/52 identiques, 2021 49/49. Aucun extrait retouché.
- **`collection/` n'est pas un retraitement.** `D/ehcvm/{2018,2021}/collection/` ne contient que des liens symboliques
  (52 et 49, 0 fichier ordinaire ; cible p. ex. `../ehcvm_conso_mli2018.dta`), lus par openfisca-survey-manager via
  `~/.config/openfisca-survey-manager/raw_data.ini`, section `[ehcvm_mali]` (`2018 = …/mali/ehcvm/2018/collection/`,
  `2021 = …/2021/collection/`). Le manifeste `core/docs/notes/manifeste-data-projet.yml` les déclare « sorties-modele »
  écrites par openfisca-survey-manager : libellé discutable pour des liens vers des données brutes (signalé, non modifié).
- **Fichiers attendus contre détenus.** `documentation/microdonnees/conformite.csv` (outil `ppg-microdata`, 21/12)
  compare chaque lot au dictionnaire du JSON de la Banque mondiale. EMOP et ELIM n'ont ni JSON ni `conformite.csv` :
  comparaison faite ici à la main contre le catalogue de l'INSTAT (en-têtes lus par `pyreadstat`, `metadataonly=True`).
- **Section `[mali]` de `raw_data.ini`** : `consommation_2011` et `revenus_harmonises_2011` pointent sur
  `~/Dropbox/Projet_Micro_Sim/resultats/TaxeIneq_{prdt,inc_harm}_MLI.dta` : ce sont les fichiers finaux TaxIneq (oracle),
  pas une enquête ; hors du périmètre de cette note.

---

## 1. EHCVM 2018-2019 (EHCVM-1)

### (a) Arbre et versions

- **Producteur primaire** : Institut national de la statistique (INSTAT), « authoring entity » et collecteur
  (JSON `study_desc.authoring_entity`, `method.data_collection.data_collectors`). Deux visites : 10-12/2018, 04-07/2019
  (`coll_dates`). Base de sondage : 6e édition de l'EMOP 2017-2018, elle-même tirée du RGPH 2009 (`sampling_procedure`).
- **Appuis** : Commission de l'UEMOA et Banque mondiale, « Collaborated in design, implementation and analysis » ;
  financement Banque mondiale (`production_statement`). Contact de diffusion : INSTAT, instatmali2014@yahoo.fr.
- **Diffuseurs** :
  1. Microdata Library de la Banque mondiale, catalogue 4295, `MLI_2018_EHCVM_v03_M`, DOI 10.48529/q7pw-3548 ;
     « Created Feb 15, 2022 · Updated Nov 17, 2026 » (https://microdata.worldbank.org/index.php/catalog/4295, lue le 26/12).
  2. NADA du PHMECV (UEMOA), catalogue 47, `MLI-PHMECV-V1.0`, créé et modifié le 13/04/2021
     (https://phmecv.uemoa.int/nada/index.php/catalog/47, lue le 26/12). **Lot différent** : son dictionnaire ne compte
     que 4 fichiers construits (`ehcvm_individu` 46 014 × 52, `ehcvm_menage` 6 602 × 34, `ehcvm_welfare` 6 602 × 34,
     `ehcvm_conso` 366 639 × 11 ; mêmes effectifs que la Banque) (`/catalog/47/data-dictionary`). Sa documentation
     (questionnaires ménage, communautaire « focus », PRIX, **NSU**, nomenclatures) est détenue :
     `D/ehcvm/2018/documentation/questionnaires-uemoa/` (16 fichiers, `.urls.tsv`).
  3. **NADA de l'INSTAT** (Archive nationale des données du Mali), catalogue 154, `MLI-INSTAT-EHCVM1-2014` (sic),
     « Fichiers sous licence », version « V01 », date « 2014 » (sic), dernière modification 10/11/2026
     (https://microdata.instat.ml/index.php/catalog/154, lue le 26/12). Dictionnaire en ligne : **erreur HTTP 500** ;
     l'export JSON (`/metadata/export/154/json`) ne liste aucun fichier de données. Contenu du lot sous licence inconnu.
  4. IHSN : métadonnées `MLI_2018_EHCVM_v02_M` (version antérieure ; https://catalog.ihsn.org/catalog?sk=mali+ehcvm).
- **Versions** (JSON `version_statement.version_notes`) : v01 sections + `ehcvm_ponderations/individu/menage/welfare` ;
  v02 ajout de `grappe_gps_mli2018` ; v03 « Updated datasets » : `s01_me`, `s06_me`, `s10_2_me`, `s16a_me`,
  `s16c_me_gnb2018` (sic : nom de la Guinée-Bissau, coquille de la note), `s04_co`. Le titre du DDI est encore
  `MLI_2018_EHCVM_v02_M` (`doc_desc.title`) alors que son `idno` est v03 : coquille de métadonnées.
  Les dates des membres de l'archive Stata confirment (`/tmp/mli_zip.py`) : 45 fichiers du 11/02/2022 (v01),
  `grappe_gps` du 30/08/2022 (v02), `s04_co`, `s06_me`, `s10_2_me`, `s16a_me`, `s16c_me` du 02/11/2026 et `s01_me` du
  07/11/2026 (v03). Les archives CSV et SPSS portent les mêmes 6 fichiers au 16/11/2026.
- **Nous détenons la dernière version de la Banque (v03)**, téléchargée le 21/12/2026 dans les trois formats
  (`D/ehcvm/2018/PROVENANCE.txt`).

### (b) Fichiers officiels contre détenus

52 fichiers au dictionnaire (39 sections ménage `s*_me`, 7 communautaires `s*_co`, `grappe_gps`, 5 `ehcvm_*`) ; 52 dans
chaque archive et 52 extraits. `conformite.csv` : 51/52 conformes dans chaque lot ; **un écart** : `s07b_me_mli2018`
(159 968 lignes conformes) a 16 variables au lieu de 17, `v12` du dictionnaire absente (Stata et SPSS), les lots CSV et
SPSS ayant en plus `s07bq03a0`. Explication probable (vérifiée sur la note CEQ, pas sur le DDI) : le fichier porte deux
variables qui ne diffèrent que par la casse, `s07bq03a` et `s07Bq03a` (cette dernière en vague 1 seulement), que le
dictionnaire nomme différemment ; correctif de lecture `s07bq03a__2` dans openfisca-data-manager
(`~/projets/openfisca-ceq-afrique-ouest/docs/notes/plan-ehcvm-taxineq.md`, entrées du 21/12). Pas de fichier manquant.

**Documentation manquante côté Banque** : les 7 documents de l'étude (questionnaires, nomenclatures, document
d'information de base) renvoient `RESOURCE_FILE_NOT_FOUND` (`PROVENANCE.txt`, 21/12) ; questionnaires obtenus au
PHMECV ; **document d'information de base 2018 non détenu**.

### (c) Brut contre dérivé ; usage par le pipeline

- **Sections brutes** (apurées, anonymisées) : `s00_me` à `s20_me`, `s00a_co` à `s05_co`. `s00_me` compte 6 602
  ménages = `ehcvm_welfare` : sections réduites à l'échantillon final (pas de trace des non-réponses).
- **Construits** : `ehcvm_conso`, `ehcvm_welfare`, `ehcvm_individu`, `ehcvm_menage`, `ehcvm_ponderations`
  (551 grappes × 2 variables), `grappe_gps` (549 grappes). Constructeur non nommé dans le JSON ; aucun programme publié trouvé.
- **Reconstruction depuis le brut : impossible en l'état.** Les questionnaires PRIX et NSU sont publiés (PHMECV), **pas
  leurs données** (absentes du dictionnaire Banque ; le lot PHMECV 47 ne liste que 4 construits).
- **Fragilité de version** : la v03 a remplacé 6 fichiers (dont `s01_me`, module individuel) en novembre 2026 sans
  republier les construits (février 2022). Cohérence non mesurée.
- **Pipeline : non employé.** Le builder EHCVM d'openfisca-ceq-afrique-ouest (worktree
  `~/projets/afrique-ouest-lab28/openfisca_ceq_afrique_ouest/data/ehcvm/` @ 4fe3610, et `ceq-ao-out06` @ 2ecdda1) ne
  configure Mali qu'en 2021 (`EnqueteEhcvm("mli", 2021)` dans `revenus_2021.py` et `produits.py` ; `revenus_2018.py` ne
  configure que la CIV). La collection survey-manager `ehcvm_mali` 2018 est construite (52 tables, plan CEQ du 21/12).

### (d) Verdict

**Lot complet de la Banque mondiale, dernière version (v03)**, sans altération (un écart de nommage de variable dans
`s07b`, connu). Pas l'amont absolu : sections publiques réduites à l'échantillon final, données PRIX et NSU 2018 non
diffusées par la Banque ni le PHMECV, programmes non publiés. **Un diffuseur plus en amont existe et n'a pas été
exploré** : le NADA de l'INSTAT (cat. 154, fichiers sous licence) ; son contenu est inconnu (dictionnaire en panne).

### (e) Indécidables

- Le lot sous licence de l'INSTAT (cat. 154) contient-il PRIX, NSU, non-répondants ou programmes ? Dictionnaire en
  erreur 500 ; seule une demande d'accès (compte, formulaire) trancherait.
- Cohérence des construits de 2022 avec les 6 sections v03 de 2026.

---

## 2. EHCVM 2021-2022 (EHCVM-2)

### (a) Arbre et versions

- **Producteur primaire** : INSTAT (`authoring_entity`) ; visites 10-12/2021 et 04-07/2022 (`coll_dates`) ; même
  base de sondage que 2018, dénombrement refait dans les mêmes grappes (`sampling_procedure`). Selon le NADA de l'INSTAT,
  6 602 ménages échantillonnés, **6 143 enquêtés** (perte de 459) (https://microdata.instat.ml/index.php/catalog/162).
- **Appuis** : UEMOA et Banque mondiale (conception, analyse ; financement Banque) ; **déposant** : Banque mondiale
  (`distribution_statement.depositor`).
- **Diffuseurs** :
  1. Microdata Library, catalogue 6275, `MLI_2021_EHCVM-2_v02_M`, « Created Aug 02, 2024 · Updated Nov 19, 2026 »
     (https://microdata.worldbank.org/index.php/catalog/6275, lue le 26/12). Pas de note de version dans le JSON
     (`version_notes` vide) ; seulement « Version 02 (November 2026). Dataset updates. » (`doc_desc.version_statement`).
  2. NADA PHMECV, catalogue 63, `MLI-EHCVM-V2.0`, créé et modifié le 20/11/2023
     (https://phmecv.uemoa.int/nada/index.php/catalog/63) : dictionnaire **vide** en ligne ; questionnaires ménage Excel
     (détenus : `documentation/questionnaires-uemoa/MLI-EHCVM2-QNR-MEN-EXCEL-VAGUE{1,2}.xlsm`).
  3. **NADA de l'INSTAT**, catalogue 162, `MLI-INSTAT-EHCVM2-2021`, « Fichiers sous licence », version « V02 »,
     dernière modification 18/11/2026 (https://microdata.instat.ml/index.php/catalog/162, lue le 26/12). Dictionnaire en
     **erreur HTTP 500** ; export JSON sans liste de fichiers. Documentation : questionnaires vagues 1 et 2 (DOCX),
     rapport « Profil et déterminants de la pauvreté au Mali – 2021 » (`/catalog/162/related-materials`).
  4. IHSN : métadonnées `MLI_2021_EHCVM-2_v02_M` (pas de données).
- **Versions** : v01 (août 2024) puis v02 (19/11/2026). Dates de l'archive Stata 14 : 38 fichiers du 02/08/2024,
  **11 remplacés le 19/11/2026** : `s01_me`, `s02_me`, `s04_co`, `s04a_me`, `s06_me`, `s10b_me`, `s11_me`, `s13_2_me`,
  `s15_me`, `s16a_me`, `s16c_me` (idem SPSS ; l'archive CSV est entièrement datée du 19/11/2026). Ce que ces mises à
  jour changent n'est documenté nulle part.
- **Nous détenons la dernière version de la Banque (v02)**, téléchargée le 21/12/2026 (`D/ehcvm/2021/PROVENANCE.txt`),
  trois formats ; plus le document d'information de base (FR et EN) et les questionnaires PDF du catalogue 6275
  (`documentation/banque-mondiale-6275/`).

### (b) Fichiers officiels contre détenus

49 fichiers au dictionnaire (35 sections ménage, 5 communautaires, `calorie_conversion_wa_2021`, 8 `ehcvm_*`) ; 49
dans chaque archive (l'archive CSV en a 98 : chaque table plus son `_dictionary.csv`) et 49 extraits ; tous conformes
(`conformite.csv` : 196 « True », 4 lots × 49).

**Manque au regard du questionnaire (vérifié, cœur de la demande à l'INSTAT)** :

| Élément | Questionnaire | Diffusion Banque (6275) | Côte d'Ivoire 2021 (pour comparaison) |
|---|---|---|---|
| Section 18 « Pêche » | onglet `S18_Peche` du questionnaire **vague 1** ; **absent du questionnaire vague 2** | absente | `s18_1_me` à `s18_5_me` |
| Section 20B « Gouvernance » | onglet `S20B_Gouvernance`, vague 1 seulement | absente | `s20b_1_me` à `s20b_3_me` |
| Section 20C « Insécurité » | onglet `S20C_Insecurite`, vague 1 seulement | absente | `s20c_me` |
| NSU | collecte complémentaire 14-15/06/2021 ; NSU agricole 9-23/11/2022 | `ehcvm_nsu_mli2021` = **facteurs de conversion** (8 713 × 5 : région, milieu, produit, unité, taille, poids), pas les relevés ; NSU agricole absente | `ehcvm_nsu` = relevés CAPI (53 078 lignes) |

Sources : noms d'onglets des deux `.xlsm` (lecture `openpyxl`, 26/12) ; dictionnaire JSON 6275 ; comparaison des listes
de fichiers `D/ehcvm/2021` contre `~/data/cote_d_ivoire/ehcvm/2021` ; document d'information de base
(`documentation/mli_ehcvm2_information_de_base.pdf`, § 2.3, § 7.3 et tableau final des bases : il passe de la section 17
à la 19 et ne cite pour la 20 que `s20a_me`). La description de la section 19 mentionne pourtant les équipements « de
pêche ». **Conséquence** : si les sections 18, 20B et 20C existent, elles ne couvrent vraisemblablement que la vague 1
(2 831 des 6 143 ménages selon le tableau de l'échantillon du même document) ; les avoir supprimées du questionnaire de
vague 2 peut expliquer leur retrait de la diffusion (hypothèse, non vérifiée).

**Demande à l'INSTAT** : le relevé `roadmap/docs/notes/enquetes-pistes-demande.md` (n° 4) identifie ce manque et le canal
(formulaire « Contact » de https://microdata.instat.ml/) ; `roadmap/docs/notes/backlog.md` (l. 113) porte encore la tâche
« RELATIONS : demandes écrites groupées — INSTAT (s18/s20b/s20c EHCVM 2021, EMOP passage 3) » **non cochée**. L'envoi
du 25/12 signalé par la consigne n'est **pas retrouvé** dans les dépôts consultés (aucune trace datée) : à consigner par
la session « relations ». Pour la demande, préciser « vague 1 » et ajouter : relevés NSU (consommation 2021 et agricole
2022), journal des changements v02.

### (c) Brut contre dérivé ; usage par le pipeline

- **Sections brutes** : `s00_me` à `s20a_me`, `s00_co` à `s04_co`. Contrairement à la Côte d'Ivoire 2021, `s00_me` ne
  garde que **6 143 ménages** = `ehcvm_welfare` (les 459 non enquêtés n'y sont pas).
- **Données annexes** : `ehcvm_prix` (relevé de prix, 175 352 × 12), `ehcvm_nsu` (facteurs, voir ci-dessus),
  `ehcvm_ihpc` (60 mois), `calorie_conversion_wa_2021` (table régionale, 177 produits).
- **Construits** : `ehcvm_conso` (393 480 × 15), `ehcvm_welfare` (6 143 × 44), `ehcvm_individu` (43 472 × 59),
  `ehcvm_menage` (6 143 × 41 : pas les lignes vides constatées en CIV), `ehcvm_ponderations` (6 143 × 4). Le document
  d'information de base affirme que « les do-files ayant permis de créer ces bases de données sont archivés et
  accompagnent ces fichiers » (§ 7.4) : **ils ne sont pas dans la diffusion Banque** (aucun `.do` dans les trois archives).
- **Pipeline : mixte**, comme en CIV. `MLI_2021` (`revenus_2021.py` l. 332 sq., worktrees `afrique-ouest-lab28` et
  `ceq-ao-out06`) lit les construits `ehcvm_welfare`, `ehcvm_conso`, `ehcvm_individu`, `ehcvm_menage` et les sections
  brutes (`s01`, `s04`, `s05`, `s10b`, `s11`, `s13_2`, `s15`, `s16b-d`, `s17`…) ; `produits.py` (`MLI_2021_PRODUITS`)
  lit `ehcvm_conso`. **Volet pêche omis** faute de tables `s18` (journalisé ; test
  `test_ehcvm_revenus_2021_mli.py` l. 123 : « Aucune table s18_* dans la collection Mali 2021 : volet pêche omis »).
  Les sections remplacées en v02 (`s01`, `s04a`, `s11`, `s13_2`, `s15`, `s16a`, `s16c`) sont lues ; les tests portent
  sur la v02 (téléchargement du 21/12).

### (d) Verdict

**Lot complet de la Banque mondiale, dernière version (v02)**, sans altération, mais **incomplet au regard du
questionnaire** : sections 18, 20B, 20C (vague 1) et relevés NSU non diffusés ; programmes annoncés mais absents.
Le diffuseur plus en amont est l'INSTAT (NADA cat. 162, fichiers sous licence ; contenu non vu). Pour le pipeline, le
seul effet chiffrable du manque est l'omission des revenus de la pêche.

### (e) Indécidables

- Les sections 18/20B/20C ont-elles été collectées (vague 1) et apurées ? Seul l'INSTAT peut le dire.
- Le lot sous licence de l'INSTAT (cat. 162) est-il plus complet que celui de la Banque ?
- Nature des corrections v02 (11 fichiers).

---

## 3. EMOP 2011 (Enquête modulaire et permanente auprès des ménages)

### (a) Arbre et versions

- **Producteur** : INSTAT (ministère de l'Aménagement du territoire et de la Population) ; quatre passages en 2011
  (questionnaires des passages 1 à 4 et du volet grappe détenus dans `D/emop/2011/DOC/`).
- **Diffuseur officiel** : NADA de l'INSTAT, catalogue 7, `MLI-INSTAT-EMOP-2011`, « Accès direct » après acceptation
  des conditions (pas de redistribution sans accord écrit de l'Archive nationale des données), date de version
  « 2013-11 » (export JSON `/metadata/export/7/json` ; https://microdata.instat.ml/index.php/catalog/7/get-microdata,
  lues le 26/12). Dictionnaire en ligne : **erreur HTTP 500** ; liste officielle des fichiers non obtenue. Le backlog
  roadmap (l. 92) note « microdonnées sans compte impossibles ». IHSN cat. 6673 : « data not available » (relevé
  `enquetes-pistes-demande.md`, non relu ici).
- **Lot détenu : pas le lot officiel.** `D/emop/2011/PROVENANCE.md` : copié le 25/12/2026 depuis
  `~/Dropbox/Projet_Micro_Sim/data/micro/MLI/raw/ML_EMOP_2011` (dossier du projet TaxIneq), « provenance amont à
  compléter ». Seuls les 4 rapports de `DOC-instat/` viennent du NADA (téléchargés le 25/12, `.urls.tsv`).

### (b) Fichiers détenus (en-têtes lus, `pyreadstat` métadonnées seules)

| Fichier | Lignes × variables | Date du fichier | Nature probable |
|---|---|---|---|
| `Base_Menage_passage_1.dta` | 7 095 × 78 | 30/08/2012 | brut apuré, ménages P1 |
| `Base_Individu_Final_Passage_2.dta` | 81 350 × 231 | 30/08/2012 | brut apuré, individus P2 |
| `Base_Individu_Definitif_P1` … `P4.dta` | 78 354 × 67 ; 81 350 × 242 ; 78 140 × 371 ; 84 299 × 69 | 28/01/2014 | « définitifs » par passage |
| `Analyse_Caract_Menage_CorrigÇ.DTA` | 6 912 × 132 | 28/01/2014 | logement et biens, « corrigé » (W1 pondération) |
| `Base_Pauvrete_Subjective.dta` | 6 993 × 47 | 28/01/2014 | module |
| `EMOP_Migration_Transferts_2_dec.dta` | 6 989 × 67 | 28/01/2014 | module |
| `Depenses_Consommation ensemble_Coefficie_Thomas_TP_ber.dta` | 3 077 866 × 87 | 02/07/2019 | **dérivé** : dépenses produit × passage, plus seuils, poids (`poimen`), équivalents adultes, loyer imputé, et ~40 colonnes ajoutées (`ind_a1`, `V10_ach1`, `ALT_ach1y`…) |
| `Base_menage_dynamique_2001-2013.dta` | 30 581 × 49 | 27/09/2017 | **dérivé** : fichier de bien-être harmonisé 2001-2013 (`enq`, `welfare`, `pauv`, `zref`), toutes enquêtes |

Deux versions coexistent pour les individus du passage 2 (« Final » 2012, 231 variables ; « Definitif » 2014, 242).
Le nom et la date du fichier de dépenses (2019, « Coefficie_Thomas_TP ») désignent un retraitement postérieur, d'auteur
non documenté.

### (c) Usage par le pipeline

Le module `openfisca_ceq_afrique_ouest/data/emop_2011/` (worktrees `afrique-ouest-lab28`, `ceq-ao-out06`,
`afrique-ouest-test-mali`) reproduit les fichiers TaxIneq MLI à partir de : `Depenses_Consommation…ber.dta`,
`Base_Menage_passage_1.dta`, `Base_Individu_Definitif_P1.dta`, `Base_Individu_Definitif_P3.dta`,
`EMOP_Migration_Transferts_2_dec.dta` (`enquete.py` l. 12-17) ; dossier passé par `OPENFISCA_MALI_EMOP_2011`.
Lignage : `data/emop_2011/LIGNAGE.md` (`TaxeIneq_inc_harm_MLI` : 21 colonnes « verified », 6 « conditional »
car revenus imputés par tirages Stata non reproductibles ; `TaxeIneq_prdt_MLI` : 4 « verified », 1 « rounded »).
**La consommation repose donc sur le fichier dérivé de 2019**, pas sur un brut officiel.

### (d) Verdict

**Lot de travail TaxIneq, non tracé, partiellement dérivé.** Le lot officiel existe (NADA INSTAT cat. 7) mais n'a pas été
téléchargé ; on ne peut dire ni s'il est complet par rapport au nôtre ni si le fichier de dépenses en est un
sous-produit fidèle. C'est le choix le plus fragile des quatre lots.

### (e) Indécidables

- Liste officielle des fichiers (dictionnaire en erreur 500) ; existence d'un fichier ménage pour les passages 2 à 4.
- Auteur et méthode du fichier de dépenses de 2019 (agrégation par passage, colonnes `ALT_*`).

---

## 4. MICS-ELIM 2009-2010 (dossier `elim/2010`)

### (a) Arbre et versions

- **Enquête conjointe** : MICS4 (UNICEF, Cellule de planification et de statistique du secteur santé) et ELIM 2009
  (Enquête légère intégrée auprès des ménages, volet dépenses, INSTAT), même échantillon.
- **Diffuseurs** : NADA de l'INSTAT, catalogue 41, `MLI-INSTAT-MICS-ELIM-2009-v01`, « Accès direct »
  (https://microdata.instat.ml/index.php/catalog/41, lue le 26/12) ; dictionnaire (`/catalog/41/data-dictionary`) :
  `ELIM2009_Menage` 9 235 × 165, `ELIM2009_Individu` 88 048 × 66, `ELIM2009_Dépenses_maitre` 9 235 × 54,
  `ELIM2009_pondération` 932 × 2, `MICS_Ménages` 13 980 × 166, `MICS_Individus` 132 471 × 68, `MICS_Enfants`
  24 493 × 336, `MICS_Femmes` 28 846 × 282 (effectifs relevés sur la page, lecture automatique à recontrôler). Aussi :
  NADA INSTAT `MLI-INSTAT-MICS-2010` (MICS seul, sous licence ; numéro de catalogue non relevé) ; IHSN
  `MLI_2009_MICS-ELIM_v01_M` (non ouvert).
- **Lot détenu** : copié le 25/12/2026 depuis `~/Dropbox/Projet_Micro_Sim/data/micro/MLI/raw/ML_ELIM_2010`
  (`D/elim/2010/PROVENANCE.md`), provenance amont non documentée. `DONNEES/Read me_Mali.txt` (2016) est la notice de
  la diffusion MICS4 de l'UNICEF (« Five SPSS data files… hh, hl, tn, wm, ch »).

### (b) Fichiers officiels contre détenus

| Détenu | Lignes × variables | Correspond à |
|---|---|---|
| `hh.dta` | 13 980 × 168 | `MICS_Ménages` (13 980 × 166) |
| `hl.dta` | 132 471 × 68 | `MICS_Individus` (132 471 × 68) |
| `ch.dta` | 24 493 × 335 | `MICS_Enfants` (24 493 × 336) |
| `wm.dta` | 28 846 × 283 | `MICS_Femmes` (28 846 × 282) |
| `tn.dta` | 35 810 × 25 | moustiquaires (absent du dictionnaire INSTAT) |
| `all2009.dta` (créé le 09/06/2011) | 9 235 × 38 | **dérivé** : ménages ELIM avec `welfare` (dépense par tête), `zref`, `quintile`, `gse`, poids |

**Manquent tous les fichiers ELIM bruts** : `ELIM2009_Menage`, `ELIM2009_Individu`, `ELIM2009_Dépenses_maitre`,
`ELIM2009_pondération`. Le dossier « ELIM » détenu est en réalité la diffusion MICS4 de l'UNICEF plus un fichier de
bien-être construit ; les questionnaires ELIM (dépenses communes, individuelles, prix) sont dans `DOC/`, pas leurs
données. Écarts de ±1-2 variables MICS : versions différentes (UNICEF contre INSTAT), non détaillés.

### (c) Usage par le pipeline

Aucun code ne lit `D/elim/2010` (recherche `rg` dans `~/projets`, hors `.git`, 26/12). L'oracle TaxIneq MLI est
désigné « ELIM/EMOP 2011 » dans `produits.py`, mais son lignage (`LIGNAGE.md`) ne cite que l'EMOP 2011.

### (d) Verdict

**Lot MICS (UNICEF) plus un dérivé ; pas de données ELIM brutes.** Le volet dépenses de l'ELIM 2009 est en accès direct
au NADA de l'INSTAT (cat. 41) et n'est pas détenu.

---

## Synthèse

| Enquête | Lot détenu | Dernière version ? | Complet au regard du diffuseur ? | Amont absolu ? | Pipeline CEQ |
|---|---|---|---|---|---|
| EHCVM 2018 | BM 4295 v03 (3 formats) | oui pour la BM (17/11/2026) | oui, 52/52 (écart de nom `v12` dans `s07b`) | non : PRIX/NSU, programmes ; lot INSTAT 154 sous licence non vu | non employée (collection construite) |
| EHCVM 2021 | BM 6275 v02 (3 formats) | oui pour la BM (19/11/2026) | oui, 49/49 ; **mais s18, s20b, s20c, relevés NSU absents de la diffusion** | non ; lot INSTAT 162 sous licence non vu | mixte ; pêche omise |
| EMOP 2011 | copie Dropbox TaxIneq | inconnue | inconnu (dictionnaire INSTAT en erreur) | non : dépenses = dérivé de 2019 | oui (reproduction TaxIneq) |
| MICS-ELIM 2009 | copie Dropbox (MICS UNICEF + `all2009`) | inconnue | **non : 4 fichiers ELIM manquants** | non | non employée |

## Choix passés à revoir

1. **EMOP 2011** : le pipeline lit un fichier de dépenses retraité en 2019, d'auteur inconnu, au lieu du lot de l'INSTAT
   (cat. 7, accès direct après inscription). À télécharger et comparer avant de figer la reproduction.
2. **ELIM 2009** : le dossier ne contient pas l'ELIM ; si une réplication 2010 est envisagée, télécharger cat. 41.
3. **EHCVM 2018 et 2021** : la Banque n'est pas le diffuseur le plus en amont ; l'INSTAT (cat. 154 et 162, sous licence,
   modifiés en novembre 2026) peut détenir un lot plus complet. À demander avec les sections manquantes.

## Reports (à verser au backlog)

1. Demande INSTAT (accord requis, envoi à un tiers) : s18, s20b, s20c (vague 1), relevés NSU 2021 et NSU agricole 2022,
   do-files des `ehcvm_*` 2021 (annoncés au § 7.4 du document d'information de base), journal v02 ; et accès aux lots
   sous licence 154/162. Une première demande (s18, s20b, s20c, tables NSU) est partie le 25/12 vers 23 h 57 à contact@instat-mali.org
   (message intercom de la session relations, 25/12 ; relance unique le 15/01) ; le reste de la liste est à y joindre.
2. Ouvrir un compte NADA INSTAT et télécharger EMOP 2011 (cat. 7) et MICS-ELIM 2009 (cat. 41), dépôt sous `~/data`
   avec accord ; comparer au lot Dropbox (fichiers, effectifs, SHA).
3. Retenter les dictionnaires INSTAT (cat. 7, 154, 162 : HTTP 500 le 26/12).
4. Tester la cohérence des construits avec les sections remplacées (2018 v03 : 6 fichiers ; 2021 v02 : 11).
5. Document d'information de base EHCVM 2018 Mali introuvable (BM : fichier manquant) : chercher au PHMECV / INSTAT.
6. Requalifier dans le manifeste `mali/ehcvm/*/collection` (liens vers bruts, pas « sorties-modele »).
