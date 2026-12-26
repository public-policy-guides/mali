# Fiche de plan — volume « Le marché du travail »

Rôle : architecte. Date : 2026-12-27. Volume : `site/fr/marche-travail/` (`structure-fr.yml` :
`index.qmd`, `_salaire_minimum.qmd` ; politique `smig`). Modèle de forme : `_patente_synthetique.qmd`
et `docs/notes/plan-patente-synthetique.md`.

Matériau, seul : `dispositifs/smig.yml` (6 étapes), `data/smig.csv` (4 lignes),
`docs/notes/depouillement-smig-is.md` (partie A), `sources/citations-jo.yml` (entrées SMIG,
l. 461-498, 805, 1087-1103), `sources/inventaire-jo-fts.md` (§ « Salaire minimum (SMIG) —
16 fascicules », l. 1648-1667), `site/fr/marche-travail/references.json`, chapitres actuels,
`dispositifs/cotisations-sociales.yml`, `dispositifs/retraites.yml`, `dispositifs/impot-revenu.yml`,
`site/fr/fiscalite/_impot_revenu.qmd` (§ `sec-ir-smig`), backlog `docs/notes/backlog-2025-11-30.md`.
Aucun fait ajouté. Ce que le matériau ne donne pas figure aux **LACUNES** (§ 9).

Notation : « D » renvoie au dépouillement (`depouillement-smig-is.md`), « R » à une étape du registre
`smig.yml` (R1 à R6 dans l'ordre du fichier), « CJ » à `citations-jo.yml` (numéro de ligne), « INV » à
l'inventaire FTS (numéro de ligne). Les **calculs** (rapports, variations) sont faits sur des valeurs
sourcées. Ils sont signalés comme tels et la prose les donne comme « valeurs calculées ».

Clés bibliographiques présentes dans `site/fr/marche-travail/references.json` et utilisables :
`mali2004dec253`, `mali2015dec0363` (déjà citées au chapitre) ; doublons `mali2004smig`,
`mali2015smig` (mêmes décrets, clés du volume fiscalité, voir Q5) ; `mali2016loi010`, `mali2006cgi`,
`maliDgiIts` (ITS). Présentes dans d'autres volumes seulement : `mali2003loi036`, `mali2003loi037`
(retraites, cotisations), `mali2009loi015` (cotisations). **Sans clé dans le dépôt** : décret
n°2022-0125/PT-RM, décret n°09-552/P-RM, décret n°94-383/P-RM.

---

## 1. Le volume : un chapitre, ce qu'il couvre

Le volume ne compte qu'**un chapitre** (`_salaire_minimum.qmd`) plus la présentation (`index.qmd`).
Le matériau ne porte aucun autre dispositif du marché du travail : pas de registre ni de note sur le
Code du travail, l'apprentissage, l'emploi ou la négociation collective. Le plan ne propose donc
**aucun nouveau chapitre** (aucun fait pour le remplir). Le signalement A1 de `ppg-check-layout`
(volume mono-chapitre) relève du manifeste (`volume_mono_chapitre`) et n'est pas traité ici
(voir Reports).

Type de chapitre (§ 5 de la convention longue) : un chapitre de **dispositif**, à une seule épine
(le montant du SMIG fixé par décret). Le fichier est court : pas de scission.

## 2. Classement des textes

| Texte | Lu ? | Classement | Motif (article) | Source |
|---|---|---|---|---|
| Décrets SMIG/SMAG antérieurs à 1994 | non identifiés | **antécédent**, ne porte rien | hors corpus (JO numérisés à partir de 1997) | R1 ; D impasse 4 |
| Décret n°94-383/P-RM du 2 décembre 1994 (SMIG et SMAG) | **non** : connu par son intitulé, cité en visa (J.O. n°10/2003 p. 2166) et par l'art. 4 du décret 04-253 qui l'abroge | **antécédent** ; ligne au registre, signalée ; **ne porte pas de rupture** | intitulé seul | R2 ; CJ 491 ; `data/smig.csv` l. 2 |
| Décret n°04-253/P-RM du 5 juillet 2004 | oui (J.O. n°20/2004 p. 792-793) | **rupture** (fondatrice du chapitre) : un SMIG unique « pour les secteurs agricole et non agricole » (art. 1er), d'où un **nouveau public** couvert par le même minimum (fin du SMAG distinct) ; montants horaire et mensuel ; intégration des « augmentations légales antérieures, y compris l'indemnité spéciale de solidarité » ; art. 2 hors ITS (rupture du dispositif secondaire, § 4.7) ; art. 3 effet à la signature ; art. 4 abrogation du 94-383 | `mali2004dec253` ; R3 ; CJ 463 |
| Décret n°2015-0363/P-RM du 19 mai 2015, palier du 1er janvier 2015 | oui (J.O. n°25/2015 p. 972-973) | **ajustement** (montant) ; *autre lecture* : étape de la rupture de 2004, car le décret refond le texte et abroge le 04-253 (art. 3) sans changer le public ni l'objet | `mali2015dec0363` ; R4 ; CJ 473 |
| Même décret, palier du 1er janvier 2016 | oui (p. 973) | **ajustement** (montant, second palier) | `mali2015dec0363` ; R5 |
| Décret n°2022-0125/PT-RM du 4 mars 2022 (application du Code du travail) | oui (J.O. n°07/2022 p. 252-253) | **hors épine** : ne fixe pas le SMIG ; il **corrobore** le montant de 2016 (catégorie I = 40 000 FCFA, art. D.86-10) et **indexe** l'allocation d'apprentissage sur le SMIG (art. D.7-8) → section secondaire § 4.7 | R5 ; CJ 483 (pas de clé) |
| Loi n°03-036 du 30 décembre 2003 (Code de prévoyance sociale), art. 156 | oui (J.O. n°01/2004 p. 3-4) | **hors épine** : emploie le SMIG comme plancher (« SMIG annuel multiplié par le coefficient 2 ») → § 4.7 | `mali2003loi036` (volume retraites) ; CJ 805 ; `retraites.yml` l. 39 |
| Décret n°09-552/P-RM du 12 octobre 2009 (AMO), art. 106 | oui (J.O. n°47/2009 p. 1858, 1867) | **hors épine** : plancher d'assiette AMO égal au SMIG → § 4.7 | CJ 342 ; `cotisations-sociales.yml` l. 84, 99 (pas de clé) |
| Loi pénitentiaire 2001 (mali-2001-09, OCR) | lu par OCR, **non versé** | **hors sujet** pour le classement ; atteste seulement la coexistence SMIG/SMAG en 2001 (citée dans R2) | D, « Autres mentions » ; INV 1653 |
| Seuils de revenu du logement en multiples du SMIG (mali-2000-22, OCR) | lu, **non versé** | hors épine ; pas de référence : ne pas utiliser | D ; INV 1652 |
| Communiqué du Conseil des ministres (mali-2015-22) | extrait, non versé | contexte possible de 2015 (« Projet de décret fixant le SMIG ») ; **non versé** : ne pas citer | D ; INV 1660 |
| Mentions INV 1657-1659, 1662-1666 (2009-47, 2010-50, 2011-24, 2016-32, 2016-50, 2017-24, 2017-27, 2022-03) | **extrait FTS seulement** | non classées (connues par une ligne d'index) → Q3 | INV |
| Décrets éventuels 2016-2026 | non identifiés | veille, sans rupture | R6 ; D impasse 5 |

**Décompte : une seule rupture (2004)**. Le chapitre est donc en deçà des trois ruptures. Par la
règle 15, on ne promeut aucun ajustement en rupture et on remplace le tableau des ruptures par un
tableau « **loi fondatrice et principales étapes** » (§ 4.2).

**Désaccord avec le registre (à soumettre à la revue)** : `smig.yml` porte `rupture: true` sur les
étapes 2015 et 2016 (R4, R5). Selon la règle 15, ce sont des ajustements de paramètre. Le plan les
traite comme ajustements. Il ne corrige pas le registre (hors périmètre, Q4).

## 3. Frontière : le salaire minimum, et ce qui s'y adosse

- **Le dispositif lui-même** (sans quoi il n'existe pas) : le SMIG fixé par décret, son champ
  (secteurs agricole et non agricole depuis 2004), ses deux expressions (taux horaire, taux mensuel)
  et la suite de ses montants.
- **Dispositifs secondaires** : les règles d'autres codes qui **prennent le SMIG pour référence**.
  Elles l'aménagent pour une opération ou un public (impôt, cotisation, pension, apprentissage). Le
  matériau en fournit quatre, lus à l'article. C'est au-delà des deux ou trois par section que
  recommande la consigne : on les groupe en **une section** à quatre sous-sections courtes, chacune
  avec un renvoi à son volume de domicile. Le fait (la règle et son texte) est dit ici une fois, et le
  détail du dispositif reste dans son chapitre (règle 17).
- **Domicile** : l'exonération d'ITS est développée dans `fiscalite/_impot_revenu.qmd`
  (`@sec-ir-smig`, ancres `#r-ir-smig-2004`, `#r-ir-smig-2015`). Le plancher AMO relève de
  `cotisations-sociales/_cotisations_sociales_salaries_du_secteur_prive.qmd`, le plancher de pension de
  `retraites/_retraites_salaries_du_secteur_prive.qmd`. L'apprentissage et la grille catégorielle
  n'ont aucun domicile ailleurs : ils restent ici.
- *Autre lecture* : l'art. 2 du décret 04-253 (hors ITS) appartient au SMIG lui-même, puisqu'il figure
  dans le décret de fixation. On le garde en secondaire, parce qu'il aménage un autre impôt et que le
  volume fiscalité le traite déjà comme sa propre rupture.

## 4. Plan du chapitre `_salaire_minimum.qmd` (ordre r. 16)

### 4.1 Ouverture (sans titre de section)

Établit : l'objet et le texte fondateur.
- Le SMIG est le plancher légal de rémunération, fixé par décret, exprimé en taux horaire et en taux
  mensuel (`mali2004dec253`, art. 1er ; R3).
- Le texte fondateur du régime actuel est le décret n°04-253/P-RM du 5 juillet 2004, qui unifie SMIG
  et SMAG ([5 juillet 2004](#r-smig-2004)).
- **Encadré de datation** : chaque date est celle d'effet que le texte fixe. Le décret de 2004 prend
  effet « à compter de sa date de signature » (art. 3 ; le chapitre fiscalité cite cet article,
  `_impot_revenu.qmd` l. 91). Le décret du 19 mai 2015 est rétroactif : ses montants valent « à
  compter du 1er janvier 2015 » puis « du 1er janvier 2016 » (art. 1er ; R4, R5 ;
  `_impot_revenu.qmd` l. 93).

### 4.2 Vue d'ensemble (`en_bref`)

Établit : ce qu'est le dispositif en trois points et ce qui a changé.
- Le tableau **« Le salaire minimum : le décret fondateur et les étapes »** a quatre colonnes (date ;
  texte et article ; ce qu'il change ; avant → après) et trois lignes : 2004 (unification et
  28 460 FCFA), 2015 (35 000), 2016 (40 000). Les dates sont liées à `#r-smig-2004`, `#r-smig-2015`
  et `#r-smig-2016`. Le décret de 1994 apparaît en note sous le tableau, comme antécédent connu par
  son seul intitulé.
- Les points de la vue d'ensemble :
  1. Un seul minimum pour tous les secteurs depuis 2004 (R3).
  2. Deux revalorisations seulement, fixées par un même décret, en onze ans puis dix ans de stabilité
     apparente. Le montant de 2016 est corroboré en 2022 (R5) ; au-delà de 2019, la continuité n'est
     pas établie (R6).
  3. Le SMIG sert de **référence** dans l'impôt, l'assurance maladie, les pensions et l'apprentissage
     (§ 4.7).
- Le poids : **aucune série** (masse salariale au SMIG, effectifs). Ne rien dire, et poser un TODO
  (rédacteur) avec renvoi aux LACUNES L6-L7.
- Le plan du chapitre en une phrase.

### 4.3 Mise en place : avant 2004 (`mise_en_place`)

Établit : l'antécédent.
- Avant décembre 1994, un SMIG pour les secteurs non agricoles et un SMAG distinct, fixés par décret
  en application du Code du travail. Ni les montants ni les textes ne sont identifiés (R1).
- Le décret n°94-383/P-RM du 2 décembre 1994 fixe les deux minima. On ne le connaît que par son
  intitulé, cité en visa (J.O. n°10/2003 p. 2166), et par l'abrogation de l'art. 4 du décret 04-253.
  Ses montants ne sont pas identifiés (R2 ; CJ 491). Le dire comme un constat, avec sa conséquence :
  le chapitre ne donne aucun montant avant 2004 (règle 4, ancre `<!-- RECHERCHE … -->`).
- La coexistence des deux minima est encore attestée en 2001 : la loi pénitentiaire fixe une
  rémunération des détenus « au moins égale au SMIG ou au SMAG » (R2, qui la cite).
- **Contexte** : aucune source de l'époque dans le dépôt. Pas de phrase de contexte (Q1).
- Ce qui est replié : rien (section courte).

### 4.4 Comment se fixe le salaire minimum (`calcul`)

Établit : la mécanique, sans barème à calculer.
- Un décret fixe deux taux : un **taux horaire** et un **taux mensuel** (R3-R5).
- Le décret de 2004 précise que le montant comprend « toutes les augmentations légales antérieures, y
  compris l'indemnité spéciale de solidarité » (R3). Le montant est donc un **tout** : il absorbe les
  compléments antérieurs.
- **Calcul (à donner comme tel)** : le rapport mensuel / horaire vaut 173,33 aux trois dates
  (28 460 / 164,19 ; 35 000 / 201,92 ; 40 000 / 230,77). C'est un nombre d'heures implicite. **Aucun
  texte lu ne fixe la durée du travail** : la prose dit « rapport calculé » et n'écrit pas « durée
  légale » (L5).
- Formule en symboles (r. 14) : $S_m = h \times S_h$, avec $h \approx 173{,}33$ heures (valeur
  calculée), puis les valeurs en égalités datées.
- Le SMIG s'applique aux secteurs agricole et non agricole (R3, R4 : « pour les secteurs agricole et
  non agricole », INV 1656, 1661).

### 4.5 Les deux revalorisations (`reformes`)

Il n'y a qu'une rupture. On n'écrit pas de « grandes réformes » : une section unique sur la
**période 2004-2016**, sous la forme « Entre X et Y » (r. 16).
- **Le 5 juillet 2004** ([lien](#r-smig-2004)) : avant, deux minima et des montants non identifiés ;
  après, un minimum unique de 164,19 FCFA de l'heure et 28 460 FCFA par mois (`mali2004dec253`, p. 793).
  Ce que la loi cherche : les seuls mots du texte (intitulé « fixant le salaire minimum
  interprofessionnel garanti » ; art. 1er « pour les secteurs agricole et non agricole »). Aucun
  exposé des motifs : « objet non relevé » au-delà de l'intitulé.
- **Entre 2004 et 2015** : aucun décret intermédiaire identifié. Le décret de 2015 abroge nommément le
  04-253, ce qui conforte la continuité (R3 ; D). Un indice indirect existe : le 1er échelon de la
  grille du personnel relevant du Code du travail (J.O. 2005-14) vaut 28 460, mais il n'est **pas
  versé** (D, Requêtes). Ne pas le citer comme fait, seulement comme TODO (documentaliste).
- **Le 1er janvier 2015** ([lien](#r-smig-2015)) : 201,92 FCFA de l'heure et 35 000 FCFA par mois.
  **Le 1er janvier 2016** ([lien](#r-smig-2016)) : 230,77 et 40 000 FCFA. Les deux paliers viennent du
  même décret du 19 mai 2015, à effet rétroactif (`mali2015dec0363`, p. 973).
- Variations **calculées** (en courant) : +23,0 % (2004 → 2015), +14,3 % (2015 → 2016), +40,5 %
  (2004 → 2016). La variation en monnaie constante se lit sur la figure F1, qui la calcule. On ne
  donne pas de chiffre constant dans la prose sans la cellule de la figure (r. 27e).
- **Contexte de 2015** : le communiqué du Conseil des ministres (mali-2015-22) n'est pas versé. Ne pas
  l'utiliser (Q2).
- Bloc replié : aucun. Trois dates, c'est un tableau court, qui ne se replie pas (r. 19).

### 4.6 L'état du droit au 1er décembre 2026 (`etat_du_droit`)

Établit : la règle en vigueur et sa fragilité.
- Le dernier montant fixé par décret est de 40 000 FCFA par mois, soit 230,77 FCFA de l'heure, depuis
  le 1er janvier 2016 (R5).
- Corroboration en 2022 : le salaire minimum de la catégorie I vaut 40 000 FCFA par mois (décret
  n°2022-0125, art. D.86-10 ; R5).
- Réserve : de nombreux numéros du J.O. manquent après 2019 (19 à 34 par an en 2020-2026, D,
  « Couverture »). La continuité au-delà n'est pas établie (R6). La prose le dit comme constat de
  droit, sans récit de recherche.
- **Population couverte** : aucune donnée dans le dépôt (salariés au SMIG, salariés du secteur formel).
  TODO, voir L6.
- Bloc engendré : `etat_du_droit_md(disp, "2026-12-01")`, déjà présent, maintenu au premier plan.

### 4.7 Le SMIG comme référence d'autres règles (`secondaire`)

Une phrase d'annonce (pas de section parente vide, C3), puis quatre sous-sections courtes, chacune
terminée par un renvoi vers le volume de domicile.
1. **Hors de l'impôt sur les traitements et salaires** : le décret de 2004 (art. 2) exclut le salaire
   minimum de l'ITS. Le décret de 2015 (art. 2) reconduit la règle pour les « salaires minima »
   (`mali2004dec253`, `mali2015dec0363` ; CJ 1087, 1096). Renvoi : `../fiscalite/_impot_revenu.qmd#sec-ir-smig`
   (backlog l. 157-158 : lien demandé). La portée de l'exonération pour un salaire supérieur au
   minimum reste une question de juriste (backlog Q8) : la prose ne tranche pas.
2. **Plancher d'assiette de l'assurance maladie obligatoire** : décret n°09-552, art. 106 (CJ 342 ;
   `cotisations-sociales.yml`). Pas de clé (L3). Renvoi vers le chapitre des cotisations des salariés
   du secteur privé.
3. **Plancher de la pension** : aucune pension n'est calculée sur un salaire moyen inférieur au « SMIG
   annuel multiplié par le coefficient 2 » (loi n°03-036, art. 156 ; `mali2003loi036`). Le libellé est
   « à interpréter » selon `retraites.yml` l. 39, et la prose cite le texte tel quel. Ce multiple, le
   droit l'emploie lui-même : son usage est permis (règle 11b). Renvoi vers les retraites du secteur
   privé.
4. **Apprentissage et grille catégorielle** : l'allocation d'apprentissage vaut 25 %, 50 % puis 100 %
   du SMIG selon l'année (décret n°2022-0125, art. D.7-8). Le salaire minimum de la catégorie I est
   fixé à 40 000 FCFA (art. D.86-10). Pas de clé (L3).

Ce qui est replié : rien. Les mentions d'INV non lues **ne paraissent pas** (Q3).

### 4.8 Le montant dans le temps (`rendement` → ici « longue période »)

Établit : le pouvoir d'achat du minimum.
- Figure F1 (§ 5), déjà présente : elle reste, avec les réformes 2004, 2015 et 2016 marquées
  (r. 27c).
- La prose dit ce que la figure établit, à partir des valeurs calculées par la cellule : l'érosion
  entre deux paliers, puis le saut de 2015-2016. Le rédacteur lit les valeurs sur la sortie de la
  cellule. Aucune valeur constante n'est donnée ici.
- Famille de chiffres : un montant individuel, donc monnaie constante (IHPC BCEAO, `ml-ipc` et
  `ml-ipc-base2023`, déjà câblés). Pas de part du PIB : ce n'est pas un agrégat.

### 4.9 Annexes et blocs maintenus

- « Le salaire minimum : les textes, date par date » (`registre_md`, ancres `all`) : **replié**,
  maintenu.
- « Base législative » (non numérotée) : maintenue.
- Pas de section « Dans les comptes » : aucun agrégat.

## 5. Figures et tableaux

| # | Objet | Série | Vue (nature) | État |
|---|---|---|---|---|
| F1 | SMIG mensuel, escalier, 2004-2026, en FCFA courants et constants | `data/smig.csv` (`montant_mensuel`) ; IPC `data/seriescache/ml-ipc.csv`, `ml-ipc-base2023.csv` | montant individuel → monnaie constante | **faisable, existe** ; ajouter les marques de réforme (2004, 2015, 2016) si la fonction le permet |
| T1 | Le décret fondateur et les étapes (3 lignes) | `smig.yml` R3-R5 | tableau court, ni série ni barème | faisable |
| T2 | (optionnel) Les règles qui renvoient au SMIG : 4 lignes (règle, texte, article, volume) | CJ 342, 805, 1087, 1096 ; R5 | tableau de renvois | faisable |

Le dépôt ne permet **aucune autre** figure : pas d'effectifs, pas de salaire moyen, pas de population.
On ne propose donc ni « SMIG / PIB par habitant », ni « part des salariés au SMIG ». Le taux horaire
ne mérite pas de figure distincte : il est proportionnel au mensuel (rapport constant, § 4.4).

## 6. `index.qmd` du volume

- Le résumé de `structure-fr.yml` et la présentation restent cohérents avec le chapitre unique.
- Le TODO existant (« Ce que pèse… ») reste ouvert : aucune série (L6).
- Le plan du volume (l. 13) est déjà exact. Ajouter une phrase sur le rôle de référence du SMIG
  (§ 4.7), avec ses sources.

## 7. Registre de destination (chapitre existant)

| Élément actuel | Destination |
|---|---|
| Paragraphe d'ouverture (l. 11) | fondu dans l'ouverture (§ 4.1) et la vue d'ensemble (§ 4.2) |
| « Le montant dans le temps » + cellule F1 | § 4.8, premier plan, inchangé (marques de réforme à ajouter) |
| « L'état du droit » (cellule `etat_du_droit_md`) | § 4.6, premier plan |
| Registre `registre_md` (même cellule) | § 4.9, replié, titre inchangé |
| « Base législative » | § 4.9, inchangé |

Rien n'est supprimé.

## 8. Questions au documentaliste et risques

- **Q1** Contexte de 2004 (unification SMIG/SMAG, indemnité spéciale de solidarité) : une source de
  l'époque ? Options : (a) moissonner les J.O. de 2004 et le communiqué du Conseil des ministres ;
  (b) n'écrire aucun contexte. Recommandation : (b) tant que (a) n'a rien donné.
- **Q2** Verser le communiqué mali-2015-22 (Conseil des ministres) au fichier des citations, pour le
  contexte de 2015 ? Recommandation : oui, avec la page.
- **Q3** Lire les huit mentions de l'INV (2009-47 à 2022-03) pour décider si elles portent d'autres
  renvois au SMIG (prime d'ancienneté, indemnités) à ajouter au § 4.7. Recommandation : oui, après la
  rédaction du chapitre, qui n'en dépend pas.
- **Q4** Mettre le registre `smig.yml` en accord avec la règle 15 (2015 et 2016 : `rupture` → ajustement).
  C'est la décision de la revue humaine.
- **Q5** Fusionner les doublons de clés `mali2004smig` / `mali2004dec253` et `mali2015smig` /
  `mali2015dec0363` dans `references.json` du volume. Recommandation : garder `dec253` et `dec0363`
  dans ce volume (celles que le chapitre cite) et ne pas toucher au volume fiscalité.
- **Risque** : le § 4.7 regroupe des règles dont le détail est ailleurs. Il ne doit pas répéter les
  taux AMO ni le calcul des pensions (r. 17). **Risque** : la phrase « montant inchangé depuis 2016 »
  passerait pour un fait vérifié. Elle doit toujours porter la réserve des numéros manquants (R6).

## 9. LACUNES

- **L1** Montants du SMIG et du SMAG fixés par le décret n°94-383 (1994), et décrets antérieurs :
  hors corpus (R1, R2 ; D impasse 4).
- **L2** Revalorisations éventuelles après 2016 : 19 à 34 numéros du J.O. absents par an en 2020-2026
  (R6 ; D impasse 5).
- **L3** Clés bibliographiques absentes : décret n°2022-0125/PT-RM, décret n°09-552/P-RM, décret
  n°94-383/P-RM (entrées CJ présentes, pas de référence CSL).
- **L4** Texte de la loi pénitentiaire de 2001 : l'intitulé exact et le numéro ne sont pas relevés
  (seul le fascicule mali-2001-09, lu par OCR, est connu).
- **L5** Durée légale du travail (Code du travail) : aucun texte lu, donc le rapport 173,33 h reste
  « calculé ».
- **L6** Effectifs : salariés au SMIG, salariés du secteur formel, population couverte. Aucune série
  au dépôt.
- **L7** Salaire moyen et masse salariale : aucune série, donc ni rapport SMIG / salaire moyen ni poids
  macroéconomique.
- **L8** Contexte de 2004 et de 2015 (exposé des motifs, communiqués, négociations) : non versé (Q1, Q2).
- **L9** Grille 2005-14 (1er échelon = 28 460) : repérée, non versée (D).
- **L10** Article du Code du travail qui fonde la fixation du SMIG par décret : non lu (R1 le dit
  « en application du Code du travail » sans article).
