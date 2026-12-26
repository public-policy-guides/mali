# Fiche de plan — volume « Les cotisations sociales » (quatre chapitres et présentation)

Rôle : architecte. Date : 2026-12-27. Volume visé : `site/fr/cotisations-sociales/` (structure-fr.yml :
`index.qmd`, `_cotisations_sociales_salaries_du_secteur_prive.qmd`,
`_cotisations_sociales_non_salaries_et_regimes_universels.qmd`, `_cotisations_sociales_agents_publics.qmd`,
`_prestations_familiales.qmd`). Modèle de forme : `site/fr/fiscalite/_patente_synthetique.qmd` et
`docs/notes/plan-patente-synthetique.md`.

**Matériau, seul** : `dispositifs/cotisations-sociales.yml` (désormais **CS**), `dispositifs/prestations-familiales.yml`
(**PF**), `docs/notes/depouillement-cotisations.md` (**DC**), `sources/citations-jo.yml` (l. 314-460 et
610-686), `site/fr/cotisations-sociales/references.json`, les cinq `.qmd` actuels (squelettes : ouverture
d'une phrase, état du droit et registre engendrés, base législative), `data/smig.csv`,
`data/seriescache/ml-ipc.csv`, le backlog `docs/notes/backlog-2025-11-30.md` (l. 196-230, 400-408, 767-770).
Aucun fait ajouté : ce que ce matériau ne porte pas figure en **question** (§ 7) ou en **LACUNE** (§ 8).

Ce que cette fiche **ne** livre **pas** (la consigne limite l'écriture à ce seul fichier) : le plan
structuré `docs/notes/<volume>-<chapitre>-plan.yml` (schéma `socle.squelette.Plan`) et le contrôle
`ppg-scaffold` — reportés (voir Reports).

### Conventions de renvoi

- **Clés de référence** (présentes dans `references.json`) : `mali1999loi047`, `mali2003loi036`,
  `mali2009loi015`, `mali2010dec578`, `mali2017loi020`, `mali2018loi053`, `mali2018dec0707`,
  `mali2018loi074`, `mali2008dec530`, `mali2015dec0362`, `mali1999loi011`, `mali2004smig`,
  `mali2015smig`. Tout autre texte cité ci-dessous **n'a pas de clé** : il n'existe que dans le
  registre et `citations-jo.yml` (marqué *[sans clé]*) ; la création des clés relève de la passe
  bibliographie, pas du rédacteur (§ 7, Q1).
- **Étapes du registre** : désignées par leur `periode`, abrégée (ex. CS « AMO, depuis 2010 »). Les
  ancres engendrées sont de la forme `#r-<dispositif>-<année>` (vues dans `_site/` :
  `r-cotisations-sociales-1999, -2004, -2010, -2017, -2018, -2019` ; `r-prestations-familiales-2004,
  -2008, -2015`). **Collision probable** : CS n'a pas d'ancre pour l'étape CRM (sans `date_effet`) ni
  d'ancre lue pour 2020 (ANPE/ONEF) et 2024 (apprentis) ; PF n'en a pas pour 1997 et 2003 dans le rendu
  consulté (rendu peut-être ancien). À contrôler au scaffold (§ 7, Q2).

---

## 0. Le découpage du volume : vérifié borne par borne

Le volume découpe **par population** (champ `regime` du registre CS) : salariés du privé /
non-salariés et régimes universels / agents publics, plus un chapitre de prestations. Vérification :

| Borne | Tient-elle ? | Pourquoi |
|---|---|---|
| Salariés du privé | **oui, mais cœur illisible** | Le régime général INPS (loi n°99-041) n'est connu que par visas (CS, étape « INPS, avant 1999 et depuis 1999 », statut `a_reconstituer`) : aucun taux de branche lu. |
| Non-salariés et universels | **oui** | Deux textes fondateurs lus, de même objet (couvrir ceux que le salariat n'atteint pas) : loi 99-047 art. 1er, 2, 4 ; loi 2018-074 art. 40-41. |
| Agents publics | **oui** | Textes propres lus : loi 2017-020, loi 2018-053, décrets 2017-1001, 2018-0707, 2021-0768. |
| Prestations familiales | **oui** | Dispositif de prestation distinct (registre PF propre) ; c'est le seul chapitre « à qui et combien ». |

**Problème transversal : l'AMO.** Le décret 10-578 fixe d'un même article des taux pour cinq publics
(salarié privé et public 3,06 % ; employeur privé 3,50 % ; État ou collectivité employeur 4,48 % ;
pensionnés 0,75 % ; volontaires INPS 6,56 % — CS « AMO, depuis 2010 ») mais le registre l'étiquette
`regime: salariés du secteur privé`. Options :

- (a) **AMO racontée en entier dans le chapitre « salariés du privé »**, rappelée en une ligne avec
  renvoi dans les deux autres (taux 4,48 % / 3,06 % chez les agents publics ; 6,56 % et RAMU chez les
  non-salariés). Pour : respecte r. 17 (un fait raconté une fois), ne touche pas au manifeste. Contre :
  le chapitre privé porte un taux de l'État employeur.
- (b) Chapitre propre « L'assurance maladie : AMO puis RAMU ». Pour : une épine nette (loi 09-015 →
  loi 2018-074), et un chapitre privé qui ne garde que l'INPS et l'emploi. Contre : modifie
  `structure-fr.yml` et le champ `regime` du registre ; le chapitre privé devient très maigre.
- (c) Statu quo étiquette, mais AMO racontée deux fois. Rejeté (r. 17).

**Recommandation : (a)**, avec à terme (b) si le documentaliste retrouve le Code de 1999 (sinon le
chapitre privé reste dominé par l'AMO, ce qui revient à (b) sans le dire). Décision humaine (Q3).

**Livre et dépôt (§ 5).** Les quatre chapitres sont des chapitres de **dispositif** ; aucun ne dépasse
le seuil (squelettes) ni ne porte deux épines, sauf l'option (b) ci-dessus. **Domiciles** : les pensions
(prestations) sont au volume `retraites` (`dispositifs/retraites.yml`) ; ici seulement la **cotisation**.
Les lois 03-036 et 06-008 (pensions INPS) et l'ordonnance 79-7 (pensions CRM) ont leur domicile au volume
retraites : une phrase et un renvoi. L'exonération d'ITS des allocations familiales (loi 99-011, art. 3
nouveau CGI) a son domicile en fiscalité (`_impot_revenu.qmd`) : une phrase et un renvoi au chapitre PF.
Le SMIG (plancher d'assiette AMO) a son domicile au volume `marche-travail` (renvoi).

---

## 1. Présentation du volume (`index.qmd`)

**Établit** : ce que sont les prélèvements sociaux maliens, quelles caisses les reçoivent (INPS,
CMSS, organisme AMO non nommé dans le matériau — voir LACUNES), et ce que le dépôt sait et ne sait pas.

- Garder la prose actuelle (objet, public, méthode JO) et le plan du volume, **réécrit selon l'option
  retenue au § 0** (l'AMO apparaît une fois, dans le chapitre privé).
- Ajouter un paragraphe « **Ce qui manque** », constat + conséquence de droit (r. 4) : taux par branche
  du régime général INPS non publiés au corpus (CS, étape INPS) ; aucun décret de taux RAMU (CS, étape
  RAMU) ; continuité des allocations après 2015 non établie (PF, dernière étape). Ancre
  `<!-- RECHERCHE cotisations-inps-1999 -->`.
- **Figure « Ce que pèse … »** (TODO existant) : **non faisable** — aucune série de recettes de
  cotisations (INPS, CMSS, AMO) dans `data/` ni de D.61 dans les comptes nationaux en cache
  (`ml-cn-undata-agregats.csv` ne porte que D.1 avec le reste du monde). Le TODO reste, motivé.
- **Figure proposée, faisable** : **frise du volume** (comme la frise de `_patente_synthetique.qmd`),
  un couloir par population, étapes datées des registres CS et PF ; rien de calculé. Marquer : 1999
  (loi 99-047), 2004 (décret 04-567), 2010 (décret 10-578), 2017 (loi 2017-020), 2019 (effet du décret
  2018-0707), 2020 (ord. 2020-015), 2003/2008/2015 (allocations familiales). Les étapes sans date
  (CRM, INPS 1999 hors corpus) en pointillé, libellées « non daté ».

---

## 2. Chapitre « Les cotisations — les salariés du secteur privé »

### 2.1 Classement des textes

| Texte | Article lu | Classement | Commentaire |
|---|---|---|---|
| Loi n°99-041 du 12 août 1999 (Code de prévoyance sociale) *[sans clé]* | **non lu** (visas seuls, DC) | **ne porte pas de rupture** ; ligne au registre, signalée | Fondateur présumé du régime général ; texte hors corpus. |
| Loi n°96-004 du 26 janvier 1996 (création de l'INPS) | **non lu** ; citée dans la `nature` de CS seulement, pas en `textes` | hors registre, signalé | Question Q4. |
| Loi 03-036 (`mali2003loi036`), loi 06-008 *[sans clé]* | art. 143-157 et 144, 158 | **hors sujet** (pensions, « aucun taux de cotisation ») | Renvoi au volume retraites. |
| Loi n°09-015 du 26 juin 2009 (`mali2009loi015`) | art. 44, 47 | **rupture** : nouveau dispositif (assurance maladie obligatoire), nouvel objet de la loi (son intitulé : « institution du régime d'AMO ») | Assiette : ensemble des rémunérations, primes et indemnités comprises, sans plafond. |
| Décret n°09-552 du 12 octobre 2009 *[sans clé]* | art. 106, 110, 111 | **étape** de l'AMO | Plancher SMIG ; part ouvrière ≤ 50 % ; taux par décret. |
| Décret n°10-578 du 26 octobre 2010 (`mali2010dec578`) | art. 3-7 ; art. 5 al. 2 | **étape** de l'AMO (premiers taux) | 3,06 % / 3,50 % (dont « les 2 % versés par les employeurs au titre de la branche protection contre la maladie servie par l'INPS »). |
| Ordonnance n°2020-015 du 24 décembre 2020 *[sans clé]* | art. 1er-3, 8 | **rupture d'un dispositif secondaire** (nouveaux financés : ANPE et ONEF) — *autre lecture* : **étape** d'une cotisation emploi existant depuis 1961 (ordonnance n°1/PG-RM, abrogée, taux non lu) | 1 % de la masse salariale, employeur, recouvrée par l'INPS. |
| Arrêté n°2024-4363 du 27 décembre 2024 *[sans clé]* | art. A.7-1 nouveau | **ajustement** propre à un public (apprentis) | 2 % forfaitaire de l'allocation mensuelle. |
| Ordonnance n°1/PG-RM du 7 février 1961 (ONMO) | **non lue** (connue par l'abrogation, art. 8 ord. 2020-015) | antécédent, signalé, sans rupture | Taux non lu. |

**Une seule rupture lue au cœur (l'AMO)** → pas de section « grandes réformes » : le plan annonce le
tableau « **loi fondatrice et principales étapes** » (r. 15) : loi 09-015 → décret 09-552 → décret
10-578 → (renvoi) loi 2018-074 et décret 2022-0018, qui reprennent l'assiette sans nouveau taux.

**Désaccord avec le registre** : CS marque l'AMO `rupture: true` (accord) ; aucun autre drapeau. Le
classement ci-dessus de l'ordonnance 2020-015 est à porter au registre (`portee`), hors de ce chantier.

### 2.2 Frontière

**Cœur** : la cotisation assise sur le salaire du Code du travail qui finance les branches de
sécurité sociale (INPS : prestations familiales, AT/MP, vieillesse-invalidité-décès, maladie jusqu'en
2010 ; AMO depuis 2010). Sans elle, pas de régime. **Secondaires** : la cotisation emploi (ANPE/ONEF),
parce qu'elle finance d'autres organismes que les caisses, par la seule charge patronale, l'INPS n'en
étant que le percepteur (ord. 2020-015) ; le forfait des apprentis, parce qu'il aménage l'assiette pour
un public (arrêté 2024-4363). Deux secondaires : dans la borne.

### 2.3 Sections (ordre r. 16)

1. **Ouverture** — objet ; texte fondateur lisible : loi 09-015 (`mali2009loi015`) ; dire que le régime
   général INPS repose sur la loi 99-041, connue par visas seulement. **Encadré de datation** : le
   décret 10-578 ne précise pas de date d'effet ; le registre retient la signature (2010-10-26) alors
   que la convention du dépôt (plan patente, § 0) retient la publication (J.O. n°48 du 26 novembre 2010)
   → **Q5, à trancher avant rédaction**.
2. **Vue d'ensemble** — tableau des ruptures à quatre colonnes (date ; texte ; ce que la loi cherche,
   par son intitulé ; avant → après) : une ligne AMO 2009/2010, une ligne cotisation emploi 2020
   (marquée « dispositif secondaire »). 2-4 points : (i) cotisation maladie sans plafond depuis 2010 ;
   (ii) la branche maladie INPS de 2 % patronal fondue dans l'AMO (`mali2010dec578`, art. 5 al. 2) ;
   (iii) les taux des autres branches INPS ne sont pas documentés ; (iv) 1 % emploi depuis 2020. Poids :
   « non mesuré » (aucune série). Plan du chapitre.
3. **La mise en place : de la branche maladie de l'INPS à l'AMO** — **antécédent** : régime général
   INPS (CS, étape INPS ; loi 99-041 par visas) et sa branche maladie à 2 % patronal ; contexte :
   aucune source d'époque au matériau (« objet non relevé » hormis l'intitulé) → Q6. Puis la loi 09-015
   (art. 44 assiette, art. 47 précompte par l'employeur débiteur), le décret 09-552 (art. 106, 110, 111),
   le décret 10-578 (art. 3-7).
4. **Comment se calcule la cotisation** — formules en symboles, valeurs en égalités datées (r. 14) :
   assiette = rémunération totale (primes et indemnités comprises), plancher SMIG (09-552 art. 106) ;
   part salariale = 3,06 % ; part patronale = 3,50 % ; contrainte part ouvrière ≤ 50 % du taux total
   (09-552 art. 110 ; reprise 2022-0018 art. 121). Exemple chiffré **facultatif**, si l'humain l'admet
   (Q7) : cotisation salariale au plancher = 3,06 % × SMIG mensuel (`data/smig.csv`, 40 000 FCFA au
   2016-01-01, `mali2015smig`). Un paragraphe : ce que le dépôt ne peut pas calculer (branches INPS).
5. **Tableau « loi fondatrice et principales étapes »** (r. 15), remplace les grandes réformes.
   Entre-temps (2010 → 2022) : une phrase et renvoi au registre et au chapitre non-salariés (RAMU).
6. **L'état du droit au 1^er^ décembre 2026** — bloc engendré `etat_du_droit` actuel (premier plan, non
   replié) ; ajouter une phrase « population couverte : non documentée » (LACUNE).
7. **La cotisation pour l'emploi (ANPE et ONEF)** — section secondaire : antécédent 1961 (ONMO, taux non
   lu), ordonnance 2020-015 (1 %, employeur, assiette des cotisations familiales, recouvrement INPS).
8. **Les apprentis** — section secondaire courte : 2 % forfaitaire de l'allocation (arrêté 2024-4363) ;
   renvoi au volume marché du travail pour l'allocation d'apprentissage en % du SMIG (décret
   2022-0125, art. D.7-8, `citations-jo.yml` l. 483) *[sans clé]*.
9. **Base législative** (inchangée, engendrée).

**Premier plan / replié** : premier plan = tableau fondatrice/étapes, état du droit, formule ; replié
(`.chronologie-repliable`) = registre complet « Les cotisations des salariés du privé : les textes,
date par date » (bloc engendré actuel), où restent les lois 03-036 et 06-008 avec leur mention
« aucun taux ».

**Figures** : aucune figure de série faisable (taux : un escalier à deux marches serait creux).
Le tableau des étapes suffit.

---

## 3. Chapitre « Les cotisations — les non-salariés et les régimes universels »

### 3.1 Classement

| Texte | Article lu | Classement |
|---|---|---|
| Loi n°99-047 du 28 décembre 1999 (`mali1999loi047`) | art. 1er, 2, 4 | **rupture** : nouveau public (professions libérales, artisanales, commerciales, industrielles, indépendants) ; intitulé : « instituant l'assurance volontaire » |
| Communiqué du Conseil des ministres de 2002 (mali-2002-08, DC) | contrôlé et écarté (DC) | hors registre ; annonce seulement |
| Décret n°04-567 du 8 décembre 2004 *[sans clé]* | art. 9-10 (et 20, 23-34 pour les PF) | **étape** de la loi 99-047 (classes et taux 8 / 2 / 9 %) |
| Décret 10-578 (`mali2010dec578`) | art. 3-7 | **étape** de l'AMO appliquée aux volontaires (6,56 %) — renvoi au chapitre privé |
| Loi n°2018-074 du 31 décembre 2018 (`mali2018loi074`) | art. 40-41 | **rupture** : nouveau dispositif (intitulé : « institution du régime d'assurance maladie universelle ») |
| Décret n°2022-0018 du 28 janvier 2022 *[sans clé]* | art. 107, 121, 133 | **étape** du RAMU (assiette, deux parts ; abroge 09-552 ; **aucun taux**) |

Deux ruptures, sans lien de cœur entre elles : voir frontière.

### 3.2 Frontière

**Cœur** : l'assurance volontaire INPS des non-salariés (seul prélèvement chiffré du chapitre :
19 % entièrement à la charge de l'assuré). **Secondaire** : le RAMU, qui étend l'assurance maladie à
tous, mais sans taux propre publié. *Autre lecture* : RAMU cœur (« régimes universels » au titre),
assurance volontaire secondaire. Contre : un cœur sans taux ferait un chapitre sans calcul.
Recommandation : assurance volontaire au cœur ; revue humaine (Q8). Le titre du chapitre nomme les deux.

### 3.3 Sections

1. **Ouverture** — objet ; fondateur : loi 99-047. Encadré de datation : décret 04-567 signé le
   8 décembre 2004, publié au J.O. n°09 du 31 mars 2005 ; registre au 2004-12-08 (signature) → Q5.
   Signaler les anomalies imprimées (titre courant « 20 Janvier 2002 » ; classe 5 « Plus de
   1.500.000 F CFA ») en note, d'après CS.
2. **Vue d'ensemble** — tableau des ruptures (1999 ; 2018), points : (i) adhésion volontaire, charge
   intégrale de l'assuré ; (ii) assiette forfaitaire par classe de revenu trimestriel ; (iii) le RAMU
   n'a pas de taux publié, les derniers taux publiés restant ceux du décret 10-578 (CS, étape RAMU).
3. **La mise en place** — antécédent : régime INPS réservé aux salariés (loi 99-041 par visas) ; loi
   99-047, art. 1er-2 (public, branches PF / maladie / AVID), art. 4 (renvoi au décret) ; décret 04-567.
   Contexte : non relevé (Q6).
4. **Comment se calcule la cotisation volontaire** — cotisation trimestrielle = assiette forfaitaire
   de la classe × 19 % (8 + 2 + 9). Cinq classes, assiettes de 125 000 à 1 000 000 FCFA par trimestre
   (CS, art. 9) : **les assiettes intermédiaires ne sont pas au registre** (LACUNE) ; pas de tableau
   brut de barème (convention) → figure F2 ci-dessous quand les données seront extraites. Après 2010 :
   AMO des volontaires 6,56 % (décret 10-578) ; **l'articulation avec les 2 % maladie de 2004 n'est
   pas dite par le matériau** : ne rien en déduire (Q9).
5. **Grandes réformes** — une seule pour le cœur après 1999 (2004 est une étape) : **pas de section
   réformes** ; tableau « loi fondatrice et principales étapes » (99-047 → 04-567 → 10-578).
6. **L'état du droit au 1^er^ décembre 2026** — bloc engendré ; population couverte : non documentée.
7. **Le régime d'assurance maladie universelle** — section secondaire : loi 2018-074 (art. 40-41 ;
   publiée au J.O. n°32 du 11 décembre 2020, près de deux ans après sa date — fait du registre, à dire
   sans commentaire) ; décret 2022-0018 (art. 107 assiette et plancher SMIG, 121 deux parts et part
   ouvrière ≤ 50 %, 133 abrogation du décret 09-552). Constat + conséquence : aucun décret de taux
   identifié ; le décret 10-578 n'est pas abrogé nommément. Ancre `<!-- RECHERCHE ramu-taux -->`.
8. **Base législative**.

**Premier plan / replié** : premier plan = formule, figure F2, tableau des étapes ; replié = registre
« Les cotisations des non-salariés et l'assurance maladie universelle : les textes, date par date ».

**Figures** :
- **F2 — cotisation trimestrielle de l'assuré volontaire par classe de revenu, 2004** (escalier,
  FCFA courants et FCFA constants de la dernière année de `ml-ipc.csv`, montant individuel →
  monnaie constante). État : **après travail de données** — extraire de l'art. 9 du décret 04-567
  (J.O. n°09/2005, p. 329) les cinq assiettes en `figdata/` ; la classe 5 portée telle qu'imprimée,
  avec la note d'anomalie. Aucune réforme à marquer (un seul barème).

---

## 4. Chapitre « Les cotisations — les agents publics »

C'est le chapitre le mieux documenté : trois à quatre ruptures lues, il prend le plan type complet.

### 4.1 Classement

| Texte | Article lu | Classement |
|---|---|---|
| Ordonnance n°79-7/CMLN du 18 janvier 1979 *[sans clé]* | **non lue** (visa du décret 2017-1001) | antécédent, ligne signalée, sans rupture |
| Arrêtés de détachement de 2004 (J.O. n°08/2007, p. 288) et n°2013-4703 (J.O. n°29/2014, p. 1146) *[sans clé]* | art. 2 | **attestation** du taux en vigueur (12 % = 4 % retenue + 8 % employeur), **ni rupture ni étape** : ils ne fixent rien |
| Loi n°10-029 du 12 juillet 2010 (CRM → CMSS) | **non lue** ; dans la `nature` CS seulement | hors registre, signalée (Q4) |
| Décret 10-578 (`mali2010dec578`) | art. 3-7 | **rupture** pour ce public : nouvelle cotisation maladie (agent 3,06 % ; État ou collectivité 4,48 % ; pensionnés et veuves 0,75 %) — racontée au chapitre privé, rappelée ici |
| Loi n°2017-020 du 12 juin 2017 (`mali2017loi020`) | art. 8-10 | **rupture** : nouveau dispositif (branche AT/MP des fonctionnaires, militaires, parlementaires) |
| Décret n°2017-1001 du 20 décembre 2017 *[sans clé]* | art. 22-23 | **étape** (taux 1,5 %, assiette brute hors allocations familiales) |
| Loi n°2018-053 du 11 juillet 2018 (`mali2018loi053`) | art. 5, 6, 41 | **rupture** : nouveau Code des pensions ; nouvelle notion (« abondement » de l'État) |
| Décret n°2018-0707 du 4 septembre 2018 (`mali2018dec0707`) | art. 2, 3, 7, 9 | **étape** (4 % + 13 % ; parlementaires 12 % + 16 % ; effet 2019-01-01) |
| Décret n°2021-0768 du 3 novembre 2021 *[sans clé]* | art. 7, 10-13 | **rupture** (nouveau dispositif : retraite complémentaire par capitalisation, 1 % obligatoire à la charge de l'assuré) — *autre lecture* : **étape** du Code de 2018, dont il est le décret d'application |
| Loi 2018-053, art. 26 ; décret 2016-0415 art. 31-32 | — | hors sujet ici (allocations familiales) → chapitre PF |

**Ruptures retenues : quatre** (AMO 2010 pour ce public ; AT/MP 2017 ; Code des pensions 2018/2019 ;
complémentaire 2021), dans la borne trois à six.

### 4.2 Frontière

**Cœur** : la cotisation de pension (retenue de l'agent + part de l'État employeur), sous la CRM puis
la CMSS — sans elle pas de régime des fonctionnaires. **Secondaires** : (1) la branche AT/MP (cotisation
patronale seule, autre risque) ; (2) la retraite complémentaire (autre technique, la capitalisation,
autre payeur : l'assuré seul). L'AMO n'est pas une section ici : renvoi (§ 0, option a). Les
parlementaires ne sont pas un secondaire : ils sont un public du même Code, dans le tableau du calcul.

**Réforme qui crée un dispositif sans toucher le cœur** : la loi 2017-020 est une grande réforme
(règle « cas que le plan type ne règle pas seul ») ; la complémentaire de 2021, si elle est rupture,
aussi.

### 4.3 Sections

1. **Ouverture** — objet ; fondateur lisible : loi 2018-053 (`mali2018loi053`). Encadré de datation :
   effet du décret 2018-0707 au 1^er^ janvier 2019 (clause, art. 9 — conforme) ; décret 2017-1001 sans
   date d'effet, registre à la signature (2017-12-20), publication J.O. n°52 du 29 décembre 2017 → Q5 ;
   décret 2021-0768 : date d'effet de la complémentaire non lue.
2. **Vue d'ensemble** — tableau des quatre ruptures ; points : (i) la part de l'État passe de 8 % à
   13 % de la rémunération en 2019 pendant que la retenue reste à 4 % ; (ii) l'assiette s'élargit aux
   primes et indemnités (« rémunération brute, primes et indemnités comprises », décret 2018-0707) —
   *l'assiette du régime CRM n'est pas dite par les arrêtés : ne pas affirmer d'élargissement sans
   texte* (formulation à tenir : « l'assiette de 2019 comprend les primes ») ; (iii) trois cotisations
   nouvelles en cinq ans (2017, 2019, 2021). Figure F1.
3. **La mise en place : le régime de la Caisse des retraites du Mali** — antécédent : ordonnance
   79-7 (non lue) ; le taux de 12 % (4 + 8) **attesté** par les arrêtés de 2004 et 2013, « prévue par la
   réglementation en vigueur » — dire que c'est une attestation, pas le texte qui le fixe ; CRM devenue
   CMSS (loi 10-029, non lue). Contexte : non relevé (Q6). Renvoi au volume retraites pour les pensions.
4. **Comment se calcule** — tableau court (non replié) par public et par cotisation, à la date
   d'état : fonctionnaires et militaires 4 % + 13 % ; parlementaires 12 % + 16 % de l'indemnité ; AT/MP
   1,5 % employeur ; complémentaire 1 % assuré (+ part facultative non plafonnée) ; AMO 3,06 % / 4,48 %
   (renvoi). **Une colonne « assiette »** obligatoire : rémunération brute primes comprises (pensions ;
   complémentaire) ; brute hors allocations familiales (AT/MP) ; ensemble des rémunérations (AMO). Ne
   pas additionner les taux en un « taux global » (assiettes différentes ; r. 11b, pas de taux effectif
   maison).
5. **Les grandes réformes** — sous-sections datées, chacune avec avant → après, « Entre X et Y » :
   - **2010, l'assurance maladie** (rappel court, renvoi) ;
   - **2017, la branche accidents du travail et maladies professionnelles** : loi 2017-020 art. 8
     (« entièrement supportée par l'employeur »), art. 10 ; décret 2017-1001 art. 22-23 ; avant : rien
     de documenté pour ce risque → après : 1,5 % ;
   - **2018-2019, le Code des pensions** : loi 2018-053 art. 5 (abondement), 6, 41 ; décret 2018-0707 ;
     avant 4 + 8 (attesté) → après 4 + 13 ; parlementaires 12 + 16 (avant : non documenté) ;
   - **2021, la retraite complémentaire** : décret 2021-0768 art. 7, 10-13 ; ou bien, selon Q10, en
     section secondaire.
   Puis « **Le cœur a ses registres** » : chronologie repliée de la retenue et de la part employeur
   (2004 attesté, 2013 attesté, 2019 fixé).
6. **L'état du droit au 1^er^ décembre 2026** — bloc engendré ; population couverte : non documentée.
7. **Section secondaire : la branche AT/MP** — si la réforme 2017 n'est pas dans § 5 ; sinon renvoi.
   (Choisir une place, r. 17.)
8. **Section secondaire : la retraite complémentaire par capitalisation** — idem.
9. **Base législative**.

**Premier plan / replié** : premier plan = tableau du calcul, ruptures datées, F1 ; replié = registre
« Les cotisations des agents publics : les textes, date par date », où restent les deux arrêtés de
détachement (preuve du 4 + 8).

**Figures** :
- **F1 — taux de la retenue de l'agent et de la part de l'État pour la pension des fonctionnaires,
  2004-2026** (escalier ; taux → aucune conversion). Faisable depuis CS : 4 / 8 attesté (points en 2004
  et 2013, tracé en pointillé « attesté, non fixé »), 4 / 13 à partir du 2019-01-01 ; marques : 2017
  (AT/MP, en annotation, autre assiette), 2019, 2021. Éventuellement une seconde série fine pour les
  parlementaires (12 / 16 depuis 2019, rien avant). État : **faisable** (figdata à écrire depuis le
  registre, la cellule ne calcule rien).

---

## 5. Chapitre « Les prestations familiales »

### 5.1 Classement — **désaccord avec le registre**

PF marque `rupture: true` sur 2003, 2008 et 2015. Ce sont, par leurs intitulés, des **revalorisations
ou fixations de montant** : au sens de la convention, des **ajustements**, sauf l'élément nouveau de
2015. Proposition (revue humaine, Q11) :

| Texte | Article lu | Classement proposé | Registre |
|---|---|---|---|
| Loi 99-041 et textes antérieurs *[sans clé]* | **non lus** | fondateur, signalé, sans rupture | `a_reconstituer` |
| Loi n°98-044 du 3 août 1998 *[sans clé]* | art. 1er-2 | **rupture d'un dispositif secondaire** : nouveau public (fonctionnaires et militaires du programme de départ volontaire), effet 1997-01-01 | — |
| Loi n°99-011 (`mali1999loi011`) | art. 3 nouveau CGI | **hors sujet** (fiscal) ; une phrase au calcul, renvoi fiscalité | — |
| Décret n°03-110 du 20 mars 2003 *[sans clé]* | art. 1er-2 | **ajustement** (revalorisation, intitulé) ; *mais* seul texte donnant les quatre prestations | `rupture: true` |
| Loi 03-036 (`mali2003loi036`) | art. 145, 148, 154 s. | **étape** : maintien des allocations aux pensionnés et aux enfants d'assurés décédés — *autre lecture* : rupture (nouveau public) | — |
| Décret 04-567 *[sans clé]* | art. 20, 23-34 | **étape** de l'assurance volontaire (conditions pour les volontaires) | — |
| Décret n°08-530 (`mali2008dec530`) | art. 1er | **ajustement** (1 500 FCFA) ; champ incertain (visas fonctionnaires seuls) | `rupture: true` |
| Décret n°2015-0362 (`mali2015dec0362`) | art. 1er-2 | **ajustement** du montant **et** nouveau public (enfant vivant avec un handicap, 4 000 FCFA) → **rupture** possible ; champ public + INPS par les visas | `rupture: true` |
| Liste de projets de textes, J.O. n°22/2015, p. 848 | — | contexte (annonce du décret 2015) | — |
| Décret 2016-0415 art. 31-32 ; loi 2018-053 art. 26 *[sans clé pour 2016]* | — | **ajustements / renvois** (statuts qui renvoient au régime commun) | — |

Le cœur n'a **aucune loi fondatrice lue** : on est en deçà de trois ruptures ; le plan **n'invente pas**
de grande réforme. Tableau « loi fondatrice et principales étapes » avec la ligne fondatrice
« Code de prévoyance sociale (1999) et textes antérieurs — non publiés au corpus » et 3 à 5 étapes :
2003, 2004, 2008, 2015.

### 5.2 Frontière

**Cœur** : les allocations familiales mensuelles par enfant (montant fixé par décret), servies par
l'INPS et l'État employeur. **Secondaires** : (1) les prestations de maternité (prime de premier
établissement, allocations prénatale et de maternité — un autre risque, montants de 2003 seuls) ;
(2) les allocations des fonctionnaires partis volontairement (loi 98-044 — un public). Les conditions
des volontaires (décret 04-567) vont dans le calcul, **marquées comme propres aux volontaires** (« par
analogie seulement » pour le régime général, dit PF).

### 5.3 Sections

1. **Ouverture** — objet (allocations familiales et maternité) ; **corriger** la phrase actuelle
   « financées par les cotisations patronales » : le matériau ne le dit que pour les volontaires (8 %
   assuré, décret 04-567) ; pour le régime général, aucun taux de branche n'est lu (CS) → reformuler
   sans affirmer de financeur (Q12). Encadré de datation : 2003 et 2015 ont une clause d'effet (1^er^
   avril 2003 ; 1^er^ juillet 2015) ; 2008 aussi (1^er^ juillet 2008).
2. **Vue d'ensemble** — tableau des étapes (4 colonnes) ; points : (i) l'allocation passe de 1 000 FCFA
   (2003) à 1 500 (2008) puis 3 500 FCFA par enfant (2015) ; (ii) un montant majoré (4 000) pour
   l'enfant handicapé en 2015 ; (iii) depuis 2015, un même décret vaut pour l'État et l'INPS (visas) ;
   (iv) aucune revalorisation identifiée après 2015, sur un corpus lacunaire. Figure F3.
3. **La mise en place** — antécédent : régime INPS (non lu) ; 1997-1998, allocations des partants
   volontaires (renvoi section secondaire) ; 2003, premier barème lu des quatre prestations.
4. **À qui et combien** — conditions (volontaires, décret 04-567 : stage de deux trimestres ; enfant de
   plus d'un an et de moins de 14 ans, 18 ans en apprentissage, 21 ans en études ou infirmité ; dues le
   mois suivant le premier anniversaire ; liquidées par mois, payées par trimestre) ; maintien aux
   pensionnés (loi 03-036) ; aux pensions CMSS « s'ajoutent, le cas échéant » les allocations (loi
   2018-053 art. 26) ; traitement fiscal (loi 99-011, art. 3 nouveau : affranchies de l'ITS — renvoi).
   Montant = nombre d'enfants éligibles × montant unitaire (égalités datées).
5. **Tableau « loi fondatrice et principales étapes »** (pas de section réformes) ; « Entre 2003 et
   2008 » : dire que 1 000 FCFA n'est pas précisé « par enfant » (PF) ; « Entre 2008 et 2015 » : le champ
   du décret 08-530 ne vise que les fonctionnaires (visas).
6. **L'état du droit au 1^er^ décembre 2026** — bloc engendré, avec la mention que la continuité après
   2015 n'est pas établie (`<!-- RECHERCHE pf-apres-2015 -->`) ; population couverte : non documentée.
7. **Section secondaire : les prestations de maternité** — prime de premier établissement 9 155 FCFA ;
   prénatale 915 FCFA/mois sur neuf mois, en trois versements après trois examens (volontaires) ;
   maternité 915 FCFA/mois, en trois fractions (1/2, 1/4, 1/4) ; aucun montant après 2003.
8. **Section secondaire : les fonctionnaires partis volontairement** — loi 98-044 (effet 1997-01-01 ;
   enfants nés avant le départ ; exclusion des remboursés de leurs retenues pour pension).
9. **Base législative**.

**Premier plan / replié** : premier plan = F3, conditions, état du droit ; replié = registre
« Les prestations familiales : les textes, date par date » (bloc actuel), où restent les statuts de
2016 et la liste de projets de 2015.

**Figures** :
- **F3 — montant mensuel de l'allocation familiale par enfant, 2003-2026**, FCFA courants et FCFA
  constants de la dernière année publiée de `data/seriescache/ml-ipc.csv` (dernier point : 2024 ; indice
  base 2014), « valeurs calculées, non observées » ; montant individuel → monnaie constante. Marques :
  2003-04-01, 2008-07-01, 2015-07-01 ; série « enfant handicapé » (4 000) depuis 2015 ; segment
  2003-2008 annoté « par enfant non précisé », segment 2008-2015 annoté « décret visant les
  fonctionnaires » ; après 2015 en pointillé « continuité non établie ». État : **faisable** (figdata
  depuis PF + déflateur par le module unique du dépôt ; vérifier son nom au rédacteur).
- Pas de figure pour la maternité (un seul point daté).

---

## 6. Résumé des figures proposées

| Id | Chapitre | Grandeur / nature | Série | État |
|---|---|---|---|---|
| F0 | index | frise des étapes datées (aucune grandeur) | registres CS, PF | faisable |
| F1 | agents publics | taux de retenue et d'abondement (taux → rien) | CS | faisable |
| F2 | non-salariés | cotisation trimestrielle par classe (montant individuel → courant + constant) | décret 04-567 art. 9 + `ml-ipc.csv` | après extraction des cinq assiettes |
| F3 | prestations familiales | allocation mensuelle par enfant (montant individuel → courant + constant) | PF + `ml-ipc.csv` | faisable |
| — | index | « Ce que pèse » (agrégat → part des dépenses/recettes de l'État et du PIB) | aucune | **non faisable** (LACUNE) |

Pas de tableau brut de série ni de barème ; les tableaux courts (calcul des agents publics, étapes)
ne sont pas des séries.

---

## 7. Questions (au documentaliste, à la bibliographie, à l'humain)

- **Q1 (bibliographie)** : créer les clés manquantes (décrets 09-552, 04-567, 2022-0018, 2017-1001,
  2021-0768, 03-110, ord. 2020-015, arrêté 2024-4363, loi 98-044, loi 06-008, décret 2016-0415).
  Recommandation : avant rédaction, sinon le rédacteur cite par le registre seul.
- **Q2 (outillage)** : ancres `#r-` des étapes sans date ou de même année (CS : CRM ; deux étapes 2018
  — Code des pensions daté 2019, RAMU sans `date_effet`). Vérifier au scaffold.
- **Q3 (humain)** : domicile de l'AMO (§ 0) — options a / b / c ; recommandation (a).
- **Q4 (documentaliste)** : lois 96-004 (INPS) et 10-029 (CRM → CMSS) figurent dans des `nature` sans
  texte lu ; les retrouver ou les retirer de la prose.
- **Q5 (humain)** : convention de date des textes sans clause d'effet — le registre CS/PF retient la
  **signature** (décrets 10-578, 2017-1001, 04-567 ; sans doute ord. 2020-015 et arrêté 2024-4363) ; la
  convention du dépôt (plan patente § 0) retient la **publication**. Options : (a) aligner sur la
  publication (conforme au dépôt ; modifie les dates CS/PF) ; (b) garder la signature (cohérence avec
  le registre, contraire au dépôt). Recommandation : (a), par le documentaliste, avant rédaction.
- **Q6 (documentaliste)** : contexte des textes (exposés des motifs, communiqués du Conseil des
  ministres) : rien au matériau ; sans eux, « objet non relevé » au-delà de l'intitulé.
- **Q7 (humain)** : exemple chiffré au plancher SMIG (calcul prescrit par le droit, pas un taux effectif).
- **Q8 (humain)** : cœur du chapitre non-salariés (assurance volontaire ou RAMU).
- **Q9 (documentaliste)** : effet de l'AMO (6,56 %) sur la cotisation maladie de 2 % des volontaires.
- **Q10 (humain)** : retraite complémentaire 2021, rupture ou étape.
- **Q11 (humain)** : reclasser en ajustements les `rupture: true` de PF (2003, 2008 ; 2015 discuté).
- **Q12 (rédacteur / documentaliste)** : financement du régime général des PF (aucun taux de branche).

**Risques du plan** : le repli du registre pourrait cacher (i) que le 4 + 8 de la CRM n'est
qu'attesté — le dire au premier plan ; (ii) que les lois 03-036 et 06-008 ne contiennent aucun taux ;
(iii) le champ « fonctionnaires » du décret 08-530 — au premier plan dans F3.

---

## 8. LACUNES (faits manquants pour une rédaction complète)

Textes non trouvés (hors corpus) :
1. **Loi n°99-041 du 12 août 1999** (Code de prévoyance sociale) et son **décret de taux** : taux par
   branche du régime général (PF, AT/MP, AVID, maladie avant 2010), partage employeur / salarié,
   plafond éventuel (DC, Restes 1 ; CS ; backlog l. 198). Régime antérieur (loi 62-68 du 9 août 1962,
   arrêté 1157 de 1977…) connu seulement par une liste NATLEX hors dépôt (backlog l. 400-408) : **piste,
   non source**.
2. **Ordonnance n°79-7/CMLN** et texte réglementaire fixant 4 % + 8 % (CRM) ; assiette CRM (DC, Restes 2).
3. **Décret de taux RAMU** postérieur au décret 2022-0018 ; fascicules 2020-2026 absents (DC, Restes 3).
4. **Ordonnance n°1/PG-RM du 7 février 1961** (ONMO) : taux (DC, Restes 5).
5. **Lois 96-004 (INPS) et 10-029 (CMSS)** : non lues.
6. **Montants des prestations familiales avant avril 2003** ; prénatales, maternité et prime de premier
   établissement **après 2003** ; revalorisation après 2015 (PF, dernière étape).
7. Conditions d'attribution des PF du **régime général** (seules celles des volontaires sont lues).

Paramètres non datés ou mal datés :
8. Date d'effet du décret 10-578 (AMO), du décret 2017-1001 (AT/MP), de la complémentaire 2021
   (DC, Restes 4) ; et Q5 (signature ou publication).
9. Date d'origine du 4 + 8 de la CRM (seulement attesté en 2004 et 2013).
10. Assiettes des classes 2 à 4 de l'assurance volontaire (décret 04-567 art. 9 : lues au J.O. mais non
    reportées au registre) ; incohérence imprimée de la classe 5.

Données absentes du dépôt :
11. **Recettes de cotisations** (INPS, CMSS, organisme gestionnaire de l'AMO) et dépenses de
    prestations familiales : aucune série → pas de « Ce que pèse », pas de section rendement ni
    « Dans les comptes » (pas de D.61 dans les comptes nationaux en cache).
12. **Effectifs** : assurés, cotisants, allocataires, enfants bénéficiaires → « population couverte »
    non documentée dans les quatre états du droit.
13. Nom et texte de l'organisme gestionnaire de l'AMO (absent du matériau).
14. Écart modèle / loi signalé au backlog (l. 767-770 : taux INPS datés 1950 dans openfisca-mali, dont
    « retraite 3,6 % / 5,4 % » et « PF 8 % » pour le privé) : **aucun texte au dépôt ne porte ces taux
    pour les salariés** — ils ne doivent pas entrer dans la prose (r. 1-2).
