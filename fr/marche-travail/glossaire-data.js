// ppg-optimize v1 : glossaire des infobulles, externalisé (un téléchargement, mis en cache).
// Le JSON entre les bornes est identique, octet pour octet, au bloc inline retiré des pages.
// >>> glossaire-json
const SOCLE_GLOSSAIRE =
{
  "impot-traitements-salaires": {
    "terme": "Impôt sur les traitements et salaires",
    "definition": "Impôt malien sur les revenus du travail salarié (traitements, indemnités, primes, pensions), retenu à la source par l'employeur et liquidé selon un barème progressif par tranches de revenu annuel imposable, après déductions et réduction pour charge de famille."
  },
  "impot-capitation": {
    "terme": "Impôt de capitation",
    "definition": "Impôt direct forfaitaire par tête, pilier de la fiscalité coloniale française en Afrique occidentale. Longtemps régressif, il a précédé la généralisation des impôts assis sur le revenu et n'a reculé qu'avec eux."
  },
  "impot-cedulaire": {
    "terme": "Impôt cédulaire",
    "definition": "Impôt frappant séparément chaque catégorie (cédule) de revenu — traitements et salaires, revenus fonciers, revenus de valeurs mobilières, bénéfices. L'imposition malienne des revenus garde cette structure par cédules, dont l'impôt sur les traitements et salaires."
  },
  "aof": {
    "terme": "Afrique occidentale française",
    "definition": "Fédération de colonies françaises (1895-1958) dont le Soudan français — futur Mali — faisait partie. Le cadre fiscal du Mali avant 1960 s'y rattache."
  },
  "soudan-francais": {
    "terme": "Soudan français",
    "definition": "Nom colonial du territoire devenu la République du Mali en 1960. Sa fiscalité directe relevait du cadre de l'Afrique occidentale française (capitation, impôts cédulaires)."
  },
  "annee-de-base": {
    "terme": "Année de base",
    "definition": "Année de référence des comptes nationaux : les prix de cette année servent à mesurer le PIB en volume et la structure de l'économie y est figée. Au Mali, elle est passée de 1987 à 1997, puis à 2015. Elle est périodiquement actualisée."
  },
  "rebasing": {
    "terme": "Changement de base",
    "definition": "Rénovation des comptes nationaux qui actualise l'année de base (et parfois le système comptable). Au Mali, le passage à la base 2015 (SCN 2008) a relevé le PIB de +18,9 %. Un changement de base crée une rupture dans les séries."
  },
  "scn": {
    "terme": "Système de comptabilité nationale",
    "definition": "Cadre international normalisant la mesure du PIB et des agrégats. Le Mali est passé du SCN 1968 (base 1987) au SCN 1993 (base 1997), puis au SCN 2008 (base 2015)."
  },
  "tva": {
    "terme": "Taxe sur la valeur ajoutée",
    "definition": "Impôt général sur la consommation, assis sur la valeur ajoutée à chaque stade et supporté in fine par le consommateur. Au Mali : taux normal de 18 %, taux réduit de 5 % sur une liste limitative de biens et services (article 229 du Code général des impôts)."
  },
  "taux-reduit": {
    "terme": "Taux réduit (TVA)",
    "definition": "Taux de TVA inférieur au taux normal, appliqué à certains biens ou services. Au Mali, 5 % sur une liste limitative : matériel informatique, équipements d'énergie solaire, éolienne et de bioénergie, matériel agricole, prestations d'hôtels, restaurants et voyagistes agréés."
  },
  "tarif-exterieur-commun": {
    "terme": "Tarif extérieur commun",
    "definition": "Droit de douane uniforme appliqué par les États d'une union douanière aux importations hors zone. Le TEC de la CEDEAO, en vigueur au Mali depuis 2015, comporte cinq bandes : 0 %, 5 %, 10 %, 20 %, 35 %."
  },
  "prelevements-communautaires": {
    "terme": "Prélèvements communautaires",
    "definition": "Prélèvements additionnels aux droits de douane finançant les institutions régionales : redevance statistique, prélèvement communautaire de solidarité (UEMOA), prélèvement communautaire (CEDEAO), et depuis 2025 prélèvement confédéral de solidarité de l'AES."
  },
  "tofe": {
    "terme": "Tableau des opérations financières de l'État",
    "definition": "Présentation synthétique des recettes, des dépenses et du financement de l'État selon les normes des finances publiques. Au Mali, il est diffusé par la BCEAO (base EDEN) et sert de cadre comptable pour situer chaque impôt dans les recettes publiques."
  },
  "prelevements-obligatoires": {
    "terme": "Prélèvements obligatoires",
    "definition": "Ensemble des impôts, taxes et cotisations sociales effectivement versés aux administrations publiques, sans contrepartie directe. Dans le plan comptes nationaux, ils réunissent les catégories « recette fiscale » et « cotisation »."
  },
  "pression-fiscale": {
    "terme": "Pression fiscale",
    "definition": "Rapport entre les recettes fiscales (ou les prélèvements obligatoires) et le produit intérieur brut, exprimé en pourcentage. Il mesure le poids du prélèvement public dans l'économie ; un ratio incluant les dons en constitue un majorant."
  },
  "quotient-familial": {
    "terme": "Réduction pour charge de famille",
    "definition": "Mécanisme qui module l'impôt sur les traitements et salaires selon la composition du foyer : au Mali, une réduction de 10 % pour le contribuable marié et de 2,5 % par enfant à charge (jusqu'au dixième), appliquée à l'impôt brut issu du barème."
  }
}
;
// <<< glossaire-json
(function () {
  if (document.getElementById("glossaire-infobulles")) return;
  const bloc = document.createElement("script");
  bloc.type = "application/json";
  bloc.id = "glossaire-infobulles";
  bloc.textContent = JSON.stringify(SOCLE_GLOSSAIRE);
  document.head.appendChild(bloc);
})();
