# Fiche de plan — volume « Les retraites » (trois fichiers)

Rôle : architecte. Date : 2026-12-26. Chapitres visés : `site/fr/retraites/index.qmd`,
`_retraites_salaries_du_secteur_prive.qmd`, `_retraites_agents_publics.qmd` (squelettes actuels :
ouverture d'un paragraphe, état du droit et registre engendrés, base législative). Modèle de forme :
`site/fr/fiscalite/_patente_synthetique.qmd` et `docs/notes/plan-patente-synthetique.md`.

Matériau, seul : `dispositifs/retraites.yml` (11 étapes), `dispositifs/cotisations-sociales.yml`
(étapes CRM et CMSS, pour la cotisation seulement), `docs/notes/depouillement-retraites-accises.md`
§ A, `sources/citations-jo.yml` (l. 805-902), `site/fr/retraites/references.json`, `data/smig.csv`,
`data/seriescache/ml-ipc.csv`, `ml-pib-nominal.csv`, `ml-tofe-depenses.csv`, backlog
(`docs/notes/backlog-2025-11-30.md`, « Retraites et droits d'accises — reports »). **Aucun fait
ajouté** : ce que le matériau ne porte pas est une question (§ 7) ou une lacune (§ 8).

## 0. Conventions de renvoi et de datation

### Renvois

- `@clé` : clé présente dans `site/fr/retraites/references.json`. Il n'y en a que quatre pour le
  volume : `mali2003loi036`, `mali2003loi037`, `mali2018loi053`, `mali2018dec0707`.
- `[R1]` à `[R11]` : étapes de `dispositifs/retraites.yml`, dans l'ordre du fichier :

| Id | `periode` de l'étape (abrégée) | Statut |
|---|---|---|
| R1 | INPS avant 2003 (Code de prévoyance sociale de 1999 et régime antérieur) | a_reconstituer |
| R2 | INPS, loi n°03-036 (fin 2003), avec la loi n°03-037 | verifie, `rupture: true` |
| R3 | INPS, loi n°06-008 (anticipation, effet rétroactif au 1-1-2003) | verifie |
| R4 | Salariés du privé, âge de la retraite du Code du travail (2012 et 2019) | verifie |
| R5 | INPS, revalorisation au 1er octobre 2005 (décret 06-445) | verifie |
| R6 | INPS, revalorisations 2008, 2015, 2019-2021 (décrets 08-197, 2015-0793, 2019-0286) | verifie |
| R7 | Fonctionnaires et militaires, régime CRM (ordonnances 1971 et 1979) jusqu'en 2018, Statut 2002, lois 04-015 et 04-016 | a_reconstituer |
| R8 | Code des pensions CMSS (loi 2018-053, décret 2018-0707), depuis le 1-1-2019 | verifie, `rupture: true` |
| R9 | Fonctionnaires, limite d'âge relevée (loi 2019-024) | verifie, `rupture: true` |
| R10 | Retraite complémentaire par capitalisation (décret 2021-0768) | verifie |
| R11 | Pensions minimales, revalorisations CRM/CMSS, militaires par grade | a_reconstituer, `textes: []` |

- `[CS-CRM]`, `[CS-CMSS]` : étapes « pensions des fonctionnaires (CRM), jusqu'en 2018 » et
  « (CMSS), depuis 2019 » de `dispositifs/cotisations-sociales.yml`.
- `[CJ l. n]` : ligne de `sources/citations-jo.yml`. `[DA]` : tableau § A de la note de dépouillement.

Les textes sans clé bibliographique (06-008, 2011-079, 2019-025, 06-445, 08-197, 2015-0793,
2019-0286, 02-053, 04-015, 04-016, 2019-024, 2021-0768) ont leur J.O. et leur page au registre :
le rédacteur les cite par l'ancre de registre (`#r-…`, r. 18a) ; la création des clés relève de la
passe bibliographique (§ 8, L-B1).

### Dates d'effet : à signaler dans l'encadré de datation de chaque chapitre

Convention du dépôt (voir `plan-patente-synthetique.md` § 0) : la clause d'effet fait foi ; à
défaut, la publication au J.O. Deux dates du registre ne la suivent pas :

| Texte | Clause d'effet (registre) | `date_effet` du registre | Ce que donne la convention |
|---|---|---|---|
| Loi 03-036 (art. 143-157 du CPS) | **aucune** ; datée du 30 décembre en titre, signée « le 30 octobre 2003 » | 2003-01-01 | 2004-01-10 (J.O. n°01) pour les art. 143, 145-157 ; **2003-01-01 pour l'art. 144**, par la clause rétroactive de la loi 06-008 (art. 2) [R3] |
| Loi 03-037 (art. L.60) | art. 2 : 1er janvier 2003 | 2003-01-01 | conforme |
| Loi 06-008 | art. 2 : art. 144 au 1-1-2003 ; art. 158 au 1-1-2006 | 2003-01-01 | conforme |
| Loi 2011-079 | art. 3 : 1-1-2012 | 2012-01-01 | conforme |
| Loi 2019-025 | non relevée | (aucune propre) | 2019-07-12 (J.O. n°21) |
| Loi 2018-053 + décret 2018-0707 | décret art. 9 : 1-1-2019 | 2019-01-01 | conforme |
| Loi 2019-024 | **aucune** (grille annexée « pour compter du 1er janvier 2019 ») | 2019-07-05 (signature) | 2019-07-12 (J.O. n°21) — Q4 |
| Loi 02-053 (Statut) | non relevée | (aucune) | 2002-12-31 (J.O. n°36), sous réserve |
| Décret 2021-0768 | non lue [CS-CMSS, note] | (aucune) | 2021-11-19 (J.O. n°35), sous réserve |

Ces écarts ne se corrigent pas dans le plan (on ne touche pas au registre) : Q3 et Q4 au § 7.

## 1. Le volume : découpage et frontière

**Deux politiques, deux chapitres, découpage conservé.** Les deux régimes n'ont ni le même code
(Code de prévoyance sociale / Code des pensions), ni la même caisse (INPS / CRM puis CMSS), ni le
même financeur (cotisations des employeurs et des salariés / retenue de l'agent et abondement de
l'État [CS-CMSS]). Le découpage par `regime` du registre est donc gardé ; aucune scission à
proposer (fichiers courts).

**Domiciles.** Les taux de cotisation restent au volume `cotisations-sociales`
(`_cotisations_sociales_agents_publics.qmd`, `…_salaries_du_secteur_prive.qmd`) : chaque chapitre
retraites les dit en une phrase et renvoie. L'impôt sur les pensions (ITS) reste à
`fiscalite/_impot_revenu.qmd`. Le SMIG reste au volume `marche-travail` ; il n'entre ici que parce
que l'art. 156 du CPS l'emploie (plancher), sans multiple du SMIG calculé ailleurs (r. 11b).

**Nombre de ruptures : en deçà de trois dans chaque chapitre.** Le seul texte lu qui fonde chaque
régime est une loi (03-036 pour l'INPS, 2018-053 pour la CMSS) ; les textes antérieurs (CPS 99-041,
ordonnances 79-7 et 33/CMLN, loi 95-071) ne sont connus que par visas ou mentions et **ne portent
pas de rupture**. Chaque chapitre annonce donc le tableau « **loi fondatrice et principales
étapes** » (r. 15), pas un tableau des ruptures à quatre colonnes, et ne promeut aucune étape.

## 2. Index du volume (`index.qmd`, « Présentation »)

Peu à changer ; c'est une page d'orientation.

1. Garder le paragraphe d'objet ; ajouter **deux phrases** sur l'architecture : deux régimes
   légaux, deux caisses, deux codes ([R2], [R8]) ; une retraite complémentaire par capitalisation
   pour les seuls agents publics depuis 2021 [R10].
2. Encadré court « **Ce que le volume ne peut pas encore dire** » : ni la dépense de pensions, ni le
   nombre de pensionnés, ni le régime des fonctionnaires avant 2019 (§ 8). Constat + conséquence,
   sans récit de recherche (r. 4-6).
3. Le `TODO (rédacteur)` « Ce que pèse… » reste : aucune série de dépense de pensions au dépôt
   (L-D1). Ne pas le remplacer par un agrégat de substitution.
4. « Le plan du volume » : les deux puces actuelles sont exactes au registre ; corriger
   seulement la datation « loi du 30 décembre 2003 » s'il est décidé de suivre la convention (Q3),
   et le « CRM puis CMSS » si Q5 conclut que la CMSS date de 2010.

Sections : 0 (ouverture et carte), 1 (plan du volume). Aucune figure.

## 3. Chapitre « Les salariés du secteur privé » (préfixe `rsp`, ancre `#sec-retraites-salaries_du_secteur_prive`)

### 3.1 Classement des textes

| Texte | Classement | Motif (documentaire) | Lu ? |
|---|---|---|---|
| Loi 96-004 (création de l'INPS) | antécédent, ligne signalée | mentionnée seulement dans `cotisations-sociales.yml` | non |
| Loi 99-041, Code de prévoyance sociale [R1] | antécédent ; **ne porte pas de rupture** | connu par visas ; rédaction initiale des art. 143-158 inconnue | non |
| **Loi 03-036** [R2] `@mali2003loi036` | **loi de référence** (première rédaction lue des art. 143-157) | intitulé : « portant modification du Code de prévoyance sociale » ; objet au-delà de l'intitulé : non relevé | oui |
| Loi 03-037 [R2] `@mali2003loi037` | étape (dispositif secondaire « âge de la retraite du Code du travail ») | fixe dans le Code du travail l'âge de la retraite, art. L.60 | oui |
| Loi 06-008 [R3] | ajustement de l'art. 144 (zone d'abattement 53-55 ans, puis taux plein à 55 ans) ; art. 158 : ajustement (paiement mensuel) | | oui |
| Loi 2011-079 [R4] | étape du secondaire L.60 : âges différenciés par catégorie | | oui |
| Loi 2019-025 [R4] | étape du secondaire L.60 ; **deux lectures** : ajustement (mêmes âges pour le privé) ou étape à nouveau public (contractuels de l'État, EPA/EPIC, art. L.60 bis) | | oui |
| Décret 06-445 [R5] | ajustement (revalorisation par tranches) | | oui |
| Décrets 08-197, 2015-0793, 2019-0286 [R6] | ajustements (+5 % chacun ; 2019-0286 : trois hausses) | | oui |

Tableau « loi fondatrice et principales étapes » (vue d'ensemble) : 2003 (03-036, avec 03-037) ;
2006 (06-008) ; 2012 (2011-079) ; 2019 (2019-025 et revalorisations 2019-2021). Les revalorisations
de 2005, 2008 et 2015 vont au registre et à la figure F-P3, pas au tableau.

### 3.2 Frontière

- **Ce sans quoi la pension n'existe pas** (dit « pension de l'INPS » dans les titres) : conditions
  d'ouverture (art. 143), âge de liquidation et anticipation (art. 144-145), salaire de référence,
  taux et plancher (art. 156). [R2], [R3].
- **Dispositifs secondaires** (chacun aménage pour un public ou une situation) :
  1. *Les carrières courtes* — allocation uniforme (art. 147) : public des assurés à moins de 13 ans.
  2. *Les survivants* — réversion et orphelins (art. 157).
  3. *L'âge de la retraite du Code du travail* (L.60, 2003-2019) : il règle la fin du contrat de
     travail, non la liquidation ; d'où la section propre et la question d'articulation (Q2).
  4. *La revalorisation des pensions servies* (2005-2021) : aménage le montant servi dans le temps ;
     section propre, parce qu'aucun texte identifié n'en fait une règle automatique [R6].
- Hors chapitre : taux de cotisation (renvoi), rentes d'accidents du travail (citées par les
  décrets de revalorisation, une phrase), paiement mensuel (une phrase en réformes).

### 3.3 Sections (ordre du plan type, r. 16)

**0. Ouverture.** Objet : la pension de vieillesse des salariés relevant du Code du travail, servie
par l'INPS. Texte de référence : loi 03-036 `@mali2003loi036`. **Encadré de datation** : la loi
03-036 sans clause d'effet et sa double date (titre / signature) [R2] ; la rétroactivité de l'art.
144 au 1-1-2003 par 06-008 [R3] ; la règle de publication pour 2019-025 (§ 0).

**1. Vue d'ensemble** (`en_bref`).
- Établit : qui (assuré salarié, 53 ans et 13 années d'activité cotisée [R2]) ; quoi (26 % du
  salaire moyen des huit dernières années, majoré avec la durée [R2]) ; quand (58 ans, sans
  abattement dès 55 ans [R3]).
- Premier plan : tableau « loi fondatrice et principales étapes » (§ 3.1) ; trois points en gras.
- Poids : **non chiffrable** (L-D1, L-D2) ; une phrase, ancre `RECHERCHE`.
- Plan du chapitre en prose.

**2. La mise en place : le Code de prévoyance sociale et sa réécriture de 2003** (`mise_en_place`).
- Antécédent : INPS (loi 96-004, mention [CS INPS]) ; CPS 99-041 connu par visas [R1] ; constat :
  la rédaction de 1999 n'est pas lue, donc ce que 2003 change n'est pas mesurable (constat +
  conséquence, ancre `RECHERCHE`).
- Ce que pose 03-036 : réécriture des art. 143-157 [R2] ; le même jour, l'âge de 58 ans dans le Code
  du travail `@mali2003loi037`.
- Contexte : **aucune source d'époque au dépôt** ; « objet non relevé » au-delà de l'intitulé
  (L-C1).
- Replié : « Loi n°03-036 : les articles 143 à 157 du Code de prévoyance sociale, un par un ».

**3. Comment se calcule la pension de l'INPS** (`calcul`).
Étapes numérotées, notation unique :
1. Droit : âge ≥ 53 ans et durée d'activité cotisée $M \geq 156$ mois (13 ans) [R2, art. 143].
2. Salaire de référence $\bar S = \frac{1}{96}\sum$ rémunérations cotisées des huit dernières années
   [R2, art. 156].
3. Taux $\tau = 26\,\%$, majoré de 2 % par période de 12 mois au-delà du seuil [R2, art. 156]. Le
   texte imprimé dit « au-delà de 120 mois » quand le total dépasse 156 mois : **le rédacteur donne
   le libellé tel quel et ne choisit pas de lecture** (Q1). Pas de formule fermée de la majoration
   tant que Q1 n'est pas tranchée.
4. Âge : liquidation à 58 ans ; entre 53 et 55 ans, abattement de 5 % par année d'anticipation ;
   dès 55 ans, sans abattement [R3] ; inapte au travail : sans abattement dès 53 ans [R2, art. 145].
5. Plancher : libellé imprimé « SMIG annuel multiplié par le coefficient 2 » cité entre guillemets,
   sans calcul (Q1) ; le SMIG lui-même renvoie à `data/smig.csv` (28 460 F/mois en 2004 ;
   35 000 F en 2015 ; 40 000 F en 2016).
- Égalités datées autorisées : $P = \tau \cdot \bar S$ avec $\tau = 26\,\%$ à 13 ans d'assurance
  (effet selon Q3).

**4. De 2003 à aujourd'hui : ce qui a changé** (`reformes`), une seule section.
- 2006 : anticipation réécrite, paiement mensuel [R3] (avant → après : abattement de 53 à 58 ans
  → abattement de 53 à 55 ans seulement).
- « **Entre 2006 et 2026**, aucun texte identifié ne modifie les art. 143-157 » — formulé comme
  constat du registre, non comme preuve d'absence.
- Renvois en une phrase : âges du Code du travail 2012 et 2019 (→ section 7) ; revalorisations
  (→ section 8).
- Bloc `reformes` + registre replié « Pension de l'INPS : textes datés, 2003-2021 ».
- Chronologie repliée par élément : conditions d'ouverture ; âge et anticipation ; calcul et
  plancher ; survivants.

**5. L'état du droit au 1er décembre 2026** (`etat_du_droit`, non replié) : bloc engendré
(date du squelette actuel conservée). Population couverte : **inconnue** (L-D2), `TODO (données)`.

**6. Les carrières courtes et les survivants** (`secondaire`, deux sous-sections courtes).
- 6.1 Allocation uniforme : 53 ans, au moins 6 ans d'assurance, sans droit à pension ; montant égal
  au minimum de l'art. 156 [R2, art. 147] — montant non lu (L-P2).
- 6.2 Réversion : 50 % au(x) conjoint(s), 10 % par orphelin, total ≤ 50 % [R2, art. 157].

**7. L'âge de la retraite dans le Code du travail** (`secondaire`).
- 2003 : 58 ans, poursuite jusqu'à 60 ans d'accord parties, liquidation possible dès 55 ans
  `@mali2003loi037`.
- 2012 : 60 ans (cat. A) / 58 ans (B à E), poursuite jusqu'à 62 ans pour A, liquidation dès 57/55 ans
  [R4, 2011-079].
- 2019 : mêmes âges étendus aux contractuels de l'État ; 65/62/58 ans et anticipation 59/56/55 ans
  pour les établissements publics [R4, 2019-025].
- Premier plan : **figure F-P2**. Une phrase sur l'articulation avec l'âge de liquidation de 58 ans
  du CPS : « non réglée par un texte identifié » (Q2), ancre `RECHERCHE`.

**8. La revalorisation des pensions servies** (`secondaire`).
- 1er octobre 2005, par tranches d'arrérages trimestriels (13 % … 2,15 %) [R5] ; la note du
  registre sur le premier palier (44 397 F) se dit comme hypothèse non écrite par le décret, ou ne
  se dit pas.
- +5 % : 1-1-2008, 1-4-2015, 1-1-2019, 1-1-2020, 1-1-2021, chacun avec son champ (pensions
  acquises à une date) [R6].
- « Aucun texte identifié ne prévoit d'indexation automatique » [R6].
- Premier plan : **figure F-P3** ; escalier des taux de 2005 (F-P3a). Replié : « Revalorisations
  des pensions de l'INPS : décrets, 2005-2021 ».

**9. Ce que coûtent les pensions** (`rendement`) : section-constat de quelques lignes, aucune
série (L-D1). Pas de « Dans les comptes ».

**10. Base législative** (non numérotée) : bloc engendré conservé.

### 3.4 Figures et tableaux

| Id | Contenu | Série / source | Nature → vue | État |
|---|---|---|---|---|
| T-P1 | Loi fondatrice et principales étapes | registre | — | faisable |
| F-P1 | Taux de liquidation selon la durée d'assurance | [R2] art. 156 | taux → rien | **à documenter d'abord** (Q1) |
| F-P2 | Escalier des âges 2003-2026 : liquidation CPS (58 ans, anticipation 53/55) et L.60 (58 → 60 cat. A / 58 B-E) ; réformes 2003, 2006, 2012, 2019 marquées | [R2], [R3], [R4] | âge → rien | faisable **après saisie** des âges en `parametres` du registre (modéliste) |
| F-P3 | Pension d'un retraité en service au 30-9-2005, indice 100, en monnaie courante et constante, 2005-2024, pour trois tranches de 2005 (15 %, 6 %, 2,15 %) | [R5], [R6] + `ml-ipc.csv` (IHPC base 2014, jusqu'en 2024) | montant individuel → **monnaie constante** | faisable après saisie des taux et d'un module de calcul (la cellule ne calcule rien) ; note : champ des décrets, « valeurs calculées, non observées », absence de texte ≠ absence de revalorisation |
| F-P3a | Taux de revalorisation de 2005 par tranche d'arrérages | [R5] | taux → rien | faisable (escalier / `bareme_reel`, pas de tableau brut) |

## 4. Chapitre « Les agents publics » (préfixe `rap`, ancre `#sec-retraites-agents_publics`)

### 4.1 Classement des textes

| Texte | Classement | Motif | Lu ? |
|---|---|---|---|
| Ordonnance 33/CMLN (1971, militaires) [R7] | antécédent, ligne signalée ; ne porte pas de rupture | hors corpus, connue par abrogation (2018-053 art. 143) | non |
| Ordonnance 79-7/CMLN (1979, fonctionnaires) [R7] | idem | hors corpus ; visa du décret 2017-1001 [CS-CRM] | non |
| Loi 95-071 (retraite parlementaire) [R8] | idem | connue par abrogation | non |
| Loi 10-029 (CRM « devenue CMSS ») [CS-CRM] | ligne signalée | mentionnée dans la seule `nature` de [CS-CRM], sans référence J.O. (Q5) | non |
| Loi 02-053, Statut général, art. 111-112 [R7] | antécédent des âges (premier état lu) | | oui |
| Lois 04-015 et 04-016 [R7] | ajustements (paiement mensuel) | | 04-015 oui ; 04-016 : seulement [CJ l. 878], absente du registre |
| **Loi 2018-053** [R8] `@mali2018loi053` | **loi fondatrice** (Code des pensions) | intitulé ; abroge 79-7, 33/CMLN, 95-071 (art. 143) ; nouveau code, gestion CMSS (art. 1-2) ; art. 142 : paramètres liés à des études actuarielles | oui |
| Décret 2018-0707 [R8] `@mali2018dec0707` | étape (paramètres, effet 1-1-2019) | | oui |
| Loi 2019-024 [R9] | **deux lectures** : ajustement (limite d'âge +3 ans, mêmes catégories) — recommandé ; ou étape. Le registre la marque `rupture: true` : à revoir (Q6) | | oui |
| Retraite complémentaire : 2018-053 art. 135-137 ; décret 2021-0768 [R10] | naissance dans le texte fondateur (annoncée avec lui) ; le décret est une étape | | oui |

Tableau « loi fondatrice et principales étapes » : 2018-2019 (loi 2018-053 et décret 2018-0707) ;
2019 (limite d'âge, 2019-024) ; 2021 (retraite complémentaire, décret 2021-0768). En tête, une
ligne signalée « avant 2019 : ordonnances de 1971 et de 1979, non lues ».

### 4.2 Frontière

- **Ce sans quoi la pension n'existe pas** : la pension des **fonctionnaires** au Code de 2018
  (ancienneté, proportionnelle ; salaire de référence ; 2 % par annuité ; 40 annuités au plus ;
  durées du décret), et la **limite d'âge** du Statut, qui conditionne la pension d'ancienneté.
- **Dispositifs secondaires** : *les militaires* (public, règle propre art. 73-74) ; *les
  parlementaires* (public, art. 103-104) ; *les survivants* (réversion, orphelins) ; *la retraite
  complémentaire par capitalisation* (nouvelle opération, nouveau mode de financement [R10]).
  Pension d'invalidité : une phrase (seulement nommée au registre).
- Les droits acquis avant 2019 (art. 138-140) restent dans la mise en place : c'est le passage d'un
  régime à l'autre.

### 4.3 Sections

**0. Ouverture.** Objet : pensions des fonctionnaires, militaires et parlementaires. Texte fondateur
lu : `@mali2018loi053`. Encadré de datation : effet au 1-1-2019 par le décret [R8] ; 2019-024
sans clause (Q4) ; 02-053 et 2021-0768 à la publication, sous réserve.

**1. Vue d'ensemble** (`en_bref`).
- Établit : 2 % de la rémunération brute moyenne des cinq dernières années par annuité ; 27 ans de
  service pour la pension d'ancienneté (25 pour les militaires) ; 40 annuités au plus [R8] ; limite
  d'âge de 58 à 65 ans selon la catégorie [R9].
- Premier plan : tableau « loi fondatrice et principales étapes » ; trois points en gras.
- Valeurs calculées autorisées, signalées comme telles : 27 annuités × 2 % = 54 % ; 40 × 2 % = 80 %
  (arithmétique de [R8]).
- Poids : non chiffrable (L-D1) ; cotisation en une phrase avec renvoi : 4 % + abondement de 13 %
  (fonctionnaires, militaires), 12 % + 16 % (parlementaires) [CS-CMSS] — avant 2019, 4 % + 8 %
  attesté indirectement [CS-CRM].

**2. La mise en place : de la Caisse des retraites du Mali au Code des pensions** (`mise_en_place`).
- Antécédent : ordonnances 1971 et 1979 non lues [R7] → constat + conséquence (les annuités, taux
  et salaire de référence d'avant 2019 ne peuvent être comparés), ancre `RECHERCHE`. Ce qui est lu
  d'avant 2019 : paiement mensuel (2004) [R7] ; contribution 12 % (4 + 8) [CS-CRM] ; limites d'âge
  du Statut de 2002 [R7].
- Ce que pose 2018-053 : CMSS gestionnaire, abrogations (art. 1-2, 143) ; transition : droits acquis
  régis par les anciens textes (art. 138-140) ; paramètres par décret, art. 142 [R8].
- Naissances groupées, une ligne chacune avec renvoi : régimes militaires (→ 6), parlementaires
  (→ 7), retraite complémentaire (→ 9).
- Contexte : aucune source d'époque au dépôt (L-C1).
- Replié : « Loi n°2018-053 : articles cités (1-2, 13-22, 30-33, 73-74, 103-104, 135-143) ».

**3. Comment se calcule la pension d'un fonctionnaire** (`calcul`).
1. Ouverture : pension d'ancienneté (limite d'âge + 27 ans de service), proportionnelle (15 ans),
   d'invalidité [R8].
2. $\bar S_5$ = moyenne des rémunérations brutes des cinq dernières années soumises à retenue
   (art. 20).
3. $P = 2\,\% \times n \times \bar S_5$, $n$ en annuités liquidables (1 % par semestre), $n \leq 40$
   (art. 21 ; décret art. 4-6).
4. Pension proportionnelle ≥ 30 % de la dernière rémunération brute (art. 22).
5. Ni pension minimale générale ni règle de revalorisation dans le Code (constat [R8], L-P4).
- Premier plan : **figure F-A1**.

**4. De 2019 à aujourd'hui** (`reformes`, une section).
- 2019 : limite d'âge relevée de trois ans par catégorie (C 55 → 58, B1 58 → 61, B2 59 → 62,
  A 62 → 65 ; sur demande 52/55/56/58 → 55/58/59/62) [R7], [R9].
- 2021 : retraite complémentaire organisée (→ 9).
- Registre replié « Pensions des agents publics : textes datés, 2002-2021 » ; chronologie repliée
  par élément : âges ; calcul ; survivants ; financement (renvoi cotisations).

**5. L'état du droit au 1er décembre 2026** (`etat_du_droit`, non replié) ; population couverte
inconnue (L-D2).

**6. Les militaires** (`secondaire`) : 2 % des émoluments de base par annuité (art. 74) ; part
au-delà de dix fois le minimum vital comptée pour moitié (art. 73) ; 25 ans de service [R8].
Limites d'âge par grade : non lues (L-P5). « Minimum vital » : montant non au dépôt (L-P6).

**7. Les parlementaires** (`secondaire`) : 8 % par annuité, plafond 80 % de l'indemnité (art.
103-104) [R8] ; antécédent loi 95-071 abrogée, non lue.

**8. Les survivants** (`secondaire`, court) : réversion 50 %, orphelins 50 % (part ≤ 10 %) [R8,
art. 30-33].

**9. La retraite complémentaire par capitalisation** (`secondaire`).
- Instituée par 2018-053 (art. 135-137), organisée par 2021-0768 : 1 % obligatoire à la charge de
  l'assuré, part facultative ; rente viagère (obligatoire), capital possible (facultative) ; aucune
  condition de durée ; rendement fixé chaque année par le CA de la CMSS [R10].
- Constat : arrêté de calcul et de revalorisation de la rente non trouvé (L-P7) ; date d'effet non
  lue.

**10. Ce que coûtent les pensions** (`rendement`) : constat court (L-D1). **11. Base législative.**

### 4.4 Figures et tableaux

| Id | Contenu | Source | Nature → vue | État |
|---|---|---|---|---|
| T-A1 | Loi fondatrice et principales étapes | registre | — | faisable |
| T-A2 | Les trois régimes du Code de 2018 à une date : assiette, taux par annuité, durée, plafond | [R8] | taux → rien | faisable (tableau court, une date) |
| F-A1 | Taux de pension selon les années de service, 15-40 ans (2 %/annuité ; seuil 27 ans fonctionnaires, 25 militaires ; plancher 30 % proportionnel ; 80 % parlementaires dès 10 annuités) | [R8] | taux → rien | faisable (formule du registre ; valeurs calculées) |
| F-A2 | Escalier des limites d'âge et âges sur demande par catégorie, 2002 → 2019 | [R7], [R9] | âge → rien | faisable après saisie en `parametres` |

Comparaison CRM / CMSS du calcul : **impossible** (L-P3). Pas de figure de cotisation (domicile :
volume cotisations).

## 5. Premier plan / replié (les deux chapitres)

| Élément | Place |
|---|---|
| Tableaux « loi fondatrice et principales étapes » | premier plan, vue d'ensemble |
| Formules de calcul (INPS, CMSS) | premier plan, section calcul |
| Libellés imprimés incohérents de l'art. 156 | **premier plan** (calcul), cités tels quels |
| Articles réécrits (03-036 ; 2018-053) | replié, mise en place |
| Registres datés ; chronologies par élément | replié, réformes |
| États du droit | premier plan, non replié |
| Âges du Code du travail (F-P2), revalorisations (F-P3) | premier plan, sections secondaires |
| Textes non lus (99-041, 79-7, 33/CMLN, 95-071, 10-029) | registre, signalés ; une phrase de constat là où le lecteur les attend |

**Ce que le repli pourrait cacher à tort** : (1) que le régime CRM d'avant 2019 n'est pas décrit —
à dire dans la mise en place, pas seulement au registre ; (2) qu'aucune indexation automatique ni
pension minimale n'est identifiée — à dire dans l'état du droit ; (3) l'incohérence 120/156 mois —
dans le calcul, pas en note repliée ; (4) le décalage des âges L.60 / CPS art. 144.

## 6. Notions à expliquer (glossaire absent pour le volume)

`glossaire.yml` ne porte aucune entrée de retraite. Notions employées par le matériau et à définir
dans la prose à leur première occurrence (et à proposer à la passe terminologique) : liquidation,
liquidation anticipée et abattement, annuité liquidable, salaire de référence, pension d'ancienneté
/ proportionnelle, réversion, revalorisation, abondement, capitalisation et rente viagère, limite
d'âge. Ne pas introduire « répartition » : aucun texte du matériau ne qualifie ainsi les régimes.

## 7. Questions (au documentaliste et à la revue humaine)

- **Q1 — Art. 156 du CPS (03-036)** : « au-delà de 120 mois » / « dépasse 156 mois » ; « SMIG
  annuel × 2 » ; montant minimal (al. 3). Options : (a) citer tel quel, sans formule de majoration
  ni figure F-P1 (sûr, pauvre) ; (b) donner deux lectures étiquetées (riche, risque d'induire en
  erreur) ; (c) attendre une édition nationale consolidée du CPS. **Recommandation : (a) maintenant,
  (c) au backlog** ; F-P1 suspendue.
- **Q2 — Âges L.60 / CPS art. 144** : le CPS liquide à 58 ans, le Code du travail porte la retraite
  à 60 ans (cat. A) depuis 2012. Options : (a) constat « non réglé par un texte identifié » ; (b)
  recherche d'un texte INPS postérieur à 2006. Recommandation : (a), puis (b).
- **Q3 — Date d'effet de 03-036** : registre 2003-01-01 ; convention → 2004-01-10 (sauf art. 144).
  Options : (a) corriger le registre et la prose ; (b) garder 2003-01-01 en le justifiant par
  03-037 et 06-008. Recommandation : (a), décision humaine (touche le registre).
- **Q4 — Date d'effet de 2019-024** : 2019-07-05 (signature) vs 2019-07-12 (publication) vs
  2019-01-01 (grille annexée). Recommandation : publication, avec la mention de la grille.
- **Q5 — Naissance de la CMSS** : loi 10-029 (2010) mentionnée dans [CS-CRM] sans J.O. ; l'index et
  [R7]-[R8] présentent la CMSS « depuis 2019 ». À lire avant rédaction de la mise en place.
- **Q6 — 2019-024 `rupture: true`** : relèvement de paramètre dans les mêmes catégories → lecture
  « ajustement » recommandée ; lecture « rupture » défendable seulement si l'on tient le relèvement
  pour un nouvel objectif, que le texte ne dit pas (objet non relevé). Revue humaine.

## 8. LACUNES (faits manquants pour une rédaction complète)

Textes non trouvés ou non lus :
- **L-T1** CPS 99-041, rédaction initiale des art. 143-158, et régime INPS antérieur à 1999 [R1].
- **L-T2** Ordonnances 79-7/CMLN (1979) et 33/CMLN (1971) : conditions, annuités, taux, salaire de
  référence du régime CRM [R7].
- **L-T3** Loi 95-071 (retraite parlementaire) ; loi 96-004 (INPS) ; loi 10-029 (CMSS) — non lues.
- **L-T4** Textes INPS postérieurs à 2006 sur l'âge ; texte réglementaire des 4 % + 8 % CRM.
- **L-T5** Statut général des militaires (limites d'âge par grade) [R11].

Paramètres non datés ou non connus :
- **L-P1** Formule exacte de la majoration INPS (Q1).
- **L-P2** Montant minimal de l'art. 156 al. 3 et de l'allocation uniforme ; pension minimale INPS.
- **L-P3** Tout paramètre de calcul CRM avant 2019.
- **L-P4** Pension minimale et revalorisations CRM/CMSS : aucun texte [R11].
- **L-P5** Limites d'âge des militaires. **L-P6** Montant du « minimum vital » (art. 73).
- **L-P7** Arrêté de calcul/revalorisation de la rente complémentaire ; date d'effet de 2021-0768.
- **L-P8** Revalorisations INPS avant 2005 et entre les décrets identifiés : non trouvées (constat,
  pas absence).

Données :
- **L-D1** Aucune série de dépense de pensions (INPS, CRM/CMSS, budget de l'État) : la figure
  « Ce que pèse » et les sections « rendement » restent des constats. `ml-tofe-depenses.csv` peut
  servir de dénominateur, pas de numérateur.
- **L-D2** Effectifs de cotisants et de pensionnés, par régime : aucun.
- **L-D3** Pensions moyennes servies : aucune (F-P3 reste une valeur calculée sur un cas type).

Contexte et références :
- **L-C1** Aucune source d'époque (exposés des motifs, débats, rapports actuariels visés par l'art.
  142 de 2018-053) : « ce que la loi cherche » se limite aux intitulés et aux articles lus.
- **L-B1** Clés bibliographiques à créer pour 12 textes lus (§ 0) ; termes de glossaire (§ 6).
