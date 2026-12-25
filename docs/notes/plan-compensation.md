# Plan du volume « La compensation » : électricité, carburants, denrées et intrants

Architecte, 2026-12-25. Matériau : `docs/notes/depouillement-compensation.md` (statuts V / W / A) et
`docs/notes/piste-compensation.md`. **Aucun fait ajouté** : tout chiffre ci-dessous renvoie à la note
(§ entre crochets). Les plans structurés `docs/notes/compensation-<chapitre>-plan.yml` (schéma
`socle.squelette.Plan`) ne sont pas encore écrits (voir Reports).

## 0. Décisions qui valent pour les trois chapitres

- **Type de chapitre** : trois chapitres thématiques d'un volume neuf (`site/fr/compensation/`), un
  dispositif YAML chacun. Aucun ne dépasse le seuil de scission ; le troisième porte **deux politiques**
  (denrées et engrais) : voir § 3.0.
- **Peu de ruptures lues.** Chaque chapitre n'a qu'**un** texte fondateur dont l'article a été lu (ord.
  00-019 et ses textes jumeaux de 2000 ; loi 01-064 ; décret 02-483 et arrêté 2021-4712), suivi de textes
  d'application. Conformément à la règle 15, on ne promeut pas d'étape en rupture : chaque vue d'ensemble
  porte le tableau **« Loi fondatrice et principales étapes »** (2 à 5 étapes), pas un tableau de
  ruptures. Les lectures concurrentes sont données (§ 1.2, 2.2, 3.2).
- **Ce que les lois cherchent** : la note ne relève aucun exposé des motifs. On cite les intitulés, les
  rubriques d'articles et les **considérants des directives CREE** (cités comme tels). Ailleurs : « objet
  non relevé ». L'idée de « lissage des prix à la pompe » vient du DPBEP 2022-2024 (contexte, pas objet de
  la loi de 2001).
- **Familles de chiffres** (règle 10), jamais mêlées sur une même figure : *budgétaire* (État Q du PLF 2026 ;
  TOFE des PLF 2026-2027 ; DPBEP) ; *déclarations officielles hors J.O.* (communiqués ONAP, conférence de
  presse AMAP 2022 : statut W, signalés comme tels) ; *études* (Koné et al. 2019 sur les engrais). La
  presse de statut A ne paraît pas dans le texte publié (backlog).
- **Dénominateurs disponibles dans le dépôt** : `ml-tofe-depenses` (jusqu'en 2024), `ml-recettes-fiscales`
  (jusqu'en 2025), `ml-tofe-recettes` (jusqu'en 2023), `ml-pib-nominal` (jusqu'en 2025), `ml-ipc` et
  `ml-ipc-base2023` (IHPC BCEAO). NB : le Report 8 de la note (« aucun indice des prix ») est **périmé** :
  l'IHPC est en cache, et `_salaire_minimum.qmd` le lit déjà (`_plan.lire_indice_prix`).
- **Domiciles** (§ 5) :
  - la **TVA à 0 % sur les 100 premiers kWh** reste dans `fiscalite/_impots_indirects.qmd`. Le chapitre
    électricité en donne une ligne et un renvoi ;
  - la **TIPP** (création 2001, taux par arrêté, recettes) a son domicile dans `compensation/_carburants.qmd` :
    c'est là que sa modulation a un sens. `fiscalite/_droits_accises.qmd` garde sa phrase actuelle (« taux …
    non repris ici ») et y ajoute un renvoi. Option inverse en § 2.6 ;
  - l'**exonération des achats d'hydrocarbures d'EDM** est racontée dans l'électricité ; les carburants y
    renvoient.
- **Aucune section** sur le modèle (aucune variable de subvention dans openfisca-mali) ni sur le
  dépouillement. Pas de section « Dans les comptes » : la note ne donne aucune donnée de comptabilité
  nationale.

---

## 1. Chapitre « L'électricité » (`_electricite.qmd`, dispositif `electricite`)

### 1.1 Frontière
- **Cœur** = le tarif réglementé fixé **en dessous du coût**, avec la **compensation de l'État** à
  l'opérateur. Plus précisément : des prix plafonds fondés sur les coûts budgétisés (ord. 00-019, art. 42) ;
  la CREE approuve les grilles (ord. 00-021, art. 4) ; la compensation est prévue à l'art. 54 du contrat de
  concession et versée chaque année comme subvention d'exploitation (État Q). Sans ces pièces, il n'y a pas
  de dispositif.
- **Secondaires**, qui l'aménagent pour un public ou par un autre canal :
  1. **le tarif social** (compteurs 2 fils 5 A, sans condition de revenu ; quatre tranches) et la
     subvention croisée entre catégories : c'est un aménagement **pour un public** ;
  2. **l'exonération des achats d'hydrocarbures d'EDM-SA** (dépense fiscale, 2009 → ; série 2016-2020) :
     un canal fiscal, pas budgétaire ;
  3. **la TVA sur les premiers kWh** : une ligne et un renvoi vers la fiscalité.
- Justification : le tarif social ne porte que 39,58 % de la subvention en 2024 [§ 1.3]. Toutes les
  catégories, y compris la moyenne tension, sont subventionnées (« tous les clients ont bénéficié de la
  subvention »). Le cœur est donc le tarif général sous les coûts, pas le tarif social.

### 1.2 Classement des textes

| Texte (note) | Classement | Justification |
|---|---|---|
| Tableaux de « tarification nationale BT », `mali-1998-12`, `mali-1999-28` | antécédent, **non lu** (A) | Ligne au registre signalée ; ne porte rien |
| Ord. 00-019 (art. 7, 42, 50), ord. 00-021 (art. 4), décret 00-580 approuvant le contrat du 21-11-2000 ; contrat, art. 54 | **rupture fondatrice** (V) | Nouveau cadre : État maître d'ouvrage, prix plafonds, régulateur, compensation de l'opérateur. Réserve : l'art. 54 n'est connu que **par sa citation** dans les directives 09-001 et 14-001 (J.O.), le contrat lui-même n'est pas lu |
| Accord de compensation de 2001 (considérant de la directive 04-0003) | étape de 2000, **connue par un seul considérant** | Première compensation attestée ; texte de l'accord non lu |
| Arrêté interministériel 01-1474 (TVA 100 kWh) | secondaire TVA, non relu (A) | Domicile : fiscalité |
| Directive 04-0003 (effet 1-1-2004) | étape de 2000 (premier tarif social lu) | La création du tarif social n'est pas datable : les grilles de 1998-1999 ne sont pas lues |
| Directive 09-001 (1-7-2009) : hausse ; exonération des hydrocarbures d'EDM (art. 2) | ajustement (tarifs) + naissance du secondaire « exonération » | Question : quel texte porte juridiquement l'exonération (une directive CREE ne peut pas exonérer) ? |
| Directive 13-001 (1-2-2013) : grille 59-94-109-130 / 109-130, subvention 20 Md (2012, considérant), 2,3 Md « à titre provisoire » (art. 2) | étape (grille **encore en vigueur**, subvention inscrite dans un texte) | Lecture concurrente : simple ajustement tarifaire |
| Directive 14-001, art. 2 (1-7-2014) : tarif social plafonné à 100 kWh | **rupture propre au tarif social** (nouvel objectif : éviter « toute capture injustifiée de subventions croisées »), éteinte le 30-11-2014 | Seconde lecture : ajustement d'un seuil. Reste dans la section du tarif social ; la frise la porte |
| Directive 14-002 (1-12-2014) : rapporte l'art. 2 ; compensation du « manque à gagner » (art. 3) | étape de la rupture de 2014 (abandon) | |
| Directive 19-001 (1-8-2019) : BT « maintenus à leur niveau de 2014 », MT +3,16 % (IHPC), heures creuses supprimées ; intention d'éliminer les subventions d'exploitation (considérant) | ajustement (MT) | L'intention est un considérant, pas une règle |
| Directive 19-002 (1-9-2019) : éclairage public | ajustement | |
| `mali-2011-104` (republication de 2004 et 2009) | hors classement | Ce n'est pas un tarif nouveau |
| Avenant n°1, décret 2013-703 (formule d'indexation annuelle) | étape (mécanique de calcul) | Formule non relevée dans la note |
| LF 2023, art. 43 (loi 2022-051) : « État Q » annexé au budget | étape (transparence budgétaire) | |

**Tableau de la vue d'ensemble, « Loi fondatrice et principales étapes »** : 2000 (cadre et compensation)
→ 2004 (premier tarif social lu, accord de compensation de 2001) → 2013 (grille en vigueur, subvention
inscrite) → 2014 (plafond de 100 kWh, abandonné en décembre) → 2019 (BT gelée, MT indexée).

### 1.3 Plan des sections (r. 16)
1. **Ouverture** : objet (vendre l'électricité sous son coût, l'État compensant EDM-SA) ; texte fondateur
   (ord. 00-019 de 2000) ; encadré de datation (dernier texte lu : directive 19-002 ; J.O. interrogé
   jusqu'à fin 2022).
2. **Vue d'ensemble** : tableau « Loi fondatrice et principales étapes ». Points clés : 60 Md de
   subvention en 2024, soit 40,72 F par kWh facturé ; une grille BT inchangée depuis 2013 ; 58 % des
   clients au tarif social. Poids rapporté à la dépense de l'État et au PIB. Annonce du plan.
3. **Mise en place** : antécédent (grilles de 1998-1999, signalées non lues ; considérant de 2004 : en 2001
   l'indexation aurait dû faire monter les tarifs de 26,5 %, la hausse réelle a été de 5 %, le solde
   compensé par l'État). Réforme de 2000 : maître d'ouvrage, CREE, concession, art. 54.
4. **Comment se forme la subvention** (économie d'abord) : coût moyen contre prix moyen de vente ;
   résultat d'EDM avant et après subvention ; prix plafonds et indexation (avenant de 2013) ; compensation
   (art. 54) ; subvention par kWh (60 Md / 1 473,5 GWh). Formule en symboles : $s = S / Q_f$.
5. **Principales étapes** : 2004, 2009, 2013, 2019 en « Entre X et Y » ; barèmes avec ligne Source.
   Entre-temps : 2005-2008, tarifs gelés pendant que montent les hydrocarbures (considérant de 2009).
   Chronologie repliée par élément : grilles BT, grilles MT, subvention inscrite dans les textes.
6. **État du droit au 1er septembre 2019** (dernier texte relevé) : grille BT 59-94-109-130 / 109-130 hors
   TVA ; MT en 2024, 113 F en pointe et 77 F en heures pleines (État Q). **Population couverte** :
   915 282 clients fin 2024, dont 531 250 au tarif social, 380 765 au tarif normal et 3 267 en MT ;
   77,9 % de prépayés.
7. **Secondaire — Le tarif social et la répartition de la subvention** : public (compteur 2 fils 5 A, sans
   condition de revenu) ; essai de plafond à 100 kWh en 2014 et son abandon ; répartition de 2024 (T1) ;
   subvention croisée de 7,10 Md.
8. **Secondaire — L'exonération des achats d'hydrocarbures d'EDM** : 2009 ; série 2016-2020 (19,9 ; 24,1 ;
   28,7 ; 27,5 ; 42,2 Md, **colonnes à contrôler**, A) ; renvoi depuis les carburants.
9. **Secondaire — La TVA sur les 100 premiers kWh** : 2004, 0 % sur les tranches 1-2 ; ensuite 18 % sauf
   sur les 100 premiers kWh des compteurs 5 A. Renvoi vers `_impots_indirects.qmd`.
10. **Longue période — Série budgétaire (État Q)** : F1 et F2. Segment 2010-2014 (ligne 36) séparé du
    segment 2015-2024 (tableau p. 796).

**Premier plan** : sections 2, 4, 6 et 7 ; figures F1 à F3 ; tableau T1 ; tableau des étapes. **Replié** :
- « Grilles basse tension des directives CREE, 2004-2019 (F CFA/kWh hors TVA) » : le tableau § 1.2 de la
  note, en escalier ou en `bareme_reel`, pas en tableau brut ;
- « Considérants des directives CREE sur la compensation, 2004-2019 » ;
- « Indicateurs d'EDM-SA, 2010-2025 (État Q, p. 799) » : pertes, recouvrement, clients ;
- « Les textes du cadre de 2000 » : ord. 00-019, 00-020, 00-021, décrets 00-183/184/185, recueil de 2011.

### 1.4 Esquisse de `dispositifs/electricite.yml`
`id: electricite` · `titre: Tarifs réglementés de l'électricité et compensation de l'État à EDM-SA`

| id | periode / date_effet | portee (rupture_de) | statut | textes (titre, article, jo, fascicule) |
|---|---|---|---|---|
| `bt-1998` | avant 2000, tarification nationale BT | antécédent | a_reconstituer | tableaux EI, `mali-1998-12`, `mali-1999-28` (non lus) |
| `cadre-2000` | 2000-03-15 | rupture, `rupture: true` | verifie | ord. 00-019/P-RM, art. 7, 42, 50 ; ord. 00-021/P-RM, art. 4 (ratifiée par la loi 00-080) : J.O. spécial n°4 du 7-6-2011, `mali-2011-104`, PDF p. 4, 12, 13 ; décret 00-580/P-RM du 22-11-2000 et contrat du 21-11-2000, art. 54 (cité dans `mali-2009-23` p. 921 et `mali-2014-27` p. 1060). `date_effet` : date de l'ordonnance, faute de clause d'effet relevée (**à vérifier**) |
| `compensation-2001` | 2001 | etape (cadre-2000) | a_reconstituer | considérant de la directive 04-0003, `mali-2004-107` p. 48 |
| `tarifs-2004` | 2004-01-01 | etape (cadre-2000) | verifie | directive 04-0003/C-CREE du 18-5-2004, art. 4, tableau E1 : `mali-2004-107` p. 47-49 |
| `tarifs-2009` | 2009-07-01 | ajustement | verifie | directive 09-001/C-CREE, art. 2-3, tableau E1 : `mali-2009-23` p. 921-923 |
| `indexation-2013` | 2013-09-02 | etape (cadre-2000) | annonce | décret 2013-703/P-RM (avenant n°1), cité `mali-2014-27` p. 1060 ; formule non relevée |
| `tarifs-2013` | 2013-02-01 | etape (cadre-2000) | verifie | directive 13-001/C-CREE, art. 2-3, tableau E1 : `mali-2013-102` p. 2-5 |
| `plafond-social-2014` | 2014-07-01, `fin: 2014-11-30` | rupture du secondaire tarif social | verifie | directive 14-001/C-CREE, art. 2 : `mali-2014-27` p. 1060-1063 |
| `abandon-plafond-2014` | 2014-12-01 | etape (plafond-social-2014) | verifie | directive 14-002/C-CREE, art. 3, tableau E2 : `mali-2014-49` p. 1957-1958 |
| `tarifs-2019` | 2019-08-01 | ajustement | verifie | directive 19-001/C-CREE, art. 2 : `mali-2019-22` p. 842-844 |
| `eclairage-2019` | 2019-09-01 | ajustement | verifie | directive 19-002/C-CREE, tableau E2 : `mali-2019-37` p. 1454-1455 |
| `etat-q-2023` | 2023-01-01 | etape (cadre-2000) | verifie | loi 2022-051 du 13-12-2022 (LF 2023), art. 43 : `mali-2022-39` p. 1550 |

Étapes des secondaires : `exoneration-hydrocarbures-2009` (directive 09-001, art. 2 ; base juridique
**a_reconstituer**) ; `tva-100kwh` (arrêté 01-1474, `mali-2002-34` p. 1330-1331, **annonce** ; puis note des
tableaux de 2004 à 2019, V). Les avant/après de chaque ligne se tirent du tableau § 1.2 de la note.

### 1.5 Figures et tableaux
| # | Objet | Source | Nature → vue | État |
|---|---|---|---|---|
| F1 | Subvention annuelle à EDM et résultat d'EDM avant et après subvention, 2015-2024 (barres : subvention + déficit résiduel = déficit avant subvention) | État Q, PLF 2026 p. 796 | agrégat → % de la dépense de l'État (`ml-tofe-depenses`, jusqu'en 2024) et % du PIB ; **pas de monnaie constante** | faisable (série à verser en `data/`) ; réformes à marquer : 2019 (directive 19-001) |
| F1b | Segment 2010-2014 de la subvention | État Q p. 799, ligne 36 | idem | faisable, **segment distinct** (autre tableau, coquille 2017) |
| F2 | Coût moyen de production contre prix moyen de vente, 2015-2024 (F/kWh) | État Q p. 796 | montant unitaire → courant **et** constant (`ml-ipc`) | faisable ; note : le prix exclut primes fixes et pénalités MT ; le coût est par kWh produit, le prix par kWh vendu (pertes de 17,9 %) |
| F3 | Escalier du tarif BT (social et normal), versions 2004, 2009, 2013 (en vigueur) | directives CREE | barème → `bareme_reel`, constant : la grille nominale est gelée depuis 2013 | faisable |
| T1 | Répartition de 2024 : parts de consommation, de subvention et de clients (social / normal / MT) | État Q p. 797-798 | taux → rien | faisable ; tableau court, **non replié** |

T1, valeurs à reprendre telles quelles : consommation 27,75 / 34,32 / 37,93 % (répartition uniforme
16,65 / 20,59 / 22,76 Md) ; subvention 39,58 / 26,50 / 33,92 % (23,75 / 15,90 / 20,35 Md) ; clients 58,04 /
41,60 / 0,36 %. **Ne pas confondre** les parts de consommation et les parts de subvention.

**Incohérences à montrer au lecteur** (note sous figure ou encadré, sans trancher) :
- **Subvention de 2022** : 45 000 M (tableau p. 796, égale à « avant − après ») ; 25 000 (ligne 36,
  p. 799) ; « 30 milliards » (ministre, AMAP 2022, W). F1 trace la valeur du tableau p. 796 et annote les
  deux autres.
- **2012-2013** : la directive 13-001 donne 20 Md pour 2012 et 2,3 Md « provisoire » pour 2013 ; la ligne 36
  donne 30 000 et 59 248,6 M. Périmètres différents (provisoire / exécuté ?) : à signaler.
- **2017** : 340 000 en ligne 36, coquille probable de 34 000. Note de lecture, sans correction silencieuse.
- **Production 2024** : 1 845,7 GWh contre 2 837,9 en 2023 ; énergie facturée 1 473 contre 2 241,4 GWh.
  Rupture non expliquée : pas de série de production en figure tant qu'elle n'est pas éclaircie.
- La section 2.2 de l'annexe donne 39,15 Md pour la BT, le tableau 2 donne 39,65 Md ; l'annexe parle d'un
  tarif social « 59 à 109 F » alors que la grille va de 59 à 130.
- Grille 2004-2009 à 91 F sur la tranche 51-100, contre 94 F depuis 2013 : à ne pas lisser.

---

## 2. Chapitre « Les carburants » (`_carburants.qmd`, dispositif `carburants`)

### 2.1 Frontière
- **Cœur** = la **fiscalité modulable des produits pétroliers**, c'est-à-dire la TIPP (art. 593-1 à 593-6
  du CGI), dont les taux sont fixés par arrêté (art. 593-6), avec les valeurs en douane de référence. La
  compensation des carburants est une **perte de recettes**, non une dépense : aucune subvention
  budgétaire explicite n'est identifiée dans un texte [§ 2.2]. Ce constat est le message central du
  chapitre.
- **Secondaires** : (1) **l'opérateur public et la structure des prix**, de l'ONAP en 1992 à l'OMAP en
  2022, dont les ressources comprennent la « subvention du budget d'État » ; (2) **le gaz butane** (taux de
  TIPP nul en 2003, V ; subvention maintenue « jusqu'en mai 2022 », W, sans texte). L'exonération des
  hydrocarbures d'EDM se traite dans l'électricité, avec renvoi.

### 2.2 Classement des textes
| Texte | Classement | Remarque |
|---|---|---|
| Loi 92-009 du 27-8-1992 (ONAP) | antécédent | Connue par l'art. 6 de la loi 2022-053 qui l'abroge ; texte non lu |
| Arrêté 00-2780/MEF-SG du 9-10-2000 (« valeurs mercuriales ») et note de l'ONAP sur le « manque à gagner » | antécédent (V, lecture partielle) | Mise en place : fiscalité ajustée à des prix de référence |
| Structures indicatives de prix 2001-2006 (`mali-2002-01` … `mali-2006-10`) | étapes, **non lues** sauf extrait (A) | Registre signalé |
| **Loi 01-064 du 9-7-2001, art. 4 (art. 593-1 à 593-6 du CGI)** | **rupture fondatrice** (V) | Objet : « taxe frappant les produits pétroliers » ; le lissage n'est pas dit par la loi (objet non relevé au-delà) |
| Arrêté 03-0232/MEF-SG du 14-2-2003 (taux par axe ; butane et fuel lourd à 0) | étape (premier barème lu) | |
| Arrêtés 2003-2006, 2009 (Mauritanie), 2014 (Bobo-Dioulasso) | ajustements, **intitulés seuls** (A) | Lignes au registre signalées |
| Arrêté 2020-2177/MEF-SG du 10-6-2020 (11 sources ; abroge 2020-1733) | ajustement (V pour le texte ; **annexe des taux non lue**) | |
| Communiqués ONAP 2022 (762 → 811 et 760 → 809 F/l au 8-6-2022) ; conférence du 11-8-2022 | contexte, **hors J.O.** (W) | Aucun arrêté de prix lu : l'épisode de 2022, économiquement majeur, **ne porte pas de rupture** |
| Loi 2022-053 du 22-12-2022 (OMAP, art. 1-4 et 6) | étape du secondaire « opérateur public » (V) | Seconde lecture : rupture (nouveau financeur, la « subvention du budget d'État »). Impossible à trancher tant que les ressources de l'ONAP de 1992 ne sont pas lues |
| Textes UEMOA / CGI (TIPP hors prélèvements communautaires) | hors sujet pour la rupture ; à relire (A) | |

**Tableau de la vue d'ensemble, « Loi fondatrice et principales étapes »** : 2001 (création, taux par
arrêté) → 2003 (premier barème par axe) → 2020 (barème à 11 sources) → 2022 (modération des prix et
création de l'OMAP).

### 2.3 Plan des sections
1. **Ouverture** : la compensation des carburants passe par une moindre taxe, pas par une dépense ;
   fondement : art. 593-6 du CGI (2001) ; encadré de datation.
2. **Vue d'ensemble** : tableau des étapes ; points clés : recettes de TIPP quasi nulles en 2022 puis
   rétablies (5,9 / 35,8 → 155,5 / 172,4 Md), écart entre prix à la pompe et prix de revient en 2022 ; plan.
3. **Mise en place** : ONAP (1992), valeurs mercuriales et note sur le manque à gagner (2000), structures
   indicatives de prix (2001-2006, signalées).
4. **Comment se modère le prix** : formation du prix (prix fournisseur, frais d'approche, droits de porte,
   TIPP, TVA, marges) d'après les structures de 2001-2003. TIPP : base en volume à 15 °C ou en poids, taux en
   F/kg net selon l'axe d'approvisionnement, fixés par arrêté. Le « mécanisme de lissage » est cité
   (DPBEP, contexte).
5. **Principales étapes** : 2003 (barème, avec Source) ; entre-temps 2004-2020 (arrêtés au registre, sans
   récit) ; 2022, en prose sourcée hors J.O. (W).
6. **État du droit au 10 juin 2020** : art. 593 du CGI et arrêté 2020-2177 (liste des 11 sources) ; les
   taux ne sont pas reproduits, faute d'annexe lue. On le dit une fois, sans récit de recherche, avec
   l'ancre `RECHERCHE`.
7. **Secondaire — L'opérateur public et la structure des prix** : de l'ONAP à l'OMAP (loi 2022-053, art. 1-4).
8. **Secondaire — Le gaz butane** : taux nul en 2003 ; 2022 (W).
9. **Longue période — Recettes de TIPP (TOFE)** : F1 ; série 2018-2020 « taxes sur produits pétroliers »
   donnée à part (concept non vérifié).

**Premier plan** : sections 2, 4 et 6 ; F1 ; T2. **Replié** :
- « Taux de TIPP par axe d'approvisionnement au 14 février 2003 (F CFA/kg net) », tableaux 1 et 2 ;
- « Arrêtés de taux de TIPP publiés au J.O., 2003-2020 » (13 références, dont les non lues signalées) ;
- « Structures indicatives des prix des carburants, 2001-2006 ».

### 2.4 Esquisse de `dispositifs/carburants.yml`
`id: carburants` · `titre: Fiscalité modulable des produits pétroliers (TIPP) et modération des prix des carburants`

| id | date_effet | portee | statut | textes |
|---|---|---|---|---|
| `onap-1992` | 1992-08-27 | antécédent | a_reconstituer | loi 92-009 (citée par loi 2022-053, art. 6, `mali-2022-39` p. 1551) |
| `mercuriales-2000` | 2000-10-09 | antécédent | verifie (partiel) | arrêté 00-2780/MEF-SG ; note ONAP : `mali-2003-06` p. 2039-2040 |
| `structures-2001` | 2001-04-06 → 2003 | etape | a_reconstituer | arrêté 01-0659 (`mali-2002-01` p. 22) et suivants |
| `tipp-2001` | 2001 (**date d'effet à relever**) | rupture, `rupture: true` | verifie | loi 01-064 du 9-7-2001, art. 4 (art. 593-1 à 593-6 du CGI) : J.O. spécial n°4 de mars 2004, `mali-2004-104` p. 6 |
| `taux-2003` | 2003-02-14 | etape (tipp-2001) | verifie | arrêté 03-0232/MEF-SG, annexe tableaux 1-2 : `mali-2004-09` p. 328 |
| `taux-2003-2014` | divers | ajustement | annonce | `mali-2003-01`, `2004-10`, `2004-27`, `2004-31`, `2005-04`, `2005-11`, `2005-28`, `2005-35`, `2006-01`, `2006-06`, `2009-43`, `2014-42` |
| `taux-2020` | 2020-06-10 | ajustement | verifie (texte) / taux a_reconstituer | arrêté 2020-2177/MEF-SG, art. 5 : `mali-2020-19` p. 776-777 |
| `moderation-2022` | 2022-06-08 | etape (tipp-2001) | annonce | communiqué ONAP du 7-6-2022 (AMAP, W) ; aucun texte J.O. |
| `omap-2022` | 2022-12-22 | etape (ou rupture, § 2.2) | verifie | loi 2022-053, art. 1-4 et 6 : `mali-2022-39` p. 1551 |
| `butane` | 2003 ; fin de la subvention mai 2022 | etape du secondaire | verifie (2003) / annonce (2022) | arrêté 03-0232 ; AMAP 12-8-2022 |

### 2.5 Figures et tableaux
| # | Objet | Source | Nature → vue | État |
|---|---|---|---|---|
| F1 | Recettes de TIPP, prévision et réalisation, 2022-2025, avec les prévisions 2026-2027 | PLF 2026 PDF p. 301 et p. 37 ; PLF 2027 PDF p. 289 et p. 34 | agrégat → % des recettes fiscales (`ml-recettes-fiscales`) et % du PIB ; pas de monnaie constante | faisable ; marquer le 8 juin 2022 |
| T2 | Prix à la pompe et prix de revient en 2022 (super, gas-oil) : 762/760 → 811/809 ; revient 1 024/1 039 (juin) ; non subventionné 1 139/1 136 (août) | communiqué ONAP, AMAP (W) | montant unitaire ; constant sans objet (même année) | faisable, tableau court, source W dite |
| T3 | Pertes de recettes de 2022 | AMAP (W) | agrégat → % des recettes | faisable avec réserve : 3 périmètres |
| F2 | Taux de TIPP par axe dans le temps | arrêtés | escalier | **après travail de données** : lire les annexes de 2003-2020 (OCR de `mali-2020-19`) |

**Incohérences à montrer** :
- Pertes de 2022 : 87 Md « estimés » au 7 juin ; 100,956 Md au cordon douanier du 1-1 au 31-7 ; 215 Md
  projetés au 31-12. Ce sont des périmètres et des dates différents, pas des contradictions : les
  présenter côte à côte.
- Prix non subventionné : 1 024 / 1 039 F en juin, 1 139 / 1 136 F en août. Deux dates.
- Prévision 2023 de 17,7 Md contre une réalisation de 132,4 Md : ne pas commenter au-delà du constat.
- 2018-2020 (87,8 ; 52,6 ; 55,4) : rubrique « taxes sur produits pétroliers » du DPBEP, concept peut-être
  différent. Segment séparé, non raccordé.
- « 3 milliards mensuels » (presse, A) : ne pas publier.

### 2.6 Question instruite : domicile de la TIPP
Faits : `_droits_accises.qmd` mentionne la TIPP et renvoie ses taux ailleurs ; l'adjacent_topic du volume
pointe vers ce chapitre.
- (a) Domicile dans `_carburants` (création, taux, recettes ; une phrase et un renvoi dans les accises).
  *Pour* : c'est là que la modulation a un sens ; un seul récit. *Contre* : un impôt hors du livre fiscal.
- (b) Domicile dans `_droits_accises`, et les carburants ne gardent que la modulation et les recettes.
  *Pour* : cohérence du livre fiscal. *Contre* : récit coupé en deux, et le chapitre des accises n'a pas le
  matériau.

**Recommandation : (a).**

---

## 3. Chapitre « Les denrées de base et les intrants agricoles » (`_denrees_intrants.qmd`, dispositif `denrees-intrants`)

### 3.0 Deux politiques dans un même fichier
La note décrit deux politiques distinctes :
- **les denrées de base**, pour les consommateurs : prix plafonds et allègements fiscaux en contrepartie ;
- **les engrais**, pour les producteurs : un transfert budgétaire.

Les publics, les financeurs et les textes diffèrent. Selon la règle, il faudrait séparer.
- (a) Un chapitre, deux grandes parties (« Les denrées de base », « La subvention des engrais »), chacune
  avec sa mise en place, son état du droit et ses chiffres ; un seul YAML dont les étapes sont préfixées
  (`denrees-…`, `engrais-…`). *Pour* : respecte la décision de l'utilisateur ; matériau mince. *Contre* :
  la vue d'ensemble mêle deux tableaux d'étapes.
- (b) Deux chapitres et deux YAML (`denrees.yml`, `engrais.yml`). *Pour* : un chapitre par politique.
  *Contre* : chapitres très courts ; contraire à la décision des trois chapitres.

**Recommandation : (a)**, à revoir quand le texte de la subvention des engrais sera trouvé.

### 3.1 Frontière
- **Partie denrées**. Cœur : **l'administration des prix** (prix indicatifs plafonds, à tous les stades,
  d'une liste de produits fixée par arrêté du ministre du Commerce). Secondaire : **les allègements
  fiscaux temporaires à l'importation** (suspension de la TVA en 2002 ; réduction de 50 % de la base
  taxable en 2021-2022 ; exonération de 25 % des droits sur le sucre « en contrepartie » des plafonds).
  Variante défendable : faire des exonérations le cœur, puisqu'elles seules coûtent au budget, et des
  plafonds le secondaire. On retient les plafonds, seuls à avoir des textes récents lus ; la revue
  tranchera.
- **Partie engrais**. Cœur : la vente d'engrais à prix de cession subventionné (depuis 2008,
  « Initiative riz »). Secondaire : la prise en charge des crédits d'intrants cotonniers (W).

### 3.2 Classement des textes
| Texte | Classement | Remarque |
|---|---|---|
| Décret 02-483 du 7-10-2002 : suspension de la TVA sur le riz (contingent de 40 000 t) et le sel jusqu'au 31-12-2002 | **rupture** du secondaire « allègements » (premier lu ; V), `fin: 2002-12-31` | Seconde lecture : simple épisode ; aucune antériorité cherchée |
| **Arrêté 2021-4712/MIC-SG du 15-11-2021** (riz, huile, sucre, pain) | **rupture fondatrice** de la partie denrées (V) | Réserve : la base légale (texte sur la concurrence et les prix) n'est pas dans la note → question ; l'antériorité n'est pas cherchée |
| Arrêté 2022-0865/MIC-SG du 6-4-2022 (farine, aliment bétail, ciment ; hausses) | étape (extension du champ) + ajustement (montants) | Le ciment sort de la compensation alimentaire : le dire, ne pas l'écarter |
| Réduction de 50 % de la base taxable (300 000 t de riz, 60 000 t de sucre, 30 000 t d'huile) ; TVA sur les graines de coton suspendue | ligne au registre, **sans texte** (W) | Pas de rupture |
| Plafonds du ramadan 2023 | **intitulé inconnu**, presse (A) | Backlog, non publié |
| Exonération de 25 % des droits sur le sucre (PLF 2026, p. 794) | étape signalée, sans référence juridique (V pour l'énoncé) | |
| Subvention des engrais, 2008 | étape, **a_reconstituer** : aucun texte | Connue par une étude (Koné et al. 2019) ; ne porte pas de rupture |
| Prix de cession des engrais, 2022-2026 | ajustements (W / A) | Seul celui de 2023-2024 est W |

**Vue d'ensemble, deux tableaux courts « Principaux textes et étapes »** :
- denrées : 2002, 2021, 2022, auxquels s'ajoute 2021-2022 (sans texte) ;
- engrais : 2008 (sans texte), 2023-2024 (prix de cession).

### 3.3 Plan des sections
1. **Ouverture** : deux instruments sans subvention budgétaire directe (des plafonds et des taxes
   abandonnées) et un transfert budgétaire (les engrais) ; encadré de datation.
2. **Vue d'ensemble** : les deux tableaux ; poids de chaque politique : engrais 36,7 Md et 1,57 % du budget
   en 2017 (étude) ; pertes sur les denrées de 11,882 Md du 1-1 au 31-7-2022 (W). Plan.
3. **Les denrées de base** :
   - 3a. mise en place : 2002 ;
   - 3b. comment jouent les plafonds : prix indicatifs « à tous les stades », sans transfert, avec une
     contrepartie fiscale et commerciale ;
   - 3c. 2021 → 2022, avec T4 et des paragraphes « Entre novembre 2021 et avril 2022 » ;
   - 3d. **état du droit au 29 avril 2022** (dernier texte lu ; les relèvements de 2023 sont signalés comme
     non vérifiés, en `TODO`) ;
   - 3e. secondaire : les allègements fiscaux à l'importation.
4. **La subvention des engrais** :
   - 4a. origine (crise de 2007-2008, Initiative riz) ;
   - 4b. mécanique (prix de cession négocié, 15 000 / 14 000 F le sac en 2023-2024, W) ;
   - 4c. série 2008-2017 (F3) ;
   - 4d. état : PLF 2026-2027, « soutien … à travers la subvention des intrants », sans montant ;
   - 4e. secondaire : crédits d'intrants cotonniers.
5. **Longue période** : une sous-section par famille ; ici, seule la famille *études* (Koné et al.).

**Premier plan** : T4, F3, les deux tableaux d'étapes. **Replié** :
- « Prix plafonds par produit et par stade, arrêtés de 2021 et 2022 », détail complet (gros et détail, local
  et importé), si T4 est réduit aux produits communs ;
- « Prix de cession de l'engrais annoncés, 2022-2026 » : W/A, hors texte principal ; à ne publier qu'après
  confirmation.

### 3.4 Esquisse de `dispositifs/denrees-intrants.yml`
`id: denrees-intrants` · `titre: Administration des prix des denrées de base, allègements fiscaux à l'importation et subvention des engrais`

| id | date_effet | portee | statut | textes |
|---|---|---|---|---|
| `denrees-tva-2002` | 2002-10-07, `fin: 2002-12-31` | rupture (secondaire) | verifie | décret 02-483 : `mali-2002-28` p. 1094 |
| `denrees-plafonds-2021` | 2021-11-15 (date d'effet à relever, sinon publication 2021-11-19) | rupture, `rupture: true` | verifie | arrêté 2021-4712/MIC-SG : `mali-2021-35` p. 1411 |
| `denrees-plafonds-2022` | 2022-04-06 (ou publication 2022-04-29) | etape (denrees-plafonds-2021) | verifie | arrêté 2022-0865/MIC-SG, art. 1-2 : `mali-2022-11` p. 447 |
| `denrees-base-taxable-2021` | 2021-2022 | etape (secondaire) | annonce | AMAP 12-8-2022 (W) ; texte non trouvé |
| `denrees-plafonds-2023` | 2023 (ramadan) | ajustement | a_reconstituer | presse (A) |
| `denrees-sucre-25` | date inconnue | etape (secondaire) | annonce | PLF 2026, PDF p. 794 |
| `engrais-2008` | campagne 2008-2009 | etape (cœur engrais) | a_reconstituer | aucun texte ; Koné et al. 2019, p. 9-10 (référence, pas texte) |
| `engrais-prix-2023` | campagne 2023-2024 | ajustement | annonce | Conseil supérieur de l'agriculture, 5-6-2023 (Info-Matin, W) |

### 3.5 Figures et tableaux
| # | Objet | Source | Nature → vue | État |
|---|---|---|---|---|
| F3 | Subvention des engrais, 2008-2017 : montant (Md) et quantités (t) | Koné et al. 2019, tableau 2 p. 10 (données du ministère de l'Agriculture) | agrégat → % de la dépense de l'État (`ml-tofe-depenses`) et % du PIB ; quantités en panneau séparé | faisable ; étiqueter la famille *études* |
| T4 | Prix plafonds de 2021 et de 2022, une colonne par arrêté (riz, sucre, huile, pain ; nouveaux produits en 2022) | arrêtés 2021-4712 et 2022-0865 | montants unitaires ; 5 mois d'écart, constant sans objet | faisable ; unités différentes (miche de 300 g puis de 250 g ; sucre importé seul en 2021) : à dire, ne pas harmoniser |
| — | Coût de la subvention des engrais après 2017 | — | — | **à documenter d'abord** |

**Incohérences à montrer** :
- Pour 2022, trois montants des intrants : « plus de 57 Md » (ministre, W) ; 54,9 Md (Malijet, A) ; 17 Md (Ecofin, A). Les périmètres
  diffèrent. Publier seulement le chiffre W, avec son périmètre, et signaler les autres en note : ou ne rien
  publier (recommandé tant qu'aucune source primaire n'existe).
- L'étude donne une part du budget (1,1 % en 2008 → 1,57 % en 2017, moyenne 1,96 %) sur sa propre base.
  Si F3 calcule une part de la dépense du TOFE, le dénominateur diffère : afficher les deux avec leur base,
  sans les fondre.
- Les prix plafonds de 2021 et de 2022 ne portent pas sur les mêmes unités (pain) ni sur les mêmes
  catégories (sucre local et importé).

---

## 4. Paragraphe proposé pour le plan du volume (`index.qmd`, à la place du `TODO`)

> Le volume suit trois manières dont l'État malien abaisse un prix. L'**électricité** est le seul cas d'une
> subvention budgétaire inscrite chaque année et chiffrée : le tarif fixé par la Commission de régulation
> de l'électricité et de l'eau reste inférieur au coût de production, et l'État compense Énergie du Mali.
> Le chapitre suit les grilles tarifaires depuis 2004, le tarif social et la série de la subvention depuis
> 2010. Pour les **carburants**, la compensation passe par l'impôt : la taxe intérieure sur les produits
> pétroliers, créée en 2001 avec des taux fixés par arrêté, est réduite quand les cours montent ; son
> rendement en donne la mesure, comme en 2022. Le dernier chapitre réunit les **denrées de base**
> (prix plafonds fixés par arrêté, allègements de droits à l'importation) et les **intrants agricoles**,
> dont la subvention des engrais, instaurée en 2008. Les chiffres viennent des lois de finances, en premier
> lieu de l'état annexé sur les subventions à Énergie du Mali ; quand les sources divergent, le texte le
> signale plutôt que de trancher.

(À relire par le rédacteur : « depuis 2010 » renvoie à la ligne 36 de l'État Q ; « instaurée en 2008 »
vient de l'étude, faute de texte.)

---

## 5. Questions au documentaliste
1. Électricité : clause d'effet de l'ord. 00-019 ; texte qui porte l'exonération des hydrocarbures d'EDM
   (2009 →) ; lecture du contrat de concession, art. 54 ; formule de l'avenant 2013-703 ; grilles de
   1998-1999 ; directives CREE postérieures à 2019 (J.O. 2023-2026 non interrogés).
2. Électricité : arbitrage des montants 2012, 2013 et 2022 (LFR, comptes d'EDM) ; explication de la chute de
   production de 2024.
3. Carburants : date d'effet de la loi 01-064 ; annexe des taux de l'arrêté 2020-2177 (OCR) ; arrêtés de
   prix ou de taux de 2022 ; ressources de l'ONAP dans la loi 92-009 (pour trancher la lecture « rupture » de
   l'OMAP).
4. Denrées : base légale de l'administration des prix (ordonnance sur la concurrence ?) et textes antérieurs
   à 2021 ; textes de la réduction de 50 % de la base taxable et de l'exonération de 25 % sur le sucre ; arrêté de
   2023.
5. Engrais : texte instituant la subvention (Conseil des ministres de 2008, circulaires) ; montants
   2018-2025 en source primaire (lois de finances, exécution DGB).

## 6. Désaccords de classement possibles et risques
- Faire de **2014** (plafond de 100 kWh) une seconde rupture de l'électricité plutôt qu'une rupture du
  seul tarif social. Faire de **l'OMAP (2022)** une rupture des carburants. Faire des **exonérations** le
  cœur de la partie denrées.
- **Risque de repli** : dans les carburants, l'absence de texte pour 2022 relègue l'épisode principal en
  prose W. Le texte principal doit dire clairement que la modération de 2022 n'est connue que par des
  communiqués. Dans l'électricité, replier les considérants cacherait l'aveu de compensation de 2001 et
  l'intention de 2019 de supprimer les subventions : les résumer au premier plan.
- **État du droit daté de 2019, 2020 et 2022** : le lecteur pourrait croire ces règles toujours en vigueur.
  L'encadré de datation doit dire jusqu'où le J.O. a été interrogé.
