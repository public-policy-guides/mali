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
    "definition": "Impôt général sur la consommation, assis sur la valeur ajoutée à chaque stade et supporté in fine par le consommateur. Au Mali : taux normal de 18 % depuis 1999, taux réduit de 5 % depuis 2012 sur une liste limitative de biens et services (article 229 du Code général des impôts)."
  },
  "taux-reduit": {
    "terme": "Taux réduit (TVA)",
    "definition": "Taux de TVA inférieur au taux normal, appliqué à certains biens ou services. Au Mali, 5 % depuis la loi de finances pour 2012, sur une liste limitative (étendue en 2022) : matériel informatique, équipements d'énergie solaire, éolienne et de bioénergie, matériel agricole, prestations d'hôtels, restaurants et voyagistes agréés."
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
  },
  "tarif-social": {
    "terme": "Tarif social de l'électricité",
    "definition": "Grille de prix du kilowattheure à tranches de consommation, appliquée en basse tension à tout abonné équipé d'un compteur 2 fils de 5 ampères, sans condition de revenu ; ses premières tranches sont les moins chères du barème."
  },
  "subvention-croisee": {
    "terme": "Subvention croisée",
    "definition": "Transfert entre catégories d'abonnés d'un même service : une catégorie paie un prix supérieur à la part du coût qui lui revient et finance ainsi le prix réduit d'une autre. À EDM-SA, l'annexe de la loi de finances nomme ainsi la part que le tarif social reçoit du tarif normal et de la moyenne tension."
  },
  "prix-plafond": {
    "terme": "Prix plafond",
    "definition": "Prix maximal auquel un bien ou un service peut être vendu. Pour l'électricité, les tarifs réglementés sont des prix plafonds calculés sur les coûts prévisionnels du service ; pour les denrées de base, des arrêtés fixent des prix indicatifs plafonds de gros et de détail."
  },
  "perequation-tarifaire": {
    "terme": "Péréquation tarifaire",
    "definition": "Application d'un même tarif sur tout le périmètre concédé, quel que soit le coût local de desserte."
  },
  "concession": {
    "terme": "Concession (contrat de concession d'EDM-SA)",
    "definition": "Contrat du 21 novembre 2000, approuvé par le décret n°00-580/P-RM, par lequel l'État, maître d'ouvrage du service public de l'électricité, en confie l'exploitation à EDM-SA ; son article 54 prévoit la compensation d'une hausse de tarifs refusée."
  },
  "cree": {
    "terme": "Commission de régulation de l'électricité et de l'eau",
    "definition": "Autorité de régulation instituée par l'ordonnance n°00-021/P-RM du 15 mars 2000 : elle approuve les grilles tarifaires, veille à l'équilibre du secteur et défend les usagers."
  },
  "basse-moyenne-tension": {
    "terme": "Basse tension et moyenne tension",
    "definition": "Deux niveaux de raccordement au réseau, à grilles tarifaires distinctes : la basse tension, pour les ménages et petits abonnés (tarifs social et normal), la moyenne tension, pour les industriels et assimilés. La moyenne tension va de 1 kV à 33 kV inclus ; la basse tension comprend les tensions inférieures à 1 kV (décret n°02-107/P-RM du 5 mars 2002, art. 2)."
  },
  "compteur-prepaye": {
    "terme": "Compteur prépayé",
    "definition": "Compteur à prépaiement, sur lequel l'abonné règle l'énergie d'avance ; la grille tarifaire du 1er juillet 2014 lui consacre un « tarif basse tension – prépaiement » (directive n°14-001/C-CREE, tableau E1)."
  },
  "subvention-exploitation": {
    "terme": "Subvention d'exploitation",
    "definition": "Somme versée par l'État à l'opérateur pour combler l'écart entre le coût du service et les tarifs réglementés ; à EDM-SA, elle est fixée dans les directives de la CREE et inscrite à l'état Q de la loi de finances."
  },
  "tipp": {
    "terme": "Taxe intérieure sur les produits pétroliers",
    "definition": "Taxe spécifique sur les produits pétroliers mis à la consommation, instituée par la loi n°01-064 du 9 juillet 2001 ; ses taux, en F CFA par kilo net, sont fixés par arrêté du ministre chargé des Finances."
  },
  "fait-generateur": {
    "terme": "Fait générateur",
    "definition": "Événement qui rend un impôt exigible ; pour la taxe intérieure sur les produits pétroliers, la mise à la consommation ou la livraison des produits."
  },
  "axe-approvisionnement": {
    "terme": "Axe d'approvisionnement",
    "definition": "Dépôt ou port d'où un produit pétrolier est acheminé vers le Mali (Dakar, Abidjan, Lomé, Cotonou en 2003), selon lequel varie le taux de la taxe intérieure."
  },
  "droiture": {
    "terme": "Livraison en droiture",
    "definition": "Produit pétrolier livré directement de son origine, sans passer par un dépôt, par opposition au produit enlevé en sortie de dépôt ; l'arrêté de 2003 lui applique des taux distincts."
  },
  "valeurs-mercuriales": {
    "terme": "Valeurs mercuriales",
    "definition": "Valeurs de référence fixées par arrêté ministériel, sur lesquelles sont assis les droits à l'importation ; celles de 2000 portent sur les hydrocarbures, par produit et par axe."
  },
  "onap-omap": {
    "terme": "Office national puis Office malien des produits pétroliers",
    "definition": "Opérateur public des produits pétroliers : l'ONAP, créé par la loi n°92-009 du 27 août 1992, est abrogé par la loi n°2022-053 du 22 décembre 2022, qui crée l'OMAP, établissement public chargé de la commercialisation, du stock national de sécurité et de la structure de prix."
  },
  "prix-de-cession": {
    "terme": "Prix de cession des engrais",
    "definition": "Prix auquel les producteurs achètent l'engrais subventionné, annoncé pour chaque campagne agricole et inférieur au prix du marché."
  },
  "patente": {
    "terme": "Contribution des patentes",
    "definition": "Impôt annuel et personnel dû par toute personne exerçant au Mali un commerce, une industrie ou une profession, composé d'un droit fixe tiré d'un tarif et d'un droit proportionnel à la valeur locative des locaux. Son produit revient aux collectivités territoriales."
  },
  "droit-fixe": {
    "terme": "Droit fixe",
    "definition": "Part de la patente lue dans un tarif, selon l'activité, le chiffre d'affaires et la zone d'exercice ; elle ne dépend pas des locaux occupés."
  },
  "droit-proportionnel": {
    "terme": "Droit proportionnel",
    "definition": "Part de la patente égale à 10 % de la valeur locative des locaux professionnels, sans pouvoir être inférieure au quart du droit fixe."
  },
  "valeur-locative": {
    "terme": "Valeur locative",
    "definition": "Loyer annuel que l'on tirerait d'un local professionnel, qui sert d'assiette au droit proportionnel de la patente ; à défaut d'appréciation par le loyer, elle est fixée à 5 % de la valeur d'acquisition."
  },
  "classe-exceptionnelle": {
    "terme": "Classe exceptionnelle (patente)",
    "definition": "Classe la plus élevée du tableau A du tarif des patentes, réservée aux plus gros chiffres d'affaires et à certaines activités (banques, assurances, hôtels de quatre étoiles, loto) ; son droit fixe va de 300 000 F à 1 000 000 F selon la zone et le chiffre d'affaires."
  },
  "zone-tarif": {
    "terme": "Zone (tarif des patentes)",
    "definition": "Découpage du territoire utilisé par le tarif : la 1re zone est le District de Bamako, la 2e les chefs-lieux de région, la 3e les autres localités. Le droit fixe baisse de la 1re à la 3e zone."
  },
  "licence": {
    "terme": "Licence",
    "definition": "Droit annuel dû par ceux qui vendent des boissons alcooliques ou fermentées. Elle est indépendante de la patente, et les assujettis à l'impôt synthétique en sont exemptés."
  },
  "impot-synthetique": {
    "terme": "Impôt synthétique",
    "definition": "Régime forfaitaire des exploitants individuels dont le chiffre d'affaires annuel hors taxes ne dépasse pas 30 millions de francs CFA : une somme fixée par un tarif, payée avant le 31 mars, remplace la patente et les autres impôts de l'activité."
  },
  "effet-liberatoire": {
    "terme": "Effet libératoire",
    "definition": "Propriété du forfait de l'impôt synthétique : son paiement libère l'exploitant des impôts et taxes des titres I et II du Code général des impôts pour l'activité visée."
  },
  "vignette": {
    "terme": "Vignette (impôt synthétique)",
    "definition": "Reçu et timbre adhésif délivrés par les receveurs contre le paiement du forfait de l'impôt synthétique, qui constatent la perception."
  },
  "reel-simplifie": {
    "terme": "Réel simplifié",
    "definition": "Régime d'imposition des bénéfices créé en 2005 pour les exploitants individuels situés entre l'impôt synthétique et le réel normal ; on y entre sur option, au taux de 35 %."
  },
  "taxe-de-voirie": {
    "terme": "Taxe de voirie",
    "definition": "Taxe locale due par les assujettis à la patente, au plus 5 % de la patente ou un forfait par famille (3 000 F en 2026), qui revient aux collectivités."
  },
  "collectivites-territoriales": {
    "terme": "Collectivités territoriales",
    "definition": "Communes, cercles, régions et District de Bamako, qui disposent de budgets et de ressources fiscales propres ; la patente leur est affectée depuis 1997."
  },
  "smig": {
    "terme": "Salaire minimum interprofessionnel garanti",
    "definition": "Plancher légal de rémunération des salariés, fixé par décret sous forme d'un taux horaire et d'un taux mensuel. Depuis 2004, il est le même pour les secteurs agricole et non agricole."
  },
  "smag": {
    "terme": "Salaire minimum agricole garanti",
    "definition": "Salaire minimum propre à l'agriculture, distinct du salaire minimum des secteurs non agricoles jusqu'en 2004. Le décret n°04-253/P-RM l'a remplacé par un minimum unique."
  },
  "assurance-maladie-obligatoire": {
    "terme": "Assurance maladie obligatoire",
    "definition": "Régime d'assurance maladie institué par la loi n°09-015 du 26 juin 2009, commun aux salariés et aux agents publics et financé par une cotisation assise sur leurs rémunérations."
  },
  "ramu": {
    "terme": "Régime d'assurance maladie universelle",
    "definition": "Régime institué par la loi n°2018-074 du 31 décembre 2018, destiné à couvrir contre la maladie l'ensemble de la population. Aucun taux de cotisation n'est publié dans les textes identifiés."
  },
  "inps": {
    "terme": "Institut national de prévoyance sociale",
    "definition": "Organisme qui gère le régime général de prévoyance sociale des salariés relevant du Code du travail : pensions, prestations familiales, accidents du travail. Il sert aussi les assurés volontaires."
  },
  "cmss": {
    "terme": "Caisse malienne de sécurité sociale",
    "definition": "Établissement public national à caractère administratif créé par la loi n°10-029 du 12 juillet 2010, chargé de la gestion des régimes de pensions des fonctionnaires, des militaires et des députés. Elle reçoit le patrimoine de la Caisse des retraites du Mali, dont la loi de création est abrogée ; le Code des pensions de 2018 lui confie la gestion des régimes des fonctionnaires, des militaires et des parlementaires (art. 2)."
  },
  "crm": {
    "terme": "Caisse des retraites du Mali",
    "definition": "Caisse des pensions des agents publics, créée par la loi n°93-013 du 11 février 1993, que la loi n°10-029 du 12 juillet 2010 abroge en créant la Caisse malienne de sécurité sociale, qui reçoit son patrimoine. Le Code des pensions de 2018 abroge les ordonnances de 1971 et de 1979 qui fixaient le régime des pensions (art. 143)."
  },
  "cotisation-sociale": {
    "terme": "Cotisation sociale",
    "definition": "Prélèvement assis sur les rémunérations, dont l'employeur est débiteur pour la totalité et qu'il retient à la source sur la part du salarié ; il finance les prestations d'un régime : allocations familiales, soins, pensions, réparation des accidents du travail."
  },
  "assiette": {
    "terme": "Assiette de cotisation",
    "definition": "Base sur laquelle s'applique le taux de cotisation. Elle diffère selon la branche : rémunération brute mensuelle hors allocations familiales pour les accidents du travail (décret n°2017-1001, art. 23) ; ensemble des rémunérations, y compris indemnités et primes, pension ou revenu forfaitaire pour l'assurance maladie (loi n°09-015, art. 44)."
  },
  "liquidation": {
    "terme": "Liquidation de la pension",
    "definition": "Opération par laquelle les droits à pension de l'assuré sont arrêtés, à sa demande. L'âge de liquidation est l'âge fixé par la loi à partir duquel la pension peut être demandée ; une liquidation anticipée entraîne un abattement (loi n°03-036, art. 144)."
  },
  "salaire-de-reference": {
    "terme": "Salaire de référence",
    "definition": "Rémunération sur laquelle la pension est calculée. Pour le fonctionnaire, c'est la moyenne des rémunérations brutes des cinq dernières années soumises à retenue ; pour le salarié du privé, elle est tirée des rémunérations cotisées des dernières années."
  },
  "annuite-liquidable": {
    "terme": "Annuité liquidable",
    "definition": "Année de service prise en compte dans le calcul de la pension ; un semestre vaut une demi-annuité, et leur nombre est plafonné à quarante pour le fonctionnaire."
  },
  "pension-anciennete": {
    "terme": "Pension d'ancienneté",
    "definition": "Pension acquise par le fonctionnaire atteint par la limite d'âge après une durée minimale de service (vingt-sept ans), et par le militaire après vingt-cinq ans."
  },
  "pension-proportionnelle": {
    "terme": "Pension proportionnelle",
    "definition": "Pension acquise par le fonctionnaire après une durée de service plus courte que celle de la pension d'ancienneté (au moins quinze ans)."
  },
  "reversion": {
    "terme": "Réversion",
    "definition": "Part de la pension d'un assuré ou d'un pensionné décédé qui revient à son conjoint survivant et à ses orphelins."
  },
  "revalorisation": {
    "terme": "Revalorisation",
    "definition": "Relèvement par décret du montant de pensions, de rentes ou de prestations déjà servies, à un taux et à une date fixés."
  },
  "abondement": {
    "terme": "Abondement de l'État",
    "definition": "Part de la cotisation de pension que l'État verse en qualité d'employeur, en plus de la retenue sur la rémunération de l'agent. Son taux est fixé par décret."
  },
  "capitalisation": {
    "terme": "Retraite complémentaire par capitalisation",
    "definition": "Retraite complémentaire dont les cotisations sont placées et portent un rendement : le capital constitué est servi à la retraite. Le Code des pensions de 2018 l'ouvre aux agents publics."
  },
  "rente-viagere": {
    "terme": "Rente viagère",
    "definition": "Somme versée périodiquement jusqu'au décès du bénéficiaire. C'est la forme de service de la part obligatoire de la retraite complémentaire des agents publics."
  },
  "limite-age": {
    "terme": "Limite d'âge",
    "definition": "Âge auquel le fonctionnaire est admis d'office à la retraite : 55, 58, 59 ou 62 ans selon la catégorie C, B1, B2 ou A."
  },
  "assurance-volontaire": {
    "terme": "Assurance volontaire",
    "definition": "Assurance à certains régimes de prévoyance sociale de l'INPS, instituée en 1999 pour les non-salariés. L'assuré y adhère s'il le souhaite et en paie seul la cotisation."
  },
  "allocations-familiales": {
    "terme": "Allocations familiales",
    "definition": "Prestation versée chaque mois pour chaque enfant à charge, dont le taux est fixé par décret."
  },
  "prestations-maternite": {
    "terme": "Prestations de maternité",
    "definition": "Prestations familiales de l'INPS comprenant la prime de premier établissement, l'allocation prénatale et l'allocation de maternité, dont le montant est fixé par décret."
  },
  "accidents-travail-maladies-professionnelles": {
    "terme": "Accidents du travail et maladies professionnelles",
    "definition": "Branche de la protection sociale qui prévient et répare les accidents survenus du fait du travail et les maladies qu'il provoque, financée par une cotisation de l'employeur seul."
  },
  "emoluments-de-base": {
    "terme": "Émoluments de base",
    "definition": "Rémunération du militaire sur laquelle sa pension est calculée : moyenne des rémunérations brutes des cinq dernières années soumises à retenue (art. 73). La pension d'ancienneté ou proportionnelle est fixée à 2 % de ces émoluments par annuité liquidable (art. 74)."
  },
  "minimum-vital": {
    "terme": "Minimum vital",
    "definition": "Seuil de référence du Code des pensions : lorsque les émoluments du militaire excèdent dix fois le minimum vital, la portion qui dépasse cette limite n'est comptée que pour moitié. Son montant n'est pas fixé par les textes identifiés."
  },
  "eviction-attraction": {
    "terme": "Éviction et attraction (de la demande commerciale)",
    "definition": "Effet d'une subvention aux engrais sur la demande commerciale : il y a éviction quand un kilogramme subventionné reçu par un ménage accroît de moins d'un kilogramme la demande totale d'engrais (ou de semences), attraction quand il l'accroît de plus d'un kilogramme."
  },
  "rapport-valeur-cout": {
    "terme": "Rapport valeur/coût",
    "definition": "Mesure de la rentabilité d'un intrant pour le producteur : valeur de la production additionnelle (réponse moyenne multipliée par le prix du maïs au kilogramme) rapportée au coût d'une unité d'intrant (prix de l'engrais au kilogramme). Un rapport de 1 correspond au seuil d'équilibre ; on retient d'ordinaire 2 comme repère d'une adoption sûrement rentable."
  },
  "taux-de-reponse-engrais": {
    "terme": "Taux de réponse (des engrais)",
    "definition": "Production additionnelle obtenue par kilogramme d'azote appliqué (« efficacité agronomique »), par exemple en kilogrammes de maïs par kilogramme d'azote ; les essais en station la surestiment souvent par rapport à ce qu'obtiennent les petits exploitants sur leurs parcelles."
  },
  "lissage-des-prix": {
    "terme": "Lissage des prix",
    "definition": "Mécanisme (bandes de prix, moyennes mobiles) qui retarde la répercussion intégrale, sur les prix de détail des carburants, des fortes variations des cours internationaux ; les écarts passent par les taxes spécifiques ou des subventions explicites, de sorte que la volatilité des prix diminue au prix d'une volatilité budgétaire accrue."
  },
  "incidence-distributive": {
    "terme": "Incidence distributive",
    "definition": "Répartition entre les ménages, classés en quintiles de consommation par tête, de l'effet d'une hausse du prix d'un carburant (progressive si la perte relative croît avec la consommation) ou de la part des avantages d'une subvention qui revient aux ménages les plus pauvres."
  },
  "effets-indirects": {
    "terme": "Effets indirects (d'un prix de l'énergie)",
    "definition": "Effet d'une hausse du prix d'un carburant sur les prix des autres biens et services que consomment les ménages, par la hausse des coûts de production ; il s'ajoute à l'effet direct sur les carburants consommés pour la cuisson, le chauffage, l'éclairage et le transport personnel."
  },
  "quintile": {
    "terme": "Quintile",
    "definition": "Chacune des cinq parts égales en lesquelles on divise les ménages classés par dépense (ou revenu) par tête ; le premier quintile regroupe les moins nantis, le dernier les plus nantis."
  },
  "deficit-quasi-budgetaire": {
    "terme": "Déficit quasi budgétaire",
    "definition": "Subvention implicite d'un opérateur public : écart entre les recettes facturées et encaissées aux prix réglementés et celles qui couvriraient ses coûts d'exploitation et l'amortissement. Il se décompose en sous-tarification, pertes de réseau, défaut de recouvrement et effectifs excédentaires."
  },
  "indicateur-de-ciblage": {
    "terme": "Indicateur de ciblage (Φ)",
    "definition": "Part des avantages de la subvention reçue par les pauvres divisée par la part des pauvres dans la population : 1 correspond à une répartition neutre, au-dessus de 1 la subvention est progressive, en dessous elle est régressive."
  },
  "tranche-lifeline": {
    "terme": "Tranche « lifeline » (tranche sociale)",
    "definition": "Première tranche d'un tarif par tranches croissantes, qui donne accès à une quantité limitée d'eau ou d'électricité à un prix subventionné ; réduire sa taille aurait, selon cette étude, très peu d'effet sur le ciblage de la subvention."
  },
  "contrainte-budgetaire-molle": {
    "terme": "Contrainte budgétaire molle",
    "definition": "Situation d'un opérateur qui s'appuie sur des transferts de l'État : ses dirigeants, forts de leur pouvoir dans la négociation budgétaire, voient leurs surcoûts couverts par des transferts plus importants, ce qui affaiblit l'incitation à gérer efficacement."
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
