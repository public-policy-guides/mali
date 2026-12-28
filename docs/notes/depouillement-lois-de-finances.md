# Dépouillement — chronologie des lois de finances du Mali, 1997-2026

Livrable : `data/lois-de-finances.csv` (76 lignes, une par loi attendue ou trouvée). Rejeu mécanique :
`uv run python scripts/verifier_lois_finances.py` (numéro de loi présent sur la page citée,
montants présents sur la page citée ou les 8 suivantes ; à défaut de numéro, exercice présent sur la
page) → 0 anomalie au 2026-12-02, puis au 2026-12-03 après OCR.
Méthode : `socle-socio-fiscal/docs/conventions/du-corpus-au-repere.md`, hors ligne strict (PDF
locaux `${POLICY_GUIDES_SOURCES}/mali/corpus/official-gazettes/` + `corpus_cache.db`), aucun accès web, aucun PDF modifié.

## Bilan

| | trouvées (`verifie`) | attendues non trouvées (`a_reconstituer`) |
|---|---|---|
| LFI | 30/30 (1997→2026, aucune année manquante) | 0 |
| LFR | 13 (1998, 1999, 2000, 2001, 2002, 2008, 2009, 2010, 2013, 2020, 2022, 2023, 2024) | 5 avec indice d'existence (2014, 2017, 2019, 2021, 2025) |
| Règlement | 17 (exercices 1997→2007, 2009, 2016→2019, 2023) | 11 (2008, 2010→2015, 2020→2022, 2024) |

`verifie` = numéro et date lus sur la page citée. Pour 27 des 60 lois `verifie`, la page citée est un **visa**
(décret de répartition, arrêté de virement…) et non la publication : le JO moissonné ne publie
pas la loi elle-même (colonnes `jo_numero`/`jo_date` vides). `jo_numero`/`jo_date` ne sont remplis
que si le fascicule cité publie le texte de la loi.

Aucun chiffre n'a été lu par OCR : toutes les pages citées ont une couche texte (pdftotext). Pour
les années 1998-2001 (indexées par OCR), les numéros ont été pris dans des visas ultérieurs à
couche texte (2002-2004) : la règle de vérification visuelle n'avait donc pas lieu de s'appliquer.

## Montants (recettes/dépenses totales)

Renseignés seulement quand le texte les donne en clair :
- **LFI** : 8 sur 30 (1997, 2009, 2019, 2021, 2022, 2024, 2025, 2026). Ailleurs : loi non publiée
  dans le corpus, ou publiée **par extrait** sans les articles d'équilibre (LFI 2010, LFI 2023).
- **LFR** : 5 (2008, 2023, 2024 complets ; 2020 et 2022 recettes seules, extrait).
- **Règlement** : 17 sur 17 trouvées → c'est la seule série d'exécution exploitable, avec trous.

Périmètres (indiqués dans `note`) :
- Ancien format (loi 96-060) : LFI = total des ressources tous budgets / plafond des crédits
  (déficit recalculé cohérent : 2008 LFR, 2009). Règlement = « montant définitif des recettes »
  (art. 2) / **ordonnancements** (art. 3 ; dotations et engagements en note). Les recettes
  **incluent les ressources extérieures du BSI, prêts compris** (1997 : 258,4 Md produits ordinaires
  + 139,6 Md prêts et subventions = 398,1 Md).
- Format LOLF 2013-028 (LFI dès 2019 dans le corpus ; règlements 2018, 2019, 2023) : « recettes
  et dépenses budgétaires » tous budgets (art. 16), **hors ressources de trésorerie** (emprunts).
  → **rupture de série** : ne pas chaîner les deux formats sans retraitement.

## Requêtes et passes

1. FTS : `MATCH '"loi de finances pour" OR "portant loi de finances"'` (≈ 190 fascicules),
   `"loi de finances rectificative"` (5 hits, aucun titre de loi : au Mali la LFR s'intitule
   « portant modification de la loi n°… portant loi de finances »), `"loi de reglement"`.
2. Extraction de toutes les pages (pdftotext `-raw`, ou `ocr/<clé>.txt`) puis expressions
   régulières sur texte normalisé :
   - `<n°> du <date> portant loi de finances pour l'exercice <AAAA>` → table numéro × exercice ;
   - `modification de la loi|l'ordonnance <n°> … portant loi de finances` → LFR ;
   - `règlement (général|définitif) du budget d'Etat` + `montant définitif des recettes|dépenses` ;
   - `<n°> du <date>, modifiée, portant loi de finances` et `modifiée par la loi n°` → indices de LFR ;
   - en-têtes « a délibéré et adopté » → pages de publication effective.
3. Lecture des pages en `pdftotext -layout -f N -l N` pour les articles d'équilibre.

## Fascicules lus (publication effective)

mali-1997-01 p.20-23 (LFI 1997) · mali-2007-07 p.2-34 (9 lois de règlement 1996-2004, toutes du
29/01/2007) · mali-2009-05 p.10-11 (LFR 2008, LFI 2009) · mali-2009-34 p.5-13 (règlements 2005, 2006) ·
mali-2010-03 p.6-7 (LFR 2009, LFI 2010, extraits) · mali-2011-06 p.2-6 (règlement 2007) · mali-2013-03
p.3-9 (règlement 2009) · mali-2018-47 p.4-12 (LFI 2019) · mali-2020-22 p.2-4 (ord. 2020-001) ·
mali-2020-35 p.2-8 (ord. 2020-013, LFI 2021) · mali-2021-40 p.7-12 (LFI 2022) · mali-2022-22 p.8-11
(règlements 2016, 2017) · mali-2022-36 p.5-6 (LFR 2022) · mali-2022-39 p.2-11 (LFI 2023 extrait,
règlement 2018) · mali-2023-23 p.15-19 (LFR 2023) · mali-2023-34 p.3-10 (règlement 2019) · mali-2023-37
p.5-11 (LFI 2024) · mali-2024-15 p.2-4 (LFR 2024) · mali-2024-30 p.13-19 (LFI 2025) · mali-2025-33
p.4-9 (LFI 2026) · mali-2026-14 p.3-12 (règlement 2023).

Hors champ mais trouvés : lois de règlement 1993, 1994, 1995 (n°00-003, 00-004, 00-005 du 29/05/2000,
mali-2000-20, **OCR — chiffres non vérifiés visuellement, non repris**) et 1996 (n°07-002, mali-2007-07 p.2).

## Surprises

- **Publication très incomplète** : de 1998 à 2008, aucune LFI ni LFR n'est publiée dans les
  fascicules moissonnés ; de 2011 à 2018 non plus (sauf ratification de l'ordonnance LFI 2014).
  La chronologie repose alors sur les visas.
- **Publication par extrait** : LFI 2010 (saute de l'art. 4 à l'art. 14), LFI 2023 (art. 1-3 puis
  41-49), LFR 2009, 2020, 2022 (seuls certains articles « nouveaux » imprimés).
- **Règlements tardifs et groupés** : 9 exercices (1996-2004) réglés le même jour (29/01/2007),
  2016 et 2017 réglés en 2022 ; 2020-2022 encore en projet en août 2025.
- **LFI par ordonnance** : 2014 (ord. 2013-021, transition 2013) et 2021 (ord. 2020-013/PT-RM) ;
  LFR 2020 par ordonnance du CNSP (2020-001/P-CNSP, 04/09/2020, ratifiée par loi 2021-007).
- **LFI 1998 promulguée le 3 février 1998**, en cours d'exercice.
- **JO antidatés** : le JO n°47 « du 10/12/2018 » publie la loi du 21/12/2018 ; le JO n°33 « du
  16/12/2025 » publie la loi du 18/12/2025. La LFI 2019 est republiée au JO n°32 du 11/12/2020.
- Coquilles relevées : « budget d'Etat 1977 » (règlement 1997), « 04-057 » (pour 04-067),
  « 08-774 » (pour 08-051), « 2021-051 » (pour 2022-051) ; LFI 2011 datée 30/12/2010 (visa du décret
  de répartition) ou 17/12/2010 (arrêtés de virement) — divergence non résolue.
- Recettes « rectifiées 2020 » : 2 107,6 Md dans l'ord. 2020-001, 2 145,6 Md dans la LFI 2021
  (écart sur les comptes spéciaux) — seconde rectification possible, non trouvée.

## Impasses et reports (à verser au backlog)

- ~~19 fascicules 2010 sans couche texte et 14 autres~~ : **fait** (OCR 2026-12-03, voir complément) ;
  piste close sans résultat pour le règlement 2008.
- 2001 n°31-36 au statut `telecharge` alors qu'ils ont un OCR et une entrée FTS : statut à corriger
  (libellé seul, le texte est cherchable).
- mali-2024-32 : fichier vide sur sgg-mali.ml (HEAD 200, 0 octet ; téléchargement ciblé refusé
  « contenu non-PDF » le 2026-12-03) → seul numéro du champ non lisible.
- LFR 2014, 2017, 2019, 2021, 2025 : existence attestée (projet en session extraordinaire ou
  colonne « rectifiées »), texte et numéro introuvables.
- Lois de règlement 2008, 2010-2015, 2020-2022, 2024 : non trouvées.
- Montants des LFI non publiées (1998-2008, 2011-2018, 2020, 2023) : à reconstituer depuis une
  autre source (lois de finances du MEF/DGB, hors JO) — hors du périmètre hors ligne.
- Série d'exécution : rupture de périmètre entre format 96-060 et LOLF 2013 à traiter avant tout
  usage en série.

## Complément — après OCR des 33 fascicules sans texte (2026-12-03, contrôle du soir)
**État de l'OCR (vérifié dans `corpus_cache.db` et `ocr/`)** : les 33 fascicules (1997 n°21-24 ; 2005 n°9 ;
2006 n°8, 9, 11, 12, 17, 21 ; 2009 n°52 ; **2010 n°6, 10, 15-31, soit 19** ; 2012 n°5-6) sont au statut
`indexe_ocr`, avec `ocr/<clé>.txt` complet (40 pages chacun = 40 pages du PDF, aucune page vide hors
1 page de 2009-52) et une entrée FTS. Aucun fascicule ne reste illisible. PDF intacts.

**Relecture** (regex sur l'OCR, accents normalisés, césures recollées) : les 19 fascicules 2010 couvrent
le 05/02 → 30/07/2010 et ne contiennent **aucune** mention de loi de finances ; les autres n'apportent
que des visas de LFI déjà `verifie` (en mali-2006-09 : 02-082 pour 2003 p.22 et 31, 01-112 pour 2002
p.24, 03-035 pour 2004 p.29 ; 04-067 pour 2005, imprimé « Décret N°04-067 », en mali-2006-08 p.10).
- **Règlement 2008** : non publié dans le corpus → reste `a_reconstituer`.
- **LFR 2010 (n°10-059) et LFI 2011 (n°10-060)** : déjà `verifie` par visa (mali-2011-04 p.5) ; leur
  publication serait postérieure à juillet 2010 (lois du 30/12/2010), hors des 19 fascicules océrisés.
  La divergence de date de la LFI 2011 (30/12 vs 17/12/2010) reste non résolue.

**Indices nouveaux** (passe regex complète sur tout le FTS, `règlement … budget d'Etat 20xx` /
`loi de règlement 20xx`, pages relues en pdftotext) : inscription du **projet** de loi de règlement en
session extraordinaire, versée au CSV (fascicule + page, statut inchangé `a_reconstituer`) :
2010 → mali-2012-01 p.23 (décret 2011-819 du 16/12/2011, session du 19/12/2011 ; le même ordre du
jour porte le règlement 2009, publié ensuite en mali-2013-03) ; 2011 → mali-2014-10 p.8 (décret
2014-0116 du 25/02/2014) ; 2012 → mali-2014-05 p.13 (décret 2014-0029 du 17/01/2014) ; 2014 →
mali-2015-56 p.39 (décret 2015-0857 du 28/12/2015). Aucune loi de règlement adoptée 2008, 2010-2015
n'apparaît (ni titre, ni visa).

`scripts/verifier_lois_finances.py` contrôle désormais aussi les lignes sans numéro : l'exercice doit
figurer sur la page citée. Rejeu : **76 lignes, 0 anomalie** ; golden identique, `ppg-acceptance` OK.
Bilan inchangé (60 `verifie`, 16 `a_reconstituer`).
