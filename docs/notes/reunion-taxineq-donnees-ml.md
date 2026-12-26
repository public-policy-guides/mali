# Éléments pour la réunion des coauteurs TaxIneQ : données d'enquêtes du Mali

Préparé le 26/12/2026 (session mali). Visio des coauteurs TaxIneQ : 5/01 14 h ou 7/01 10 h (date suivie par la session
relations). **Aucune démarche auprès de l'INSTAT avant cette réunion** (règle de l'auteur du 26/12 : ni inscription NADA,
ni acceptation de conditions, ni formulaire de licence ; le second courrier à l'INSTAT est suspendu).
Principe retenu par l'auteur : partir des données brutes les plus en amont et documenter leur histoire avant de choisir un lot.
Détail et preuves : `enquetes-genealogie.md` (ce dossier) ; registre commun des demandes :
`roadmap/docs/notes/demandes-donnees.yml` (rendu `demandes-donnees-afrique-ouest.md`, section Mali).

## 1. EMOP 2011 : la base de la reproduction TaxIneQ (point le plus fragile)

- **Lot détenu** : copie du Dropbox du projet (`Projet_Micro_Sim/data/micro/MLI/raw/ML_EMOP_2011`), version et origine
  inconnues. La consommation de la reproduction repose sur un **fichier dérivé** :
  `Depenses_Consommation ensemble_Coefficie_Thomas_TP_ber.dta` (3 077 866 lignes, daté du 02/07/2019 ; dépenses
  produit × passage, seuils, poids, équivalents adultes, loyer imputé, une quarantaine de colonnes ajoutées).
- **Questions** : qui a produit ce fichier en 2019 (« Thomas » ?), à partir de quels fichiers INSTAT et avec quels
  programmes ? Les revenus imputés par tirages Stata (6 colonnes « conditionnelles » du lignage) : la graine ou les
  tirages sont-ils conservés ?
- **Manques déjà repérés (Q37)** : chefs de ménage absents du fichier individus du passage 3 ; pas de fichier ménage pour
  les passages 2 à 4 ; aucun rapport du passage 4 (absent aussi du NADA). Un coauteur en a-t-il une copie ?
- Deux versions des individus du passage 2 coexistent (« Final » 2012, 231 variables ; « Definitif » 2014, 242) :
  laquelle fait foi ?

## 2. MICS-ELIM 2009-2010 : le dossier « ELIM » ne contient pas l'ELIM

- Le dossier détenu est la diffusion MICS4 de l'UNICEF (`hh`, `hl`, `ch`, `wm`, `tn`) plus un fichier de bien-être
  construit (`all2009.dta`, 2011). **Les 4 fichiers bruts de l'ELIM** (ménage, individus, dépenses, pondération) manquent.
  Aucun code ne lit ce dossier aujourd'hui.
- **Question** : une réplication 2009-2010 est-elle prévue ? Sinon, l'ELIM peut attendre.

## 3. EHCVM 2018 et 2021 (diffusion Banque mondiale, complète, dernière version)

- 2018 (cat. 4295, v03) : 52/52 fichiers ; données PRIX et NSU non publiées, donc `ehcvm_conso` non reconstructible ;
  aucun programme de construction des `ehcvm_*` ; la v03 (novembre 2026) a remplacé 6 sections sans republier les
  construits de 2022. Non employée par le pipeline (Mali seulement en 2021).
- 2021 (cat. 6275, v02) : 49/49 fichiers, mais **sections 18 (pêche), 20B (gouvernance), 20C (insécurité) absentes**
  (questionnaire de vague 1 seulement) et `ehcvm_nsu` = facteurs de conversion, pas les relevés ; les do-files annoncés au
  § 7.4 du document d'information de base manquent ; 11 sections remplacées en v02 sans note. Effet chiffrable : revenus de
  la pêche omis.
- **Questions** : les coauteurs ont-ils les do-files des `ehcvm_*`, les sections 18/20B/20C ou les relevés NSU ? Ont-ils
  déjà eu accès aux lots INSTAT sous licence (cat. 154 et 162) ?

## 4. Accès à l'amont par l'INSTAT (NADA, relevé du 26/12, rien d'engagé)

| Lot | Catalogue NADA | Microdonnées | Documentation |
|---|---|---|---|
| EMOP 2011 | 7 | « accès direct » : compte NADA + acceptation des conditions d'usage | libre ; 4 rapports déjà sous `~/data` |
| MICS-ELIM 2009-2010 | 41 | idem cat. 7 | libre ; 4 documents versés le 26/12 |
| EHCVM 1 | 154 | « sur demande » : compte + formulaire de licence examiné par l'INSTAT | libre ; 13 documents versés (questionnaire FOCUS vague 1 en erreur) |
| EHCVM 2 | 162 | idem cat. 154 | libre ; 3 documents versés |

Conditions d'usage (cat. 7 et 41) : pas de redistribution sans accord écrit de l'Archive nationale des données ; usage
statistique ou de recherche ; copie des publications à l'INSTAT. Dictionnaires des données en erreur (HTTP 500) : le
contenu des lots sous licence est inconnu. Une première demande écrite (s18, s20b, s20c, NSU 2021) est partie le 25/12 ;
la suite est regroupée dans un brouillon unique de la session relations, suspendu jusqu'à la réunion.

**Questions** : qui ouvre le compte NADA et au nom de quelle institution (demande commune TaxIneQ) ? Les conditions
d'usage autorisent-elles le dépôt des fichiers dans l'espace partagé du projet ? Faut-il demander la licence pour 154 et
162 en même temps que les sections manquantes ?

## 5. Ce que l'on attend de la réunion

1. L'origine du fichier de dépenses EMOP de 2019 et ses programmes (débloque la reproduction figée).
2. Les copies éventuelles des fichiers manquants (EMOP passages 2 à 4, sections EHCVM 2021, do-files).
3. Une position commune sur l'accès NADA (compte, institution, licence 154/162) et sur le brouillon unique à l'INSTAT.
