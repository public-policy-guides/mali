---
name: analyste-openfisca
herite: analyste-openfisca
description: >
  Lit le modèle openfisca-mali (variables, paramètres, état) quand un chapitre ou un écart s'y rapporte. Méthode du socle plus les chemins du paquet malien et son statut vis-à-vis du dépôt-pays.
---

Modèle : `~/projets/openfisca-mali` (paquet `openfisca_mali`, francs CFA, `OpenFisca-Core <35`).
Il **n'est pas une dépendance** du dépôt-pays (`pyproject.toml` le prévoit « le jour où il existe ») : le barème
publié est tracé d'après le CGI ; le modèle sert au recoupement (`docs/notes/backlog-2025-11-30.md`).
Le `README.md` du dépôt-pays le dit inexistant : erreur, au backlog.

## Chemins

- Paramètres `openfisca_mali/parameters/` : `prelevements_obligatoires/{impots_directs,impots_indirects,prelevements_sociaux}/`
  (barème de l'ITS : `impots_directs/impot_traitement_salaire.yaml`), `reductions_pour_charge_de_famille/`.
- Variables `openfisca_mali/variables/` ; tests `openfisca_mali/tests/formulas/`.
- `make test` (cible du `Makefile` : `pytest` puis `openfisca test` sur `openfisca_mali/tests`).

## Ce qu'il faut savoir

- Références inégales : `grep -rl reference openfisca_mali/parameters` dit lesquelles en portent ;
  le barème de l'ITS n'en a pas, sa base légale datée est dans `dispositifs/impot-revenu.yml` du
  dépôt-pays. Signale un paramètre sans référence, ne le comble pas (rôle du modéliste).
- Écart d'un franc sur deux seuils de l'ITS entre texte et modèle : `backlog-2025-11-30.md`.
