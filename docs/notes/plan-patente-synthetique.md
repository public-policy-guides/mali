# Fiche de plan — volume « Fiscalité », chapitre « La contribution des patentes et l'impôt synthétique »

Rôle : architecte. Date : 2026-12-24. Chapitre visé : `site/fr/fiscalite/_patente_synthetique.qmd`
(nouveau). Matériau, seul : `docs/notes/depouillement-patente-synthetique.md` (deux passes ; « P2 » =
relu sur l'image), renvoyé ci-dessous par ses numéros de ligne (P0-P8, S0-S7). Forme :
`_taxe_fonciere.qmd` + `dispositifs/taxe-fonciere.yml`, `_impot_revenu.qmd`,
`docs/notes/fiscalite-impot-revenu-plan.md` (précédent pour l'affectation). Aucun fait ajouté : ce qui
n'est pas dans la note est une question ou une lacune.

## 0. Dates d'effet : convention appliquée (point de vigilance)

Convention du dépôt (en-têtes de `tva.yml`, `droits-accises.yml`, `droits-enregistrement.yml`,
`taxe-fonciere.yml` ; backlog, « Réconciliation loi/modèle et convention de date », 10/12/2026) :
**la clause d'effet du texte fait foi ; à défaut, la date de publication au J.O. (règle 3), la date de
signature restant dans le titre.** La date de promulgation (signature présidentielle) n'est retenue
que si le texte la désigne lui-même (« à compter de la date de promulgation »). C'est le cas de la loi
99-011, art. 2, d'où le 1999-04-01 de `tva.yml`, `droits-accises.yml` et `droits-enregistrement.yml`, et
de la loi du 21 juillet 2003 dans `droits-enregistrement.yml`. Ce n'est pas une règle générale.
La session précédente a donc daté *à la promulgation* une loi dont la clause renvoyait à la
promulgation. Sans clause, le dépôt retient la *publication*.

Conséquences pour ce chapitre :

| Texte | Clause d'effet (note) | Date d'effet retenue | Règle |
|---|---|---|---|
| Loi 96-058 (District de Bamako) | aucune lue | 1997-01-15 (J.O. n°1) | 3 |
| Loi 96-051 (communes) | aucune lue | 1997-01-31 (J.O. n°2) | 3 |
| Loi 99-011, patente (art. 242-276) | art. 2 : « à compter de la date de promulgation pour les autres impôts et taxes » | **1999-04-01** (signature) ; la note hésite (« ou publication ») : la clause tranche | clause |
| Loi 99-011, impôt synthétique (art. 173-185) | art. 2 : 1er janvier 1999 | **1999-01-01** | clause |
| Loi 00-044 | aucune lue | 2000-07-20 | 3 |
| Loi 05-048 | **aucune** (vérifiée sur l'image) | **2005-10-31** (J.O. n°30), pas le 18 août 2005 | 3 |
| Loi 06-067 (CGI 2006) | aucune dans l'extrait | 2007-02-20 (comme `tva.yml`), statut `annonce` | 3 |
| Loi 08-009 | aucune | 2008-03-28 | 3 |
| Loi 10-014 | aucune lue | 2010-07-09 | 3 |
| Loi 2011-036 | aucune | 2011-09-02 (comme `taxe-fonciere.yml`) | 3 |
| Décret 2019-0587 | **non lue** | 2019-08-30, sous réserve (Q4) | 3 |
| Ordonnance 2026-022 | **aucune** (art. 24 : « sera enregistrée et publiée ») | **2026-09-11**, pas le 4 sept. (comme `taxe-fonciere.yml`) | 3 |
| Arrêté 99-0893, L.F. 2014 et 2015 | texte non lu au J.O. | **aucune date** : étape sans `date_effet` | — |

Le phrasé de la note (« pas de clause d'effet, donc effet à la publication ») est **conforme** à la
convention. Le rédacteur le dit dans l'encadré de datation de l'ouverture.

**Question ouverte (Q1)** : la règle 2 (impôt annuel : 1er janvier de l'année d'imposition) a été
étendue le 10/12 à la taxe foncière, impôt annuel non assis sur le revenu, sur la foi d'un article
qui date la base (art. 185-H). La patente (« annuelle », art. 130) et l'impôt synthétique (payé
« avant le 31 mars », art. 178) sont des impôts annuels, mais aucun article lu ne date leur base.
Options pour les tarifs sans clause (08-009, 10-014) :
- (a) publication (règle 3) : conforme à la lettre ; fait courir le tarif de 2008 à partir du
  28 mars, en pleine campagne de vignettes ;
- (b) 1er janvier de l'année de publication : cohérent avec la taxe foncière, mais rétroactif sans
  texte ;
- (c) 1er janvier suivant : sans appui.

**Recommandation : (a)** tant que l'humain n'a pas étendu la règle 2, avec un libellé de période
neutre. La répartition du produit reste en règle 3 (précédent de `taxe-fonciere.yml`).

## 1. Un chapitre, deux dispositifs : frontière

**Deux fichiers : `dispositifs/patente.yml` et `dispositifs/impot-synthetique.yml`.** Pourquoi pas un seul :
- objets distincts du CGI : patente, art. 242-276 (1999), puis 130-149-C ; impôt synthétique, régime
  de l'impôt sur les bénéfices, art. 173-185 (1999), puis 70-74 ;
- bénéficiaires distincts : la patente va aux collectivités (P2-P8) ; le forfait synthétique se
  répartit entre neuf impôts, dont 50,90 % d'IBIC et 10,45 % de patente (S2, statut `a vérifier`) ;
- paramètres sans rapport : tarif par classe et zone + 10 % de la valeur locative, contre tarif par
  activité et tranche de chiffre d'affaires puis 3 % ;
- lignées indépendantes : seule la loi 99-011 les touche toutes deux ;
- la carte des dispositifs du volume (`index.qmd`, r. 34) en donne deux lignes, chacune avec son
  texte fondateur.

**Le chapitre et son épine (r. 33)** : un seul chapitre, comme le veut la consigne, au titre qui nomme
les deux impôts. Un seul fil de réformes, celui de la **patente**. L'**impôt synthétique** est son
grand dispositif secondaire : il aménage la patente pour un public, les exploitants individuels sous
plafond, qu'il exempte (art. 242-3° de 1999, art. 131 actuel) et dont il absorbe la patente dans un
forfait libératoire (art. 176).
- *Autre lecture défendable* : l'impôt synthétique est d'abord un régime de l'impôt sur les bénéfices
  (art. 173 : « deux régimes »). Le chapitre aurait alors deux épines, et le r. 33 voudrait une
  scission.
- Pour la scission : deux fils propres. Contre : deux chapitres maigres, puisque le cœur de la
  patente n'a aucune réforme lue après 1999 (§ 2), et une articulation patente / synthétique dite
  deux fois.
- **Recommandation** : un chapitre. L'impôt synthétique reçoit une section secondaire développée,
  avec son registre et ses tableaux. Scission à reconsidérer si les lois de finances 2014 et 2015
  sont retrouvées (le 3 % ferait alors une vraie rupture).

**Patente.**
- **Cœur** : redevables (art. 130 actuel), exemptions (art. 242 de 1999 ; 131), droit fixe par
  tableau, classe et zone (art. 276 de 1999 ; 144-A), droit proportionnel de 10 % de la valeur
  locative (tableau A de 1999 ; art. 134, 140 et 144 actuels). Sans ces éléments, pas de patente.
- **Secondaire 1, l'impôt synthétique** (ci-dessus).
- **Secondaire 2, la licence** (boissons alcooliques ou fermentées) : « indépendante de la patente »
  (art. 274 de 1999), elle aménage l'imposition pour une opération. Section courte.
- **Affectation du produit** : ne change pas l'impôt dû, change son bénéficiaire. Placée avec le
  rendement, sous « À qui va le produit », comme dans `_impot_revenu` (règle 20). La taxe de voirie,
  additionnel de 5 % au plus de la patente (P2, P6, P8), y est dite en une phrase : c'est un autre
  impôt, sans domicile dans ce volume.

**Domiciles (r. 31).**
- Patente, licence et impôt synthétique : ce chapitre, titre de niveau 1 en `.domicile-unique`.
- Réel simplifié (loi 05-048, art. 185-1 s.) : `_impot_societes.qmd` / `impot-societes.yml`, qui le
  porte déjà (étape « 2004-2005 »). Ici, un paragraphe avec renvoi.
- Franchise de TVA sous le seuil : `_impots_indirects.qmd` (l. 78-82), qui recevra un renvoi
  `@sec-patente-synthetique`.

**Hors sujet** : agréments au Code des investissements (exonérations de patente), qui attestent
seulement l'existence de l'impôt (P1) ; factures normalisées ; mercuriale de 2026 ; irrégularités du
Vérificateur général (ponctuelles, pas une série).

**Raccords avec les autres chapitres** (à faire en même temps que le chapitre, hors de ce plan) :
- `_impot_revenu.qmd`, l. 90 (clause d'effet de 99-011 qui cite « l'impôt synthétique ») : lien
  `@sec-patente-synthetique` ;
- `_impot_societes.qmd` (réel simplifié ; minimum de l'impôt sur les sociétés au moins égal au
  « montant maximum des cotisations à l'impôt synthétique », `impot-societes.yml` l. 38) : lien
  réciproque ;
- `_impots_indirects.qmd` (seuil de 50 M) : lien ;
- `index.qmd` et `structure-fr.yml` : ajouter le chapitre et ses deux `policies`.

## 2. Classement des textes

| Date d'effet | Texte, article (J.O., p.) | Portée | Justification |
|---|---|---|---|
| colonial | Patente et licences de l'AOF (comptes du Sénégal 1925-1936 ; arrêté C.-I. 1901) | **contexte** (P0) | aucun texte du Soudan lu ; sources d'autres pays : contexte seulement |
| avant 1996 | CGI de 1970, « contribution des patentes et licences », tableaux A à D | **antécédent** (P1), objet non relevé | connu par les agréments et les lois d'affectation ; tarif non lu |
| avant 1999 | Création de l'impôt synthétique | **antécédent** (S0), objet non relevé | art. 174 « nouveau » en 1999, donc régime préexistant ; texte non trouvé |
| 1997-01-15 / 1997-01-31 | Lois 96-058, art. 1 et 5 (n°1/1997 p. 2-3), et 96-051, art. 5 (n°2/1997 p. 45-46) | **rupture A, affectation** (nouveau bénéficiaire) | le produit va aux budgets locaux : District 60 %, communes du District 40 %, autres communes 100 % ; intitulés exacts non relevés (Q2) ; l'attributaire d'avant 1996 n'est pas établi |
| 1999-04-01 (patente) / 1999-01-01 (synthétique) | Loi 99-011, art. 173-185, 242, 262-264, 274-276, art. 2 (n°10/1999 p. 373-392) | **loi fondatrice du régime lu**, rupture B | tarif art. 276 (3 zones, tableau A classe exceptionnelle + classes 1 à 4, droit proportionnel de 10 %, tableau B, D abrogé) ; synthétique : plafond 30 M, effet libératoire, vignette, exemption réciproque. *Autre lecture* : étape d'un régime de 1970 réécrit (« nouveau »), ce que seul le tarif d'avant 1999 trancherait (Q3) |
| 1999 (arrêté du 18 mai, hors J.O.) | Arrêté 99-0893/MF-SG (CGI consolidé DGI, note sous art. 73) | **étape de B (synthétique)**, statut `annonce` | répartition du forfait en neuf fractions ; non trouvé au J.O. ; **ne porte rien en prose** sinon par sa source consolidée, signalée |
| 2000-07-20 | Loi 00-044, art. 5 (n°20/2000 p. 785-786) | **étape de A** | cercles 25 % et régions 15 % entrent ; communes 60 %. *Autre lecture* : rupture (nouveaux bénéficiaires) |
| 2005-10-31 | Loi 05-048, art. 1-3 (n°30/2005 p. 1171-1174) | **rupture C, propre au synthétique** (un dispositif naît à sa frontière : le réel simplifié) | art. 174 réécrit (plafond 30 M inchangé) ; réel simplifié de 30 à 100 M ou de 30 à 50 M ; retour au synthétique après trois exercices sous la limite (au lieu de deux ans) ; domicile du réel simplifié : `_impot_societes` |
| 2007-02-20 | Loi 06-067 (CGI 2006), extrait (n°05/2007) | **étape (recodification)**, statut `annonce` | art. 276 → 144-A, tarif synthétique → art. 74 (copie DGI) ; barèmes 2006-2007 non lus |
| 2008-03-28 | Loi 08-009, art. unique (n°13/2008 p. 485-490 s.) | **ajustement (synthétique)** | nouveau tarif : commerçants en 8 tranches de 2 à 30 M, artisans en 6 classes selon le nombre d'ouvriers, couture selon le nombre de machines |
| 2010-07-09 | Loi 10-014, art. 74 nouveau (n°28/2010 p. 1082-1091) | **ajustement (synthétique)** | artisans en 7 classes ; couture désormais par tranche de chiffre d'affaires ; commerçants inchangés depuis 2008 |
| 2011-09-02 | Loi 2011-036, art. 3, 11-13 (n°35/2011 p. 1365-1368) | **ajustement (affectation)** | mêmes clés 60/25/15 et 60/40 ; abroge 00-044 ; voirie : 5 % ou 2 000 F |
| non daté | Passage à neuf classes ; classe exceptionnelle à partir de 300 M (copie DGI) | **ligne signalée, sans portée** | texte et date non trouvés |
| 2014, 2015, non daté au J.O. | L.F. 2014 (ord. 2013-021, ratifiée par la loi 2014-020) et L.F. 2015 : plafond 50 M, taux de 3 % (copie DGI) | **ligne signalée, sans portée** | serait une rupture (le forfait par activité devient un taux sur le chiffre d'affaires), mais l'article n'est pas lu ; seuls existent le titre de la loi de ratification (mali-2014-32) et un indice de 2017 non lu |
| 2019-08-30 | Décret 2019-0587/P-RM, art. 49 (n°28/2019 p. 1071) | **ajustement (procédure)** | la DGI assure assiette, liquidation et recouvrement pour les collectivités ; ne change ni l'impôt ni l'attributaire ; registre seulement |
| 2026-09-11 | Ordonnance 2026-022, art. 3, 11, 19, 21-24 (n°21/2026 p. 863-869) | **étape de A** (recommandé) ; *autre lecture* : rupture | communes 75 %, régions 25 %, cercles sortis ; District 60/40 transitoire (art. 19) ; voirie à 3 000 F. **Désaccord de volume** : `taxe-fonciere.yml` la classe `rupture: true`, le plan de l'ITS « ajustement ». L'humain tranche une fois pour le volume (Q5) |

Bilan : trois ruptures, dans la fourchette de trois à six. A (1996-1997, affectation) et C (2005,
synthétique) sont propres à un secondaire. B (1999) fonde le régime lu. **Aucune réforme lue ne
touche le cœur de la patente après 1999** : la section « réformes » est un entre-temps (§ 3, n°4),
pas une suite de grandes réformes.

**Ce que la loi cherche** : aucune de ces lois n'a d'exposé des motifs relevé.
- 99-011, 05-048, 10-014 : intitulé seul (« portant modification du Code général des impôts » ; « de
  la loi n°06-067 »).
- 2011-036 et 2026-022 : « relative aux » / « déterminant les ressources fiscales » des
  collectivités.
- 96-058 et 96-051 : **intitulés exacts non relevés** (Q2).

**Contexte** (sources de l'époque) : aucun dans la note → `TODO (documentaliste)`, rien n'est écrit.

## 3. Sections, dans l'ordre du plan type (r. 16)

Préfixe `patente` ; ancre de chapitre `#sec-patente`.

0. **Ouverture** (`# La contribution des patentes et l'impôt synthétique {#sec-patente .domicile-unique}`).
   L'objet : deux impôts sur l'activité des entreprises et des exploitants. Le texte fondateur lu est
   la loi 99-011. Encadré « Comment les dates sont lues dans ce chapitre » : la clause d'effet de
   99-011, avec ses deux dates (1er janvier pour le synthétique, promulgation pour la patente), et la
   règle de publication pour les textes sans clause (05-048, 2026-022…).
1. **Vue d'ensemble** (`en_bref`, `#sec-patente-vue`).
   - Établit : qui paie (toute personne exerçant un commerce, une industrie ou une profession ; sous
     le plafond, l'impôt synthétique à la place), à qui va le produit (aux collectivités depuis 1997).
   - Premier plan : tableau des ruptures à quatre colonnes (A, B, C) ; trois points en gras (patente
     = droit fixe + 10 % de la valeur locative ; forfait libératoire ; produit local).
   - Poids : **non chiffrable** (`TODO (données)`, ancre `RECHERCHE` rendement) ; plan en prose.
   - Frise : `TODO (figures)`.
2. **La mise en place, 1999** (`mise_en_place`, `#sec-patente-mise-en-place`).
   - Antécédent : patente et licences de l'AOF (contexte, comptes du Sénégal, présentés comme tels) ;
     CGI de 1970, tableaux A à D, attesté et non lu ; impôt synthétique antérieur à 1999 (constat +
     ancre `RECHERCHE`).
   - Ce que 1999 pose : art. 276 et ses trois zones, tableaux A et B, tableau D abrogé ; art. 173-177
     pour le synthétique ; exemptions réciproques (art. 242-3°, 274 bis).
   - Entrée en vigueur : deux dates.
   - Premier plan : **tableau 1** (tarif de la patente de 1999, § 5).
   - Replié : « Loi de 1999 sur la patente et l'impôt synthétique : articles réécrits, un par un »
     (art. 242, 262, 262 bis, 264, 274, 274 bis, 276 ; 173-185).
3. **Comment se calcule** (`calcul`, `#sec-patente-calcul`).
   - Patente, en étapes numérotées : (1) redevable et exemptions ; (2) classe selon l'activité et le
     chiffre d'affaires, zone selon le lieu (tableau A), ou tableau B pour les marchés (2 ou 2,5 F
     pour 100 F encaissés), ou tableau C pour l'import-export ; (3) droit proportionnel de 10 % de la
     valeur locative.
   - Formule $P = DF(c, z) + \max(0{,}10 \cdot VL,\; DF/4)$, sous réserve : le plancher du quart et la
     valeur locative minimale ne sont connus que par la copie DGI. Le rédacteur le dit, ou réduit la
     formule à $DF + 0{,}10 \cdot VL$ (1999, vérifié).
   - Impôt synthétique : forfait selon activité, tranche et zone ; vignette avant le 31 mars ;
     bascule au réel au-dessus du plafond, la fraction payée valant acompte.
   - Licence : renvoi à sa section.
4. **De 1999 à aujourd'hui : ce qui a changé** (`reformes`, `#sec-patente-etapes`), une seule
   section (seuil C2).
   - Tableau synoptique des étapes datées, une ligne par texte (registre engendré).
   - Paragraphes « **Entre 1999 et 2026**, … » : le tarif de la patente reste le même pour les
     classes 1 à 4 entre 1999 et la copie consolidée, sans texte intermédiaire lu, donc sans
     continuité prouvée année par année ; la recodification de 2006 renumérote ; neuf classes
     apparaissent à une date inconnue.
   - Naissances annoncées en deux phrases avec renvoi : réel simplifié en 2005
     (→ `@sec-patente-synthetique`, `@sec-is`) ; affectation 1997-2026 (→ `@sec-patente-produit`).
   - Bloc `reformes` + registre replié « Contribution des patentes : textes datés, 1997-2026 ».
   - Chronologie repliée par élément du cœur (redevables et exemptions ; tarif du droit fixe ; droit
     proportionnel).
5. **L'état du droit au 1er janvier 2026** (`etat_du_droit`, `#sec-patente-etat-du-droit`).
   - Patente : art. 130-144-A, neuf classes, tableau C. Synthétique : plafond de 50 M, 3 % du
     chiffre d'affaires hors taxe, première année exonérée.
   - **Tout cela vient de la copie consolidée de la DGI**, ce que le texte doit dire : « selon le
     Code consolidé publié par la DGI ; les lois de finances qui l'ont fixé ne sont pas retrouvées au
     Journal officiel ».
   - L'ordonnance 2026-022, postérieure à la date d'état, est dite en une phrase.
   - Population couverte (nombre de patentés et d'assujettis au synthétique) : inconnue,
     `TODO (données)`.
   - **Q6** : publier l'état du droit sur la seule copie consolidée ? Recommandation : oui, signalé,
     et sans le saisir dans `parametres`.
   - Non replié (r. 19).
6. **L'impôt synthétique** (`secondaire`, `#sec-patente-synthetique`).
   - Né de… (antécédent non trouvé), refondu en 1999 : champ, exclusions, effet libératoire, part de
     la patente dans le forfait (10,45 %, arrêté hors J.O., signalé).
   - 2005 : rupture C. Le réel simplifié se décrit en trois phrases et renvoie à `@sec-is`.
   - 2008, 2010 : tarifs ; 2014-2015 : ligne signalée.
   - Premier plan : **tableau 2** et **figure 1** (§ 5).
   - Replié : « Impôt synthétique : textes datés et tarifs, 1999-2010 », puis « Tarif de 1999,
     rubriques par activité » (le reste du tarif, p. 377-378, n'étant pas relu, il est signalé).
7. **La licence** (`secondaire`, `#sec-patente-licence`).
   - Ce qui est établi : indépendante de la patente, assujettis au synthétique exempts (1999,
     art. 274, 274 bis ; art. 145-149-C actuels).
   - Tableau D actuel, copie DGI : quatre classes × trois zones, sur la ligne « selon le Code
     consolidé ».
   - Montants de 1999 (tableau E) **non lus** : constat.
   - Section courte, sans repli.
8. **Ce que l'impôt rapporte, et à qui** (`rendement`, `#sec-patente-rendement`).
   - 8.1 **À qui va le produit** (`#sec-patente-produit`) : rupture A, puis 2000, 2011, 2019, 2026 ;
     **tableau 3** ; la taxe de voirie en une phrase ; replié : « Répartition du produit des patentes
     et licences : textes, 1997-2026 ».
   - 8.2 **Le rendement** : aucune série ; constat court, ancre `RECHERCHE`, `TODO (données)` (pistes :
     TOFE EDEN, lois de règlement, budgets communaux, annexe des dépenses fiscales de la L.F. 2019).
9. **Dans les comptes** (`comptes`, facultatif) : seulement si `plan-macro.yml` porte une clé
   `accounts_boxes` pour la patente. Sinon, rien.
10. **Base législative** (non numérotée) : les deux dispositifs.

Aucune section sur le modèle ni sur le dépouillement.

## 4. Premier plan / replié (résumé)

| Élément | Place |
|---|---|
| Tableau des ruptures (A, B, C) | premier plan, vue d'ensemble |
| Tarif de la patente de 1999 (tableau 1) | premier plan, mise en place (non replié, il fonde la comparaison avec le Code actuel) |
| Articles réécrits par 99-011 | replié (mise en place) |
| Textes datés de la patente ; chronologie par élément du cœur | replié (§ 4 du chapitre) |
| État du droit au 1er janvier 2026 | premier plan, non replié |
| Tarifs du synthétique comparés (tableau 2, figure 1) | premier plan (section 6) |
| Rubriques complètes du tarif de 1999, 2008 et 2010 | replié (section 6) |
| Licence, tableau D | premier plan (court) |
| Clés de répartition (tableau 3) | premier plan (8.1) ; textes repliés |
| Arrêté 99-0893, L.F. 2014-2015, neuf classes | dans les registres, signalés, et une phrase en prose à l'endroit utile |

**Ce que le repli pourrait cacher à tort** (risques) :
- R1 : que le 3 % et le seuil de 50 M ne sont pas datés. Cela doit rester dans le texte principal
  (état du droit), pas seulement au registre.
- R2 : que la continuité du tarif de la patente de 1999 à aujourd'hui n'est pas prouvée.
- R3 : la coquille du J.O. (BTP, 3e zone, « 60 000 » pour 360 000), qui doit figurer en note du
  tableau 1.

## 5. Tableaux et figures attendus

| N° | Objet | Série / source | Nature → vue | État |
|---|---|---|---|---|
| Tableau 1 | Droit fixe de la patente, tableau A de 1999, par classe (exceptionnelle : bornes 1 000 000 / 800 000 / 600 000 à 500 000 / 400 000 / 300 000 ; classes 1 à 4) et par zone (Bamako / chefs-lieux / autres) ; ligne « Source : loi 99-011, art. 276 (J.O. n°10/1999 p. 384-389) » | note P3, P2 relu | montant individuel ; grille de classement, pas une série ; une colonne optionnelle « CGI consolidé » pour les classes 1 à 9 (comparatif, une colonne par texte) | **faisable** ; paliers intermédiaires de la classe exceptionnelle à prendre sur l'image si on les veut (la note ne donne que les bornes) |
| Figure 1 | Forfait synthétique des commerçants selon le chiffre d'affaires : escalier 1999 contre 2008 (= 2010) ; revendeurs à part | note S1, S5, S6 (P2) | montant individuel → **FCFA constants** (série `ml-ipc`), courants en note | **faisable** (données de la note ; un fichier `figdata` à créer). Question : 1999 a des zones pour les revendeurs, 2008 n'en montre pas dans la note (Q7) |
| Tableau 2 | Forfait des artisans selon le nombre d'ouvriers, 1999 / 2008 / 2010 (une colonne par texte ; 1999 : 4 classes, 2008 : 6, 2010 : 7) | S1, S5, S6 (P2) | montant individuel (courant ; le constant passe en figure si `ppg-check-tables` le demande) | **faisable** ; couture (machines → chiffre d'affaires) en une phrase |
| Tableau 3 | Répartition du produit des patentes et licences : 96-058 et 96-051 / 00-044 / 2011-036 / 2026-022 (une colonne par texte ; lignes : District, communes du District, communes, cercles, régions) | P2, P4, P6, P8 | taux → aucun enrichissement | **faisable** |
| Figure 2 | Rendement de la patente et du synthétique, en part des recettes de l'État puis du PIB (base dite) | aucune | agrégat → part des recettes et du PIB, jamais de monnaie constante | **à documenter d'abord** |
| (écartée) | Érosion réelle du droit fixe de la 1re classe (350 000 F de 1999 à la copie DGI) | deux points seulement | montant individuel → constant | **à documenter d'abord** : continuité non prouvée (R2) ; ne pas tracer de ligne entre deux points |

Pas de tableau brut de paramètres datés : les clés de répartition sont un tableau comparatif court
(r. 16). Les tarifs complets vont dans les registres repliés.

## 6. Esquisse des dispositifs (schéma `ppg_core.dispositif` : `Etape`, `Texte`, `Parametre`)

Esquisse seulement, rien n'est écrit dans `dispositifs/`. Clés `fascicule` et `note` pour la
traçabilité ; pas de `chemin` : aucun paramètre du modèle connu ici, rien à inventer.

```yaml
# dispositifs/patente.yml — en-tête : convention de date (§ 0), source = depouillement-patente-synthetique.md
id: patente
titre: Contribution des patentes et licences
etapes:
  - {periode: époque coloniale — patente et licences de l'AOF, statut: a_reconstituer, nature: "…(P0, contexte)", textes: []}
  - {periode: avant 1999 — CGI de 1970, tableaux A à D, statut: a_reconstituer, nature: "…(P1)", textes: [agréments, ex. mali-1997-04]}
  - id: affectation-1997
    date_effet: "1997-01-15"   # règle 3 (loi du 16 octobre 1996)
    portee: rupture            # nouveau bénéficiaire
    ce_que_cherche: null       # intitulé à relever (Q2)
    avant: "attributaire non établi"
    apres: "District 60 %, communes du District 40 %"
    statut: verifie
    textes: [{titre: Loi n°96-058/AN-RM du 16 octobre 1996, article: art. 1 et 5, jo: "J.O. n°1 du 15 janvier 1997, p. 2-3", fascicule: mali-1997-01}]
  - {date_effet: "1997-01-31", portee: etape, rupture_de: affectation-1997, statut: verifie,
     nature: "communes hors Bamako : 100 %", textes: [{titre: Loi n°96-051, article: art. 5, jo: "J.O. n°2 du 31 janvier 1997, p. 45-46"}]}
  - id: tarif-1999
    date_effet: "1999-04-01"   # clause : art. 2, « date de promulgation » pour les autres impôts
    portee: rupture            # autre lecture : etape (Q3)
    ce_que_cherche: {citation: "portant modification du Code général des impôts", texte: intitulé de la loi 99-011}
    statut: verifie
    textes: [{titre: Loi n°99-011 du 1er avril 1999 portant modification du CGI, article: "art. 242, 262, 262 bis, 264, 274, 274 bis, 276 ; art. 2", jo: "J.O. n°10 du 10 mai 1999, p. 383-392", fascicule: mali-1999-10}]
  - {date_effet: "2000-07-20", portee: etape, rupture_de: affectation-1997, statut: verifie, avant: "communes 100 %", apres: "communes 60 %, cercles 25 %, régions 15 %"}
  - {date_effet: "2007-02-20", portee: etape, rupture_de: tarif-1999, statut: annonce, nature: "CGI 2006 : art. 276 → 144-A (copie DGI)"}
  - {date_effet: "2011-09-02", portee: ajustement, statut: verifie, nature: "mêmes clés ; abroge 00-044 ; voirie 5 % ou 2 000 F"}
  - {date_effet: "2019-08-30", portee: ajustement, statut: verifie, nature: "recouvrement par la DGI (décret 2019-0587, art. 49)"}   # clause non lue (Q4)
  - {date_effet: "2026-09-11", portee: etape, rupture_de: affectation-1997, statut: verifie, avant: "60/25/15", apres: "communes 75 %, régions 25 %"}   # Q5
  - {periode: date non établie — tarif à neuf classes, statut: a_reconstituer, textes: []}
  # licence : étape 1999 (art. 274, 274 bis ; tableau E non lu) ; tableau D actuel en statut annonce
parametres:
  - {id: droit_proportionnel, libelle: Droit proportionnel sur la valeur locative, unite: "%", valeurs: {"1999-04-01": 0.10}, etapes: {"1999-04-01": tarif-1999}}
  - {id: part_commune, libelle: Part des communes (hors District), unite: "%", valeurs: {"1997-01-31": 1.00, "2000-07-20": 0.60, "2026-09-11": 0.75}}
  - {id: part_cercle, unite: "%", valeurs: {"2000-07-20": 0.25, "2026-09-11": null}}
  - {id: part_region, unite: "%", valeurs: {"2000-07-20": 0.15, "2026-09-11": 0.25}}
  - {id: part_district, libelle: Part du District de Bamako, unite: "%", valeurs: {"1997-01-15": 0.60}}   # 40 % aux communes du District ; reconduit en 2011 et 2026 (art. 19)
  # droit fixe : type bareme/ensemble par classe × zone seulement si le modèle en a besoin ; sinon le tableau 1 suffit
```

```yaml
# dispositifs/impot-synthetique.yml
id: impot-synthetique
titre: Impôt synthétique (régime forfaitaire des exploitants individuels)
etapes:
  - {periode: avant 1999 — création, statut: a_reconstituer, textes: []}
  - id: refonte-1999
    date_effet: "1999-01-01"    # clause : art. 2 de la loi 99-011
    portee: rupture
    population: "exploitants individuels, chiffre d'affaires ≤ 30 M F HT, hors exclusions de l'art. 174"
    statut: verifie
    textes: [{titre: Loi n°99-011, article: "art. 173-185 ; art. 2", jo: "J.O. n°10 du 10 mai 1999, p. 373-380, 392"}]
  - {periode: 1999 — arrêté n°99-0893/MF-SG du 18 mai 1999 (fractions), portee: etape, rupture_de: refonte-1999, statut: annonce}   # pas de date_effet : non publié au J.O. lu
  - id: reel-simplifie-2005
    date_effet: "2005-10-31"    # règle 3 : pas de clause (loi du 18 août 2005)
    portee: rupture             # un dispositif voisin naît (domicile : impot-societes.yml)
    avant: "au-delà de 30 M : bénéfice réel ; retour après deux ans sous le plafond"
    apres: "30-100 M (ou 30-50 M) : réel simplifié sur option ; retour après trois exercices"
    statut: verifie
    textes: [{titre: Loi n°05-048 du 18 août 2005, article: "art. 1-2 (art. 173, 174, 185, 185-1 s.)", jo: "J.O. n°30 du 31 octobre 2005, p. 1171-1174"}]
  - {date_effet: "2007-02-20", portee: etape, rupture_de: refonte-1999, statut: a_reconstituer, nature: "tarif à l'art. 74 ; barème 2006-2007 non lu"}
  - {date_effet: "2008-03-28", portee: ajustement, statut: verifie, textes: [{titre: Loi n°08-009 du 28 février 2008, jo: "J.O. n°13 du 28 mars 2008, p. 485-490 s."}]}   # Q1
  - {date_effet: "2010-07-09", portee: ajustement, statut: verifie, textes: [{titre: Loi n°10-014 du 31 mai 2010, article: art. 74 nouveau, jo: "J.O. n°28 du 9 juillet 2010, p. 1082-1091"}]}
  - {periode: L.F. 2014 et 2015 — plafond de 50 M, taux de 3 % (non daté au J.O.), statut: annonce, textes: [copie consolidée DGI ; loi 2014-020 (titre seul)]}   # sans portée ni date_effet
parametres:
  - {id: plafond_ca, libelle: Plafond de chiffre d'affaires hors taxes, unite: FCFA, valeurs: {"1999-01-01": 30000000}, etapes: {"1999-01-01": refonte-1999}}
  # 50 M et 3 % : non saisis (statut annonce ; « rien sans texte », r. 2 de rediger-un-chapitre)
```

## 7. Questions au documentaliste et à l'humain

- **Q1 (humain)** : règle 2 ou 3 pour les tarifs annuels sans clause (§ 0). Recommandation : règle 3.
- **Q2 (documentaliste)** : intitulés exacts des lois 96-058 et 96-051, et l'attributaire de la patente
  avant 1996 (l'État ?), pour écrire « avant → après » de la rupture A.
- **Q3 (documentaliste)** : le tarif d'avant 1999 (CGI de 1970), pour trancher entre rupture et étape
  en 1999, et dire si les zones sont nouvelles.
- **Q4 (documentaliste)** : clause d'effet du décret 2019-0587.
- **Q5 — TRANCHÉ 26/12 : étape (taxe-fonciere.yml aligné)** (humain, pour tout le volume) : l'ordonnance 2026-022 est-elle une rupture ou une étape de
  l'affectation ? Elle est classée rupture dans `taxe-fonciere.yml`, ajustement dans le plan de l'ITS.
  Recommandation : étape, et aligner `taxe-fonciere.yml`.
  - Pour : aucun bénéficiaire nouveau.
  - Contre : la disparition du cercle change la carte des attributaires.
- **Q6 — TRANCHÉ 26/12 : signalé, non saisi (pas de date d'effet)** (humain) : état du droit au 1er janvier 2026 fondé sur la copie consolidée de la DGI.
  Recommandation : oui, signalé, non saisi.
- **Q7 (documentaliste)** : les zones du tarif synthétique disparaissent-elles en 2008, pour les
  revendeurs ? La note ne le dit pas.

## 8. Lacunes à dire au lecteur (constat + conséquence, ancres `RECHERCHE`)

- Texte de création de la patente au Soudan français ; tarif d'avant 1999.
- Création de l'impôt synthétique avant 1999.
- Barèmes 2006-2007 (CGI 2006 non publié en entier au J.O.).
- Date et texte du tarif à neuf classes.
- Lois de finances 2014 et 2015 : plafond de 50 M et taux de 3 % non datés.
- Arrêté 99-0893 absent du J.O.
- Montants de la licence en 1999.
- Rendement : aucune série.
- Population couverte : inconnue.
- Pages relues seulement en partie : tarif de 1999, p. 377-378 ; loi 08-009, p. 491 et suivantes ;
  loi 10-014, p. 1090-1091 (OCR seul).
