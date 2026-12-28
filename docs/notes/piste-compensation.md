# Piste : un volume « compensation » (subventions aux prix) pour le Mali — inventaire du 25/12/2026

Le plan du socle (`ppg_core/assets/plans/plan-thematique.yml`) prévoit un volume `compensation` (« compensation des
prix », partie « protection sociale et services publics »). Le guide malien n'en a pas ; le modèle openfisca-mali
n'a aucune variable de subvention. Inventaire des sources déjà locales (aucune lecture nouvelle sur le web).

## Ce qui existe (vérifié dans les fichiers locaux)

1. **Électricité (EDM-SA) : la pièce maîtresse.** PLF 2026, annexe « État Q : subventions à Énergie du Mali »
   (`mali/corpus/national-sources/plf-2026-mali.pdf`, p. 795-799) :
   - série 2015-2024 : production (GWh), **subvention annuelle** (Md FCFA : 42,0 ; 33,7 ; 34,0 ; 42,0 ; 75,0 ;
     30,0 ; 63,3 ; 45,0 ; 35,0 ; 60,0), résultat d'EDM avant et après subvention (−122 à −255 Md avant),
     coût moyen de production (102 à 168 F/kWh) contre prix moyen de vente (94 à 104 F/kWh) ;
   - 2024 : 40,72 F de subvention par kWh ; parts de **consommation** : tarif social 27,75 %, tarif normal 34,32 %,
     moyenne tension 37,93 % ; parts de la **subvention** : 39,58 %, 26,50 %, 33,92 % (correction du 25/12, p. 797), puis une analyse des subventions croisées entre tranches.
   - Grilles tarifaires au J.O. (index FTS, `"tarif social"` : 12 fascicules ; tableaux E1 « tarifs basse tension »
     avec tarif social à 4 tranches 0-50 / 51-100 / 101-200 / >200 kWh, p. ex. 59-91-91-105 F/kWh hors TVA) :
     mali-2004-107 (tarifs 2004), mali-2009-23, mali-2011-104, mali-2019-37 ; TVA à 0 % sur les 100 premiers kWh
     (déjà noté dans `depouillement-tva.md`).
2. **Carburants.** TIPP et « produits pétroliers » : 201 fascicules au FTS ; Office national des produits
   pétroliers (ONAP) : 71. La Cour suprême (rapport d'exécution LF 2023, corpus) cite parmi les mesures de 2023 des
   « subventions (carburant, engrais et semences) » et le filet social « Jigiseme Jiri ». Le PLF 2026 relie le prix
   des carburants à la TIPP (subvention implicite par moindre taxe). Pas encore de série chiffrée.
3. **Denrées : prix plafonds.** Mali-2022-11 : prix indicatifs plafonds de gros et de détail (riz brisure
   350 000 F/t, sucre local 23 000 F et importé 27 500 F le sac de 50 kg, huile, farine, pain, aliment bétail,
   ciment). Les exonérations de droits et de TVA sur les denrées (campagnes de soudure, ramadan) sont à rechercher.
4. **Engrais.** Le FTS `"subvention" AND "engrais"` (26 fascicules) renvoie surtout à des exonérations
   (intrants de projets, tarif douanier), pas encore au texte de la subvention des engrais (à trouver).
5. **Budget.** Rubrique « transferts et subventions » : exécution DGB 2023-2026 (corpus, trimestriel),
   PLF 2026 (454,1 Md en 2026, +11,5 %, « renforcement de la subvention à l'EDM »). Piège : dans les rapports de la
   Cour suprême, la ligne « Subventions » des dons projets (75 Md prévus en 2023) est une recette de dons, pas une
   dépense de compensation.

## Ce qu'on peut en faire

- **Chapitre « électricité »** : histoire des tarifs (tarif social et tranches, J.O. 2004 → 2019), TVA sur les
  100 premiers kWh, série officielle de la subvention à EDM 2015-2024 (figure : subvention, coût contre prix
  moyen), répartition par catégorie de clients (qui en profite). C'est faisable avec les seules sources locales.
- **Chapitre « carburants »** : TIPP et structure des prix (série à reconstituer : arrêtés de prix, ONAP), coût
  fiscal de la modération de la TIPP.
- **Chapitre « denrées et intrants »** : prix plafonds, exonérations temporaires, subvention des engrais (texte à
  trouver).
- **Modèle** : barème du tarif social dans openfisca-mali (consommation d'électricité → facture et subvention),
  pour l'incidence sur les ménages de l'EHCVM (dépenses d'électricité). Cela relève d'un chantier modèle distinct.

## Décision attendue

Ouvrir un volume `compensation` ? Voir le backlog (section « Décisions attendues »).
